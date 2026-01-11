import pyautogui
import time
import pyperclip

# while True:
#     a = pyautogui.position()
    # print(f"Position: {a}")
pyautogui.click(898, 1044)
time.sleep(1)

pyautogui.moveTo(633, 224)
pyautogui.dragTo(1744, 885, duration=1.0, button= 'left')
    
pyautogui.hotkey('ctrl', 'c')
time.sleep(1)

text = pyperclip.paste()
print(f"Final Text: {text}")
pyautogui.PAUSE