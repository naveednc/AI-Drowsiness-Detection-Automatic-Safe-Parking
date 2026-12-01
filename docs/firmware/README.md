Embedded Firmware

Overview

The firmware is designed to coordinate sensor monitoring, embedded processing, safety alerts and prototype vehicle control.

STM32 Firmware Responsibilities

- Camera data acquisition.
- Eye-state analysis.
- Drowsiness monitoring.
- PERCLOS-based monitoring.
- Alcohol sensor input monitoring.
- Steering activity monitoring.
- Safety-state decision-making.
- Buzzer and LED control.
- Motor control interface.
- Communication with ESP32.

ESP32 Responsibilities

- Receiving system status.
- Wireless communication.
- Dashboard data transmission.
- IoT monitoring support.

Safety Considerations

The prototype is designed for supervised, low-speed testing. Loss of essential sensing or uncertain system conditions should result in a controlled stop or motor disable.
