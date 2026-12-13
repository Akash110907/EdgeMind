#ifndef EDGEMIND_MFCC_H
#define EDGEMIND_MFCC_H

#include <stdint.h>

#define EDGEMIND_SAMPLE_RATE       16000
#define EDGEMIND_AUDIO_SAMPLES     32000
#define EDGEMIND_MFCC_COEFFICIENTS 13
#define EDGEMIND_MFCC_FRAMES       63

/**
 * Compute MFCC features from 2 seconds of mono audio.
 *
 * audio: 32000 normalized float samples
 * output: 13 x 63 MFCC feature matrix
 *
 * Returns 0 on success, negative value on error.
 */
int edgemind_mfcc_compute(
    const float *audio,
    float output[EDGEMIND_MFCC_COEFFICIENTS][EDGEMIND_MFCC_FRAMES]
);

#endif
