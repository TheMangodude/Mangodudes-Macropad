import serial # pip install pyserial
import time
from datetime import datetime
import random

SERIAL_PORT = "COM3" # Change this constant according to your serial port
BAUD_RATE = 115200

def get_time():
    return datetime.now().strftime("%H:%M")

def get_weather(): # Dummy weather data, use a weather API of your choice
    weather = random.choice(["Sunny", "Cloudy", "Rainy", "Foggy", "Snowfall"])
    temp = random.randint(-5, 35)
    return f"{temp}°C {weather}"

def main():
    with serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1) as ser:
        while True:
            time_str = get_time()
            weather_str = get_weather()
            
            ser.write(f"TIME|{time_str}\n".encode())
            ser.write(f"WEATHER|{weather_str}\n".encode())
            
            time.sleep(5)
            
if __name__ == '__main__':
    main()