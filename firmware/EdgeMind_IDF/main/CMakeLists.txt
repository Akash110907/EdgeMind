idf_component_register(
    SRCS
        "EdgeMind_IDF.c"
        "edgemind_tflm.cpp"

    INCLUDE_DIRS
        "."

    REQUIRES
        edgemind_mfcc

    PRIV_REQUIRES
        espressif__esp-tflite-micro
        heap
        esp_driver_i2s
)