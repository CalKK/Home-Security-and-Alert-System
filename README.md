# Detection Counts API

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.68.0+-green.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A lightweight FastAPI-based web service for retrieving detection counts from sensor logs. This API parses a log file containing JSON entries for vibration, noise, and proximity detections, providing aggregated counts via RESTful endpoints.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)
- [Troubleshooting](#troubleshooting)

## Features

- **Real-time Detection Counts**: Retrieve aggregated counts for vibration, noise, and proximity detections from log data.
- **Simple REST API**: Built with FastAPI for high performance and automatic API documentation.
- **JSON Log Parsing**: Processes structured JSON log entries from a specified file.
- **Error Handling**: Robust error handling for file access and parsing issues.
- **OpenAPI Support**: Automatic interactive API documentation at `/docs`.

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Steps

1. Clone or download the project repository to your local machine.

2. Navigate to the project directory:
   ```bash
   cd /path/to/your/project
   ```

3. Install the required dependencies:
   ```bash
   pip install fastapi uvicorn
   ```

4. Ensure the log file `DATABASE LOGGING.txt` is present in the project root directory. If not, create it with sample JSON entries (see [Usage](#usage) for examples).

## Usage

### Running the Application

Start the FastAPI server using Uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

- **Interactive API Docs**: Visit `http://127.0.0.1:8000/docs` for Swagger UI documentation.
- **Alternative Docs**: Visit `http://127.0.0.1:8000/redoc` for ReDoc documentation.

### Sample Log File Content

The `DATABASE LOGGING.txt` file should contain one JSON object per line. Example content:

```
{"vibration_detected": true, "noise_detected": false, "proximity_detected": true, "timestamp": "2023-10-01T12:00:00Z"}
{"vibration_detected": false, "noise_detected": true, "proximity_detected": false, "timestamp": "2023-10-01T12:01:00Z"}
{"vibration_detected": true, "noise_detected": true, "proximity_detected": true, "timestamp": "2023-10-01T12:02:00Z"}
```

### Example API Usage

#### Get Welcome Message
```bash
curl http://127.0.0.1:8000/
```

Response:
```json
{
  "message": "Welcome to the Detection Counts API!"
}
```

#### Get Detection Counts
```bash
curl http://127.0.0.1:8000/detection_counts
```

Response:
```json
{
  "vibration_detected_count": 2,
  "noise_detected_count": 2,
  "proximity_detected_count": 2
}
```

### Using with Python Requests

```python
import requests

# Get detection counts
response = requests.get("http://127.0.0.1:8000/detection_counts")
data = response.json()
print(data)
```

## API Documentation

### Endpoints

#### GET /
Returns a welcome message.

- **URL**: `/`
- **Method**: `GET`
- **Response**: JSON object with a welcome message.
- **Example Response**:
  ```json
  {
    "message": "Welcome to the Detection Counts API!"
  }
  ```

#### GET /detection_counts
Retrieves aggregated counts of detections from the log file.

- **URL**: `/detection_counts`
- **Method**: `GET`
- **Response**: JSON object with counts for each detection type.
- **Example Response**:
  ```json
  {
    "vibration_detected_count": 5,
    "noise_detected_count": 3,
    "proximity_detected_count": 7
  }
  ```
- **Error Responses**:
  - `{"error": "Log file not found."}` - If `DATABASE LOGGING.txt` does not exist.
  - `{"message": "Log file is empty."}` - If the log file exists but contains no data.
  - `{"error": "An error occurred: <details>"}` - For other file access or parsing errors.

## Configuration

The application currently uses a hardcoded log file path (`DATABASE LOGGING.txt` in the project root). For production use, consider the following configuration options:

- **Environment Variables**: Modify `main.py` to read the log file path from an environment variable, e.g.:
  ```python
  import os
  LOG_FILE = os.getenv("LOG_FILE_PATH", "DATABASE LOGGING.txt")
  ```

- **Custom Log Format**: If your log format differs, update the parsing logic in the `/detection_counts` endpoint accordingly.

- **Database Integration**: For larger-scale applications, consider migrating from file-based logging to a database system.

## Contributing

We welcome contributions to improve the Detection Counts API! Please follow these guidelines:

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes and ensure tests pass (if applicable).
4. Commit your changes: `git commit -m "Add your feature"`
5. Push to the branch: `git push origin feature/your-feature-name`
6. Submit a pull request with a clear description of your changes.

### Development Setup

1. Follow the [Installation](#installation) steps.
2. Install additional development dependencies (if any):
   ```bash
   pip install pytest  # For testing
   ```
3. Run tests (if available):
   ```bash
   pytest
   ```

### Code Style

- Follow PEP 8 guidelines for Python code.
- Use meaningful variable and function names.
- Add docstrings to functions and classes.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Troubleshooting

### Common Issues

1. **"Log file not found" Error**
   - Ensure `DATABASE LOGGING.txt` exists in the project root directory.
   - Check file permissions and path correctness.

2. **Empty Response or Zero Counts**
   - Verify the log file contains valid JSON entries.
   - Check that the JSON keys match: `vibration_detected`, `noise_detected`, `proximity_detected`.
   - Ensure boolean values are correctly formatted (true/false, not strings).

3. **Server Won't Start**
   - Confirm Python 3.8+ is installed: `python --version`
   - Ensure dependencies are installed: `pip list | grep fastapi`
   - Check for port conflicts (default port 8000).

4. **JSON Parsing Errors**
   - Validate your log file JSON using a tool like [JSONLint](https://jsonlint.com/).
   - Ensure each line is a valid JSON object.

### Getting Help

- Check the [API Documentation](#api-documentation) for endpoint details.
- Review server logs for error messages.
- Open an issue on the project repository for bugs or feature requests.

For additional support, please provide:
- Your operating system and Python version
- Steps to reproduce the issue
- Full error messages and stack traces
