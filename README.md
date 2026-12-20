# Sensor Monitor – Task 3: Sensor Logic Testing

## Project Overview
This project was completed as part of the Embedded Systems Internship at SWYNEX TECHNOLOGIES.

The objective is to test simulated sensor monitoring logic using Python and CSV files. The project checks sensor readings, identifies missing or invalid values, and detects readings that exceed predefined thresholds.

## Tools Used
- Python 3
- CSV files
- VS Code
- Windows Command Prompt / PowerShell

## Input Files
- `practice-data.csv` – Supplied practice sensor dataset.
- `data-dictionary.csv` – Dataset field information.
- `validation-template.csv` – Supplied validation template.

## Project Files
- `sensor_logic_test.py` – Processes sensor readings.
- `test_results.csv` – Contains processed sensor results.
- `validation_test.py` – Executes three validation test cases.
- `validation_results.csv` – Stores expected and observed test results.

## Testing Logic
1. Read sensor records from the CSV file.
2. Check whether sensor values and thresholds are numeric.
3. Identify missing or invalid values.
4. Mark negative readings as INVALID.
5. Mark readings above the threshold as ALERT.
6. Mark readings within the threshold as NORMAL.
7. Save the processed results into a separate CSV file.

## Execution Results

**Sensor Monitoring:**
- Total records processed: 24
- Normal readings: 11
- Alert readings: 13
- Invalid readings: 0

**Validation Testing:**
- T01 – Normal input: PASS
- T02 – Missing or empty input: PASS
- T03 – Constraint violation: PASS

All three validation cases produced the expected results.

## Assumptions and Decisions
- The supplied threshold is treated as the upper alert limit.
- Negative sensor readings are treated as invalid.
- Empty or non-numeric sensor values are rejected.
- Original practice data is retained without modification.
- Additional validation cases use synthetic test values.

## Limitations
- The project uses simulated sensor data, not physical hardware.
- Physical minimum and maximum sensor limits are not defined.
- Sensor-specific units are not established in the supplied dataset.
- The program checks empty sensor values but does not separately test a completely missing CSV record or missing input file.

## Conclusion
The sensor logic testing was completed successfully. The program processed 24 supplied records and all three validation cases passed. This project demonstrates basic sensor data processing, validation, threshold checking and result reporting using Python.