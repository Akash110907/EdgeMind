#pragma once

#ifdef __cplusplus
extern "C" {
#endif

int edgemind_tflm_init(void);

int edgemind_tflm_run(
    const float *mfcc_input,
    float *class_scores
);

#ifdef __cplusplus
}
#endif