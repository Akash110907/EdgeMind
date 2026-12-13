
#include <stdio.h>
#include <stdint.h>
#include <math.h>

#include "esp_log.h"
#include "esp_heap_caps.h"
#include "driver/i2s_std.h"

#include "edgemind_mfcc.h"
#include "edgemind_tflm.h"

#define I2S_BCLK_GPIO  4
#define I2S_WS_GPIO    5
#define I2S_DOUT_GPIO  6

#define I2S_CHUNK_SIZE 512

static const char *TAG = "EDGEMIND_MIC";

static const char *class_names[4] = {
    "start",
    "stop",
    "help",
    "background_noise"
};

static i2s_chan_handle_t rx_handle = NULL;

static float audio_samples[EDGEMIND_AUDIO_SAMPLES];

static float mfcc_output
    [EDGEMIND_MFCC_COEFFICIENTS]
    [EDGEMIND_MFCC_FRAMES];

static float class_scores[4];

static int32_t raw_samples[I2S_CHUNK_SIZE];

static int microphone_init(void)
{
    i2s_chan_config_t channel_config =
        I2S_CHANNEL_DEFAULT_CONFIG(
            I2S_NUM_0,
            I2S_ROLE_MASTER
        );

    channel_config.dma_desc_num = 6;
    channel_config.dma_frame_num = I2S_CHUNK_SIZE;

    esp_err_t err = i2s_new_channel(
        &channel_config,
        NULL,
        &rx_handle
    );

    if (err != ESP_OK) {
        ESP_LOGE(TAG, "I2S channel creation failed: %s",
            esp_err_to_name(err));
        return -1;
    }

    i2s_std_config_t std_config = {
        .clk_cfg = I2S_STD_CLK_DEFAULT_CONFIG(
            EDGEMIND_SAMPLE_RATE
        ),

        .slot_cfg = I2S_STD_PHILIPS_SLOT_DEFAULT_CONFIG(
            I2S_DATA_BIT_WIDTH_32BIT,
            I2S_SLOT_MODE_MONO
        ),

        .gpio_cfg = {
            .mclk = I2S_GPIO_UNUSED,
            .bclk = I2S_BCLK_GPIO,
            .ws = I2S_WS_GPIO,
            .dout = I2S_GPIO_UNUSED,
            .din = I2S_DOUT_GPIO,
            .invert_flags = {
                .mclk_inv = false,
                .bclk_inv = false,
                .ws_inv = false
            }
        }
    };

    std_config.slot_cfg.slot_mask = I2S_STD_SLOT_LEFT;

    err = i2s_channel_init_std_mode(
        rx_handle,
        &std_config
    );

    if (err != ESP_OK) {
        ESP_LOGE(TAG, "I2S standard mode failed: %s",
            esp_err_to_name(err));
        return -1;
    }

    err = i2s_channel_enable(rx_handle);

    if (err != ESP_OK) {
        ESP_LOGE(TAG, "I2S enable failed: %s",
            esp_err_to_name(err));
        return -1;
    }

    ESP_LOGI(TAG, "INMP441 I2S microphone initialized");

    return 0;
}

static int microphone_capture(void)
{
    size_t total_samples = 0;
    int32_t raw_min = INT32_MAX;
    int32_t raw_max = INT32_MIN;
    unsigned int raw_zero_count = 0;

    ESP_LOGI(TAG, "Recording 2 seconds of audio...");
    ESP_LOGI(TAG, "Speak START during recording.");

    while (total_samples < EDGEMIND_AUDIO_SAMPLES) {

        size_t bytes_read = 0;

        esp_err_t err = i2s_channel_read(
            rx_handle,
            raw_samples,
            sizeof(raw_samples),
            &bytes_read,
            1000
        );

        if (err != ESP_OK) {
            ESP_LOGE(TAG, "I2S read failed: %s",
                esp_err_to_name(err));
            return -1;
        }

        size_t samples_read = bytes_read / sizeof(int32_t);

        if (samples_read == 0) {
            ESP_LOGE(TAG, "No microphone samples received");
            return -1;
        }

        for (size_t i = 0;
             i < samples_read &&
             total_samples < EDGEMIND_AUDIO_SAMPLES;
             i++) {

            // Convert 24-bit microphone data to float.
            int32_t sample_24 = raw_samples[i] >> 8;
            if (raw_samples[i] < raw_min) raw_min = raw_samples[i];
            if (raw_samples[i] > raw_max) raw_max = raw_samples[i];
            if (raw_samples[i] == 0) raw_zero_count++;
            if (total_samples < 20) {
                ESP_LOGI(TAG, "RAW[%u] = 0x%08lx",
                    (unsigned int)total_samples,
                    (unsigned long)(uint32_t)raw_samples[i]);
}

            audio_samples[total_samples++] =
                (float)sample_24 / 8388608.0f;
        }
    }

    ESP_LOGI(TAG, "Captured %u samples",(unsigned int)total_samples);
    ESP_LOGI(TAG, "RAW MIN: %ld", (long)raw_min);
    ESP_LOGI(TAG, "RAW MAX: %ld", (long)raw_max);
    ESP_LOGI(TAG, "RAW ZERO COUNT: %u", raw_zero_count);

    // Measure microphone signal.
    float audio_min = audio_samples[0];
    float audio_max = audio_samples[0];
    float sum_squares = 0.0f;

    for (int i = 0; i < EDGEMIND_AUDIO_SAMPLES; i++) {

        float sample = audio_samples[i];

        if (sample < audio_min) {
            audio_min = sample;
        }

        if (sample > audio_max) {
            audio_max = sample;
        }

        sum_squares += sample * sample;
    }

    float audio_rms = sqrtf(
        sum_squares / EDGEMIND_AUDIO_SAMPLES
    );

    ESP_LOGI(TAG, "Audio MIN: %.6f", audio_min);
    ESP_LOGI(TAG, "Audio MAX: %.6f", audio_max);
    ESP_LOGI(TAG, "Audio RMS: %.6f", audio_rms);

    return 0;
}

void app_main(void)
{
    ESP_LOGI(TAG, "Starting EdgeMind microphone TinyML");

    int result = edgemind_tflm_init();

    if (result != 0) {
        ESP_LOGE(TAG, "TinyML initialization failed");
        return;
    }

    if (microphone_init() != 0) {
        ESP_LOGE(TAG, "Microphone initialization failed");
        return;
    }

    if (microphone_capture() != 0) {
        ESP_LOGE(TAG, "Microphone recording failed");
        return;
    }

    if (edgemind_mfcc_compute(
            audio_samples,
            mfcc_output) != 0) {

        ESP_LOGE(TAG, "MFCC computation failed");
        return;
    }

    ESP_LOGI(TAG, "MFCC extraction successful");

    result = edgemind_tflm_run(
        &mfcc_output[0][0],
        class_scores
    );

    if (result != 0) {
        ESP_LOGE(TAG, "TinyML inference failed");
        return;
    }

    int predicted_class = 0;

    printf("\n===== EDGEMIND PREDICTION =====\n");

    for (int i = 0; i < 4; i++) {

        printf("%s: %.6f\n",
            class_names[i],
            class_scores[i]);

        if (class_scores[i] >
            class_scores[predicted_class]) {

            predicted_class = i;
        }
    }

    printf("Predicted class: %s\n",
        class_names[predicted_class]);

    printf("===== END PREDICTION =====\n");

    ESP_LOGI(TAG, "Microphone TinyML inference completed");
}
