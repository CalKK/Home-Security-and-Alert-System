from fastapi import FastAPI
import json
import os

app = FastAPI()

LOG_FILE = "DATABASE LOGGING.txt"  
@app.get("/")
def root():
    return {"message": "Welcome to the Detection Counts API!"}

@app.get("/detection_counts")
def get_detection_counts():
    vibration_count = 0
    noise_count = 0
    proximity_count = 0

    # Check if file exists
    if not os.path.isfile(LOG_FILE):
        return {"error": "Log file not found."}

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()
            if not lines:
                return {"message": "Log file is empty."}
            for line in lines:
                line = line.strip()
                if not line:
                    continue  
                try:
                    data = json.loads(line)
                    if data.get("vibration_detected") is True:
                        vibration_count += 1
                    if data.get("noise_detected") is True:
                        noise_count += 1
                    if data.get("proximity_detected") is True:
                        proximity_count += 1
                except json.JSONDecodeError:
                    continue  
    except Exception as e:
        return {"error": f"An error occurred: {str(e)}"}

    return {
        "vibration_detected_count": vibration_count,
        "noise_detected_count": noise_count,
        "proximity_detected_count": proximity_count
    }