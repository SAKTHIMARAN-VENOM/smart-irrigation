# python_logger.py
# Read serial from ESP32 and push to ThingSpeak (or save CSV).

import time
import csv
import sys
from datetime import datetime
import serial  # pip install pyserial

PORT = "COM5"  # or "/dev/ttyUSB0"
BAUD = 115200
CSV_PATH = "irrigation_log.csv"

def main():
    ser = serial.Serial(PORT, BAUD, timeout=1)
    print("Connected:", ser.name)
    with open(CSV_PATH, "a", newline="") as f:
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(["ts", "moisture_raw"])
        while True:
            line = ser.readline().decode("utf-8", errors="ignore").strip()
            if line.startswith("moisture_raw="):
                val = line.split("=")[1]
                ts = datetime.utcnow().isoformat()
                writer.writerow([ts, val])
                print(ts, val)
            time.sleep(0.1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
