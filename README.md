# wifi-security-awareness-checker
A Python-based tool that evaluates Wi-Fi security settings (WPA3, WPA2, WEP, Open), identifies weak/outdated protocols, displays recommendations, and generates a basic security report.

## Features
- Accepts Wifi Security Type as input
- Input Validation with case-sensitive matching
- Identifies weak or outdated security protocols
- Displays actionable recommendations
- Generates a timestamped wifi security report ans saved it to a txt file

## Project Structure
```text
wifi-security-awareness-checker/
| security_data.py # Wifi Protocol Database
| evaluator.py          # Input validation and security evaluation
| report_generator.py   # Report formatting and saving
| main.py               # Main program entry point
| .gitignore
| README.md
