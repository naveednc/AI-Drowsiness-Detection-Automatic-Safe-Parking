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
---

🏗️ System Architecture

The system uses an STM32 microcontroller as the primary processing and control unit, while the ESP32 provides wireless communication and remote monitoring.

System Workflow

1. Camera Input: The OV2640 camera captures images for driver eye-state monitoring.
2. AI Processing: The STM32 processes eye-related information to identify potential drowsiness.
3. Drowsiness Analysis: Eye closure duration, blink patterns and PERCLOS are considered for drowsiness monitoring.
4. Sensor Monitoring: The MQ-3 alcohol sensor and steering monitoring sensor provide additional input.
5. Safety Decision: The controller evaluates the monitored conditions and determines the appropriate system response.
6. Alert Generation: A buzzer and visual indicators provide warnings during unsafe conditions.
7. Motor Control: The motor driver supports controlled stopping and supervised parking demonstration.
8. IoT Monitoring: The ESP32 communicates system status to the monitoring dashboard.

---

🔄 Working Principle

The system continuously monitors the driver's condition using camera-based eye-state analysis and additional sensor inputs.

During normal operation, the system monitors the available inputs. If a potentially unsafe condition is identified, the controller activates warning indicators and initiates the configured safety response.

The prototype demonstrates controlled vehicle stopping and a predefined parking sequence under supervised testing conditions. The ESP32 provides wireless status monitoring, while the primary safety decisions remain within the STM32 control system.

---
---

🧪 Testing & Results

The prototype is designed to demonstrate driver-condition monitoring and safety-oriented control through integrated sensors, embedded processing and wireless monitoring.

Evaluation Areas

Module| Evaluation
Eye-State Detection| Evaluates eye-state classification
CNN Model| Evaluates classification performance
PERCLOS| Demonstrates eye-closure monitoring
MQ-3 Sensor| Evaluates sensor response
Steering Monitoring| Evaluates steering activity input
Alert System| Evaluates buzzer and visual alerts
Motor Control| Evaluates prototype motor response
IoT Dashboard| Evaluates wireless status monitoring

AI Model Performance

The CNN model performance should be documented using the available evaluation results, including accuracy, testing data and evaluation methodology.

«Add actual testing screenshots, model evaluation graphs and experimental results here.»

---

⚠️ Limitations

- This project is an educational prototype and is not intended for deployment in real vehicles.
- Sensor performance may vary depending on environmental conditions and sensor calibration.
- Camera-based detection may be affected by lighting, camera positioning and image quality.
- The prototype's motor-control and stopping demonstrations do not represent real-world automotive braking systems.
- Further testing, validation and safety engineering are required before any real-world application.

---
<img width="598" height="504" alt="image" src="https://github.com/user-attachments/assets/21ebf4bd-fb96-4b00-8c0f-71867517d1f2" />
---
<img width="611" height="371" alt="image" src="https://github.com/user-attachments/assets/a222d398-fc85-47ad-9aa6-e7f7f207dbc6" />
---
<img width="891" height="789" alt="image" src="https://github.com/user-attachments/assets/b238b542-4b65-4b7e-a76b-8f7ad64f5b77" />
---



