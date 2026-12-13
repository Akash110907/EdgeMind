
#include <cstdint>
#include <cstddef>
#include <cstring>

#include "esp_log.h"
#include "esp_heap_caps.h"

#include "edgemind_model.h"
#include "edgemind_tflm.h"

#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
#include "tensorflow/lite/micro/schema/schema_generated.h"

static const char *TAG = "EDGEMIND_TFLM";

// Model input: [1, 13, 63, 1]
static constexpr int kInputElements = 13 * 63;

// Model output: [1, 4]
static constexpr int kOutputElements = 4;

// Tensor arena: 128 KB in external PSRAM
static constexpr size_t kTensorArenaSize = 128 * 1024;

// Original allocation and aligned arena pointer
static uint8_t *tensor_arena_allocation = nullptr;
static uint8_t *tensor_arena = nullptr;

// TFLite interpreter and tensors
static tflite::MicroInterpreter *interpreter = nullptr;

static TfLiteTensor *model_input = nullptr;
static TfLiteTensor *model_output = nullptr;

// Prevent an unsuccessful interpreter initialization
// from being mistaken for a successful initialization.
static bool interpreter_constructed = false;

extern "C" int edgemind_tflm_init(void)
{
    static tflite::MicroMutableOpResolver<5> resolver;

    static bool operators_registered = false;

    if (interpreter != nullptr) {
        return 0;
    }

    if (interpreter_constructed) {
        ESP_LOGE(TAG, "Previous interpreter initialization failed");
        return -9;
    }

    // Step 1: Load the TensorFlow Lite model
    const tflite::Model *model =
        tflite::GetModel(edgemind_model);

    if (model == nullptr) {
        ESP_LOGE(TAG, "Model loading failed");
        return -1;
    }

    // Step 2: Register required model operators
    if (!operators_registered) {

        if (resolver.AddConv2D() != kTfLiteOk ||
            resolver.AddMaxPool2D() != kTfLiteOk ||
            resolver.AddMean() != kTfLiteOk ||
            resolver.AddFullyConnected() != kTfLiteOk ||
            resolver.AddSoftmax() != kTfLiteOk) {

            ESP_LOGE(TAG, "Operator registration failed");
            return -2;
        }

        operators_registered = true;
    }

    // Step 3: Allocate tensor arena in external PSRAM
    tensor_arena_allocation =
        static_cast<uint8_t *>(
            heap_caps_malloc(
                kTensorArenaSize + 15,
                MALLOC_CAP_SPIRAM | MALLOC_CAP_8BIT
            )
        );

    if (tensor_arena_allocation == nullptr) {
        ESP_LOGE(TAG, "PSRAM tensor arena allocation failed");
        return -3;
    }

    // Step 4: Align arena address to 16 bytes
    uintptr_t aligned_address =
        (reinterpret_cast<uintptr_t>(
            tensor_arena_allocation
        ) + 15) & ~static_cast<uintptr_t>(15);

    tensor_arena =
        reinterpret_cast<uint8_t *>(aligned_address);

    ESP_LOGI(TAG, "Tensor arena allocated in PSRAM");
    ESP_LOGI(TAG, "Tensor arena size: %u bytes",
             static_cast<unsigned int>(kTensorArenaSize));

    // Step 5: Create the TFLite Micro interpreter
    static tflite::MicroInterpreter static_interpreter(
        model,
        resolver,
        tensor_arena,
        kTensorArenaSize
    );

    interpreter_constructed = true;
    interpreter = &static_interpreter;

    // Step 6: Allocate model tensors
    if (interpreter->AllocateTensors() != kTfLiteOk) {
        ESP_LOGE(TAG, "Tensor allocation failed");
        interpreter = nullptr;
        return -4;
    }

    // Step 7: Get input and output tensors
    model_input = interpreter->input(0);
    model_output = interpreter->output(0);

    if (model_input == nullptr || model_output == nullptr) {
        ESP_LOGE(TAG, "Input/output tensor unavailable");
        interpreter = nullptr;
        return -5;
    }

    // Step 8: Verify tensor data types
    if (model_input->type != kTfLiteFloat32 ||
        model_output->type != kTfLiteFloat32) {

        ESP_LOGE(TAG, "Unexpected tensor data type");
        interpreter = nullptr;
        return -6;
    }

    // Step 9: Verify input dimensions [1, 13, 63, 1]
    if (model_input->dims->size != 4 ||
        model_input->dims->data[0] != 1 ||
        model_input->dims->data[1] != 13 ||
        model_input->dims->data[2] != 63 ||
        model_input->dims->data[3] != 1) {

        ESP_LOGE(TAG, "Unexpected model input dimensions");
        interpreter = nullptr;
        return -7;
    }

    // Step 10: Verify output dimensions [1, 4]
    if (model_output->dims->size != 2 ||
        model_output->dims->data[0] != 1 ||
        model_output->dims->data[1] != 4) {

        ESP_LOGE(TAG, "Unexpected model output dimensions");
        interpreter = nullptr;
        return -8;
    }

    // Step 11: Report successful initialization
    ESP_LOGI(TAG, "EdgeMind model loaded successfully");

    ESP_LOGI(TAG, "Input: [1,13,63,1] float32");
    ESP_LOGI(TAG, "Output: [1,4] float32");

    ESP_LOGI(
        TAG,
        "Tensor arena used: %u bytes",
        static_cast<unsigned int>(
            interpreter->arena_used_bytes()
        )
    );

    ESP_LOGI(TAG, "TinyML initialization completed");

    return 0;
}


// =====================================================
// EDGE MIND INFERENCE
// =====================================================

extern "C" int edgemind_tflm_run(
    const float *mfcc_input,
    float *class_scores
)
{
    // Step 1: Validate pointers
    if (interpreter == nullptr ||
        model_input == nullptr ||
        model_output == nullptr ||
        mfcc_input == nullptr ||
        class_scores == nullptr) {

        ESP_LOGE(TAG, "Model not initialized or invalid input");
        return -1;
    }

    // Step 2: Copy MFCC features into model input
    std::memcpy(
        model_input->data.f,
        mfcc_input,
        kInputElements * sizeof(float)
    );

    // Step 3: Execute on-device inference
    if (interpreter->Invoke() != kTfLiteOk) {
        ESP_LOGE(TAG, "Inference failed");
        return -2;
    }

    // Step 4: Copy four output scores
    std::memcpy(
        class_scores,
        model_output->data.f,
        kOutputElements * sizeof(float)
    );

    return 0;
}
