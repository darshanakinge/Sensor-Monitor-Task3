# Sensor Monitor (Simulated)

## 1. Project Overview
The Sensor Monitor is a simulated monitoring system developed using Python. It processes sensor readings from CSV files, validates the input data, checks readings against predefined thresholds, and classifies them as NORMAL or ALERT.

## 2. Assumptions
- Sensor readings are provided as input through CSV files.
- Input records follow the supplied dataset format.
- Each sensor reading has an associated threshold.
- Missing or invalid input data is handled through validation.
- The system uses simulated data instead of physical sensors.

## 3. Design Decisions
- Python is used for data processing and validation.
- CSV files are used for input and processed output.
- JSON is used to store the summary.
- Threshold-based classification is used to identify sensor alerts.
- Validation tests are performed to check input handling.

## 4. Validation
Three test cases were performed:
1. Normal input – PASS
2. Missing or empty input – PASS
3. Invalid sensor data – PASS

All three validation tests passed successfully.

## 5. Limitations
- The system uses simulated sensor readings.
- No physical sensor or microcontroller is connected.
- Classification depends on predefined thresholds.
- Real-time hardware monitoring is not implemented.

## 6. Conclusion
The project demonstrates sensor data processing, input validation, threshold checking, and alert classification using Python. The validation tests confirm that the implemented test cases work as expected.