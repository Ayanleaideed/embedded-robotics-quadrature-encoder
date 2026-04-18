# Lab 3 - Encoder Basics in Webots

This lab is about learning how to read encoder signals and turn them into useful motor feedback.

In plain terms, we go from:
- simple pulse counting,
- to direction-aware velocity,
- to full absolute position decoding.

So it is basically the full path from "I saw an edge" to "I know position/speed/velocity in rad or rad/s".

## What this lab covers

### 0) Incremental encoder (`controllers/0.incremental_encoder/homework0.py`)
- Uses one sensor signal.
- Triggers on an edge interrupt.
- Measures time between edges and computes speed.
- Sends speed over UART (`cpu.send_uart`).

Main idea: if you know angle per pulse and time between pulses, you can estimate angular speed.

### 1) Quadrature encoder (`controllers/1.quadrature_encoder/homework1.py`)
- Uses two channels (GPIO0 and GPIO1).
- Converts channel states into a sequence index.
- Uses state transitions to estimate direction.
- Computes signed velocity and smooths it with a moving average.

Main idea: quadrature gives both magnitude and direction, not just absolute speed.

### 2) Absolute encoder (binary) (`controllers/2.absolute_encoder/homework2.py`)
- Reads 7 GPIO bits.
- Reconstructs the binary number from sensor rings.
- Converts code value to angle in radians.

Main idea: absolute encoders give direct position without integrating over time.

### 3) Absolute encoder (Gray code) (`controllers/3.absolute_encoder_gray/homework3.py`)
- Reads the same 7-bit style pattern, but in Gray code.
- Converts Gray -> binary (`gray_to_bin`).
- Converts binary count to angle in radians.

Main idea: Gray code reduces transition ambiguity because only one bit changes at a time.

## Supervisors and visualization

The supervisor controllers compare encoder output with ground truth from Webots sensors:
- `controllers/supervisor_speed/supervisor_speed.py`
- `controllers/supervisor_velocity/supervisor_velocity.py`
- `controllers/supervisor_position/supervisor_position.py`

They show:
- ground truth value,
- encoder-computed value,
- error over time,
- live plots for quick debugging.

## Worlds in this project

- `worlds/0.incremental_encoder.wbt`
- `worlds/1.quadrature_encoder.wbt`
- `worlds/2.absolute_encoder.wbt`
- `worlds/3.absolute_encoder_gray.wbt`

Open the matching world in Webots and run the corresponding controller to test each part.

## Quick run flow

1. Open one of the `.wbt` world files in Webots.
2. Make sure the matching controller folder is selected.
3. Run simulation.
4. Watch labels/plots from the supervisor and compare against UART output.

## Notes

- The quadrature part includes a moving-average filter (`WINDOW_SIZE = 7`) to reduce noise in velocity.
- Position tasks map encoder count to angle using `2*pi/128` (7-bit resolution).
- Interrupt-based sampling is used throughout to avoid unnecessary polling.

## Summary

This lab is really about building intuition for encoder signal processing step by step:
- incremental -> speed,
- quadrature -> signed velocity,
- absolute (binary/Gray) -> direct position.

By the end, you are not just reading GPIO pins, you are turning raw transitions into meaningful motor state estimates.
