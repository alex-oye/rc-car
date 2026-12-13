
# Raspberry Pi RC Car

An RC car controlled over Wi-Fi using a Raspberry Pi 4 and a PCA9685 PWM controller. Steering and throttle are controlled through a custom C program over SSH, while an onboard USB webcam provides a live video feed through a web browser.

<p align="center">
  <img src="./full-body.png?v=2" width="700">
</p>

## Demonstration



https://github.com/user-attachments/assets/22cd4f80-fe56-4d8e-a719-6b496e6f30a5



## Hardware

| Component | Purpose |
|---|---|
| Raspberry Pi 4B (2 GB) | Main controller |
| PCA9685 | PWM generation |
| RadioLink CL9030 | Electronic speed controller |
| Futaba FPS140 | Steering servo |
| Brushed DC motor | Vehicle propulsion |
| 7.2 V NiMH battery | Motor and ESC power |
| USB power bank | Raspberry Pi power |
| USB webcam | Live video feed |
| RC car chassis | Vehicle platform |

<p align="center">
  <img src="close-up.png" width="48%">
  <img src="under.png" width="48%">
</p>

## Wiring Schematic

![RC Car Wiring](Schematic.png)

The Raspberry Pi communicates with the PCA9685 over I2C using 3.3 V logic. Channel 0 controls the steering servo, and channel 1 controls the ESC.

The Raspberry Pi and motor system are powered separately, with a common ground between the control circuitry.

## Software

### PCA9685 Driver

The PCA9685 driver was written in C using SMBus transactions through `/dev/i2c-1`, without an external PCA9685 driver library.

The driver handles register configuration, frequency prescaling, channel selection, and 12-bit PWM values. Both channels operate at approximately 50 Hz.

### Steering and Throttle

Steering and throttle PWM values were determined through hardware testing and calibration.

The ESC control includes startup compensation and a neutral delay when switching between forward and reverse.

The main control loop uses noncanonical terminal input and `select()` to process keyboard commands. After 600 ms of input inactivity, the throttle returns to neutral.

Signal handling is implemented to reset the actuators and restore terminal settings during program termination.

### Controls

| Key | Action |
|---|---|
| Up Arrow | Forward |
| Down Arrow | Reverse |
| Left Arrow | Steer left |
| Right Arrow | Steer right |
| Space | Stop and center steering |
| Q | Quit |

## Live Camera Feed

<p align="center">
  <img src="web-preview.png" width="700">
</p>

The onboard webcam uses OpenCV to capture and JPEG-encode frames. A Flask server delivers the frames as an MJPEG stream over the local network.

The camera server runs independently of the vehicle control program, allowing simultaneous driving and video streaming.

## Source Files

| File | Description |
|---|---|
| `main.c` | Keyboard input and main control loop |
| `pca9685.c` | I2C communication and PWM generation |
| `pca9685.h` | PCA9685 driver interface |
| `steering.c` | Steering servo control |
| `steering.h` | Steering interface |
| `esc.c` | Motor and throttle control |
| `esc.h` | ESC interface |
| `web/app.py` | Camera streaming server and web interface |
