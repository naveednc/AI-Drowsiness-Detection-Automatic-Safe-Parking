# 🚗 AI-Based Drowsiness Detection & Automatic Safe Parking

### AI-Powered Driver Monitoring and Safety Intervention Prototype

An embedded AI-based driver monitoring prototype designed to detect
potential driver drowsiness and unsafe conditions using eye-state
monitoring, PERCLOS, alcohol sensing and steering activity.

The system integrates STM32-based processing and control with
ESP32-based wireless monitoring to demonstrate warning,
controlled stopping and supervised parking.

---
✨ Key Features

- 👁️ AI-Based Eye-State Detection – Analyses eye conditions to identify potential drowsiness.
- 🧠 Embedded CNN Model – Compact CNN designed for embedded eye-state classification.
- 📊 PERCLOS Monitoring – Evaluates prolonged eye closure over a monitoring period.
- 🍺 Alcohol Detection – MQ-3 sensor-based alcohol-related sensing.
- 🛞 Steering Monitoring – Monitors steering engagement through the prototype sensor.
- 🚨 Emergency Alert System – Buzzer, hazard indication and emergency LEDs.
- 🛑 Controlled Vehicle Stop – Demonstrates a supervised stopping/parking sequence.
- 📡 IoT Monitoring – ESP32-based wireless status communication.
- 🌐 Live Dashboard – Displays system status and monitoring information.

---

🛠️ Technology Stack

Technology| Purpose
STM32F407| Embedded processing and control
OV2640 Camera| Facial and eye image acquisition
CNN| Eye-state classification
PERCLOS| Eye-closure-based drowsiness indicator
MQ-3 Sensor| Alcohol-related sensing
Steering Sensor| Steering activity monitoring
L298N| Prototype motor control
ESP32| Wireless communication
Firebase| Data storage and monitoring integration
HTML, CSS, JavaScript| Dashboard interface

---
