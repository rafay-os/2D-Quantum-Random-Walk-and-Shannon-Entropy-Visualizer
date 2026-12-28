#include <stdio.h>
#include <stdint.h>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_random.h"
#include "bootloader_random.h"

// Von Neumann Extractor: Hardware noise se 1 pure unbiased quantum bit nikalna
int get_unbiased_quantum_bit(void) {
    while (1) {
        uint32_t raw1 = esp_random() & 1;
        uint32_t raw2 = esp_random() & 1;
        if (raw1 == 0 && raw2 == 1) return 0;
        if (raw1 == 1 && raw2 == 0) return 1;
    }
}

void app_main(void) {
    // Hardware thermal & quantum shot noise enable karein
    bootloader_random_enable();

    int32_t x = 0;
    int32_t y = 0;
    uint32_t step = 0;

    while (1) {
        // 2 unbiased quantum bits hasil karein (2-bit Quantum State: 00, 01, 10, 11)
        int bit1 = get_unbiased_quantum_bit();
        int bit2 = get_unbiased_quantum_bit();

        // Quantum Superposition Collapse -> 4 Directions
        if (bit1 == 0 && bit2 == 0) {
            y += 1; // UP
        } else if (bit1 == 0 && bit2 == 1) {
            y -= 1; // DOWN
        } else if (bit1 == 1 && bit2 == 0) {
            x -= 1; // LEFT
        } else if (bit1 == 1 && bit2 == 1) {
            x += 1; // RIGHT
        }

        step++;

        // Format: STEP,X,Y,BIT1,BIT2 (Python ko direct coordinates aur bits bhejein)
        printf("%lu,%ld,%ld,%d,%d\n", (unsigned long)step, (long)x, (long)y, bit1, bit2);

        vTaskDelay(pdMS_TO_TICKS(50)); // 20 quantum steps per second
    }
}
