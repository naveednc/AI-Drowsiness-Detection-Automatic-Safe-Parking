
Hardware Components

AI-Based Drowsiness Detection & Automatic Safe Parking

This document describes the hardware components used in the proposed driver monitoring and vehicle safety prototype.

Component| Purpose
STM32F407| Main processing and control unit
OV2640 Camera| Image acquisition for eye-state monitoring
MQ-3 Sensor| Alcohol-related sensing
Steering Sensor| Monitoring steering engagement
L298N Motor Driver| Motor control interface
DC Motors| Movement of prototype vehicle
ESP32| Wireless communication and IoT monitoring
Buzzer| Audible warning indication
LEDs| Visual safety indications
Battery| Power supply for the prototype

System Overview

The STM32 processes the available camera and sensor information and manages the local safety-control response. The ESP32 is used for wireless communication and dashboard monitoring.

This prototype is intended for supervised educational testing.
