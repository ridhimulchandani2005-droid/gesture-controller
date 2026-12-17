


import time
import serial
import pyautogui

PORT = "COM3"
BAUD = 115200

KEY_MAP = {
    "LEFT": "a",
    "RIGHT": "d",
    "FORWARD": "w",
    "BACKWARD": "s",
}

current_key = None
last_gesture_time = time.monotonic()

pyautogui.PAUSE = 0.02

# Release key safely
def release_key():
    global current_key

    if current_key is not None:
        pyautogui.keyUp(current_key)
        current_key = None


print("Starting Gesture Controller...")

try:
    with serial.Serial(PORT, BAUD, timeout=0.05) as arduino:

        time.sleep(2)
        arduino.reset_input_buffer()

        print("Arduino connected on", PORT)
        print("Tilt your hand to control the keyboard.")
        print("Press Ctrl+C to stop.")

        while True:

            raw = arduino.readline()

            if raw:
                gesture = raw.decode(
                    "utf-8", errors="ignore"
                ).strip().upper()

                if not gesture:
                    continue

                print("Gesture:", gesture)

                if gesture in ("READY", "CALIBRATING",
                               "CENTER", "ERROR"):
                    release_key()
                    continue

                new_key = KEY_MAP.get(gesture)

                if new_key is not None and new_key != current_key:
                    release_key()
                    pyautogui.keyDown(new_key)
                    current_key = new_key

except serial.SerialException as error:
    print("Serial error:", error)

except KeyboardInterrupt:
    print("\nStopping controller...")

finally:
    release_key()
    pyautogui.FAILSAFE = True
    print("Controller stopped. Keys released.")