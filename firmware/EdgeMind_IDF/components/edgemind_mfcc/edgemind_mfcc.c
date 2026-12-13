
#include <math.h>
#include <stdbool.h>
#include <stdint.h>

#include "freertos/FreeRTOS.h"
#include "freertos/task.h"

#include "esp_err.h"
#include "dsps_fft2r.h"
#include "edgemind_mfcc.h"

/* =========================================================
   EDGEMIND MFCC CONFIGURATION
   ========================================================= */

#define FFT_SIZE              2048
#define FFT_BUFFER_SIZE       (FFT_SIZE * 2)
#define FFT_HOP_LENGTH        512

#define POWER_SPECTRUM_BINS   (FFT_SIZE / 2 + 1)

#define N_MELS                128
#define MEL_POINTS            (N_MELS + 2)

#define DB_AMIN               1.0e-10f
#define DB_TOP                80.0f

#define EDGEMIND_PI           3.14159265358979323846f

/* Slaney Mel constants */
#define SLANEY_F_SP           (200.0f / 3.0f)
#define SLANEY_MIN_LOG_HZ     1000.0f
#define SLANEY_MIN_LOG_MEL    15.0f
#define SLANEY_LOGSTEP        (1.857142857142857f / 27.0f)

/* =========================================================
   STATIC MEMORY
   ========================================================= */

static float fft_data[FFT_BUFFER_SIZE];
static float hann_window[FFT_SIZE];
static float power_spectrum[POWER_SPECTRUM_BINS];
static float mel_edges[MEL_POINTS];
static float mel_power[N_MELS][EDGEMIND_MFCC_FRAMES];

static bool fft_initialized = false;
static bool hann_initialized = false;
static bool mel_initialized = false;

/* =========================================================
   FFT INITIALIZATION
   ========================================================= */

static esp_err_t edgemind_fft_init(void)
{
    if (fft_initialized) {
        return ESP_OK;
    }

    esp_err_t ret = dsps_fft2r_init_fc32(NULL, FFT_SIZE);

    if (ret != ESP_OK) {
        return ret;
    }

    fft_initialized = true;
    return ESP_OK;
}

/* =========================================================
   FFT PROCESSING
   ========================================================= */

static esp_err_t edgemind_fft_process(void)
{
    esp_err_t ret = edgemind_fft_init();

    if (ret != ESP_OK) {
        return ret;
    }

    ret = dsps_fft2r_fc32(fft_data, FFT_SIZE);

    if (ret != ESP_OK) {
        return ret;
    }

    ret = dsps_bit_rev_fc32(fft_data, FFT_SIZE);

    if (ret != ESP_OK) {
        return ret;
    }

    return ESP_OK;
}

/* =========================================================
   HANN WINDOW
   Periodic Hann window
   ========================================================= */

static void edgemind_hann_init(void)
{
    if (hann_initialized) {
        return;
    }

    for (int i = 0; i < FFT_SIZE; i++) {
        hann_window[i] =
            0.5f - 0.5f * cosf(
                2.0f * EDGEMIND_PI * (float)i /
                (float)FFT_SIZE
            );
    }

    hann_initialized = true;
}

/* =========================================================
   AUDIO FRAME PREPARATION
   center=True, constant zero padding
   ========================================================= */

static esp_err_t edgemind_prepare_fft_frame(
    const float *audio,
    int frame_index
)
{
    if (audio == NULL ||
        frame_index < 0 ||
        frame_index >= EDGEMIND_MFCC_FRAMES) {
        return ESP_ERR_INVALID_ARG;
    }

    edgemind_hann_init();

    for (int i = 0; i < FFT_SIZE; i++) {

        int audio_index =
            (frame_index * FFT_HOP_LENGTH) +
            i - (FFT_SIZE / 2);

        float sample = 0.0f;

        if (audio_index >= 0 &&
            audio_index < EDGEMIND_AUDIO_SAMPLES) {
            sample = audio[audio_index];
        }

        fft_data[2 * i] = sample * hann_window[i];
        fft_data[2 * i + 1] = 0.0f;
    }

    return ESP_OK;
}

/* =========================================================
   POWER SPECTRUM
   ========================================================= */

static esp_err_t edgemind_compute_power_spectrum(
    const float *audio,
    int frame_index
)
{
    esp_err_t ret = edgemind_prepare_fft_frame(
        audio,
        frame_index
    );

    if (ret != ESP_OK) {
        return ret;
    }

    ret = edgemind_fft_process();

    if (ret != ESP_OK) {
        return ret;
    }

    for (int k = 0; k < POWER_SPECTRUM_BINS; k++) {

        float real = fft_data[2 * k];
        float imag = fft_data[2 * k + 1];

        power_spectrum[k] =
            real * real + imag * imag;
    }

    return ESP_OK;
}

/* =========================================================
   SLANEY MEL CONVERSION
   ========================================================= */

static float edgemind_hz_to_mel(float hz)
{
    if (hz < SLANEY_MIN_LOG_HZ) {
        return hz / SLANEY_F_SP;
    }

    return SLANEY_MIN_LOG_MEL +
        logf(hz / SLANEY_MIN_LOG_HZ) /
        SLANEY_LOGSTEP;
}

static float edgemind_mel_to_hz(float mel)
{
    if (mel < SLANEY_MIN_LOG_MEL) {
        return mel * SLANEY_F_SP;
    }

    return SLANEY_MIN_LOG_HZ *
        expf(
            SLANEY_LOGSTEP *
            (mel - SLANEY_MIN_LOG_MEL)
        );
}

/* =========================================================
   MEL FILTERBANK INITIALIZATION
   ========================================================= */

static void edgemind_mel_init(void)
{
    if (mel_initialized) {
        return;
    }

    float mel_min = edgemind_hz_to_mel(0.0f);

    float mel_max = edgemind_hz_to_mel(
        (float)EDGEMIND_SAMPLE_RATE / 2.0f
    );

    for (int i = 0; i < MEL_POINTS; i++) {

        float mel = mel_min +
            ((mel_max - mel_min) *
            (float)i / (float)(MEL_POINTS - 1));

        mel_edges[i] = edgemind_mel_to_hz(mel);
    }

    mel_initialized = true;
}

/* =========================================================
   MEL FILTERBANK APPLICATION
   ========================================================= */


static void edgemind_compute_mel_frame(int frame_index)
{
    for (int m = 0; m < N_MELS; m++) {

        float left_hz = mel_edges[m];
        float center_hz = mel_edges[m + 1];
        float right_hz = mel_edges[m + 2];

        // Slaney area normalization, matching Librosa.
        float normalization =
            2.0f / (right_hz - left_hz);

        float energy = 0.0f;

        for (int k = 0; k < POWER_SPECTRUM_BINS; k++) {

            float frequency =
                (float)k *
                (float)EDGEMIND_SAMPLE_RATE /
                (float)FFT_SIZE;

            // Triangular filter slopes are calculated in Hz.
            float lower_slope =
                (frequency - left_hz) /
                (center_hz - left_hz);

            float upper_slope =
                (right_hz - frequency) /
                (right_hz - center_hz);

            float weight = fmaxf(
                0.0f,
                fminf(lower_slope, upper_slope)
            );

            weight *= normalization;

            energy += power_spectrum[k] * weight;
        }

        mel_power[m][frame_index] = energy;
    }
}


/* =========================================================
   POWER TO DECIBELS
   ========================================================= */

static void edgemind_mel_to_db(float *global_max_db)
{
    float max_db = -INFINITY;

    for (int m = 0; m < N_MELS; m++) {

        for (int t = 0;
             t < EDGEMIND_MFCC_FRAMES;
             t++) {

            float energy = mel_power[m][t];

            if (energy < DB_AMIN) {
                energy = DB_AMIN;
            }

            float db = 10.0f * log10f(energy);

            mel_power[m][t] = db;

            if (db > max_db) {
                max_db = db;
            }
        }
    }

    *global_max_db = max_db;

    float minimum_db = max_db - DB_TOP;

    for (int m = 0; m < N_MELS; m++) {

        for (int t = 0;
             t < EDGEMIND_MFCC_FRAMES;
             t++) {

            if (mel_power[m][t] < minimum_db) {
                mel_power[m][t] = minimum_db;
            }
        }
    }
}

/* =========================================================
   ORTHONORMAL DCT-II
   ========================================================= */

static void edgemind_compute_dct_frame(
    int frame_index,
    float output[EDGEMIND_MFCC_COEFFICIENTS]
)
{
    for (int k = 0;
         k < EDGEMIND_MFCC_COEFFICIENTS;
         k++) {

        float sum = 0.0f;

        for (int n = 0; n < N_MELS; n++) {

            float angle =
                EDGEMIND_PI *
                (float)k *
                ((float)n + 0.5f) /
                (float)N_MELS;

            sum += mel_power[n][frame_index] *
                   cosf(angle);
        }

        float scale;

        if (k == 0) {
            scale = sqrtf(1.0f / (float)N_MELS);
        } else {
            scale = sqrtf(2.0f / (float)N_MELS);
        }

        output[k] = sum * scale;
    }
}

/* =========================================================
   PUBLIC MFCC FUNCTION
   Input:  32000 normalized float audio samples
   Output: 13 x 63 MFCC matrix
   ========================================================= */

int edgemind_mfcc_compute(
    const float *audio,
    float output[EDGEMIND_MFCC_COEFFICIENTS]
                 [EDGEMIND_MFCC_FRAMES]
)
{
    if (audio == NULL || output == NULL) {
        return -1;
    }

    edgemind_mel_init();

    /* Step 1: Power spectrum and Mel bands */

    for (int frame = 0;
         frame < EDGEMIND_MFCC_FRAMES;
         frame++) {

        esp_err_t ret = edgemind_compute_power_spectrum(
            audio,
            frame
        );

        if (ret != ESP_OK) {
            return -(int)ret;
        }

        edgemind_compute_mel_frame(frame);

        // Allow FreeRTOS idle task to run periodically
        if ((frame % 4) == 3) {
            vTaskDelay(1);
        }
    }

    /* Step 2: Convert Mel spectrogram to dB */

    float global_max_db;

    edgemind_mel_to_db(&global_max_db);

    (void)global_max_db;

    /* Step 3: Apply DCT-II */

     for (int frame = 0;
         frame < EDGEMIND_MFCC_FRAMES;
         frame++) {

        float coefficients[EDGEMIND_MFCC_COEFFICIENTS];

        edgemind_compute_dct_frame(
            frame,
            coefficients
        );

        for (int coefficient = 0;
             coefficient < EDGEMIND_MFCC_COEFFICIENTS;
             coefficient++) {

            output[coefficient][frame] =
                coefficients[coefficient];
        }

        // Allow FreeRTOS idle task to run periodically
        if ((frame % 4) == 3) {
            vTaskDelay(1);
        }
    }

    return 0;
}
