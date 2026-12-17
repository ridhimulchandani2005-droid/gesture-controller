
import pyautogui
import time

print("Keyboard test started.")
print("Open Notepad now.")
print("Testing in 5 seconds...")

time.sleep(5)

for key in ["left", "right", "up", "down"]:
    print("Testing:", key)
    pyautogui.press(key)
    time.sleep(1)

print("Test complete!")