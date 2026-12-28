# 2D-Quantum-Random-Walk-and-Shannon-Entropy-Visualizer
<img width="1344" height="756" alt="download" src="https://github.com/user-attachments/assets/d8295cfa-2288-4c43-a580-2a3105d41f8a" />
________
An ESP32-S31 project that simulates 2D particle diffusion using hardware noise, building on my earlier random number generator (QRNG).
________


https://github.com/user-attachments/assets/a56cb295-b7ea-441f-8af5-2eafeb615aa7
________



- **On-chip processing (ESP-IDF, C):** Reads hardware entropy using `bootloader_random_enable()` and `esp_random()`
- **Bias removal:** A Von Neumann extractor filters bias from the raw bits
- **2D movement:** Each pair of bits (00, 01, 10, 11) maps to one step: up, down, left or right
- **Live streaming:** Sends bit pairs and coordinates over UART at 115200 baud
- **Visualization (Python):** Plots the particle path with `pyserial` and `matplotlib`
- **Entropy analysis:** Computes Shannon entropy in real time, with a normalized score of 0.9958 out of 1
- **Diffusion study:** Tracks displacement from the origin over hundreds of steps

**Tech stack:** ESP32-S31 · ESP-IDF (C) · Python · pyserial · matplotlib · Information Theory · Statistical Physics
