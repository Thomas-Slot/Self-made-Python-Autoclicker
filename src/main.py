import tkinter
from pynput import mouse
from pynput.mouse import Button, Controller
import time
import threading
import random

# -- Settings -- #

mouseController = Controller()
Enabled = False
Latched = False
isClicking = False
DelayClicking = [52, 62]  # in milliseconden

# -- Settings -- #

# -- AutoClicker Loop -- #

def spamLoop():
    global isClicking
    while isClicking:
        mouseController.press(Button.left)
        time.sleep(random.randint(*DelayClicking) / 1000)
        mouseController.release(Button.left)
        time.sleep(random.randint(*DelayClicking) / 1000)

def updateClicking():
    global isClicking
    should = Enabled and Latched
    if should and not isClicking:
        isClicking = True
        threading.Thread(target=spamLoop, daemon=True).start()
    elif not should and isClicking:
        isClicking = False
        
# -- AutoClicker Loop -- #

# -- Mouse Listener -- #

def onMouseClick(x, y, button, pressed):
    global Latched
    if button == Button.x1 and pressed:
        Latched = not Latched
        updateClicking()
        
# -- Mouse Listener -- #

# -- GUI -- #

def toggle():
    global Enabled
    Enabled = not Enabled
    if Enabled:
        status_lbl.config(text="Enabled", fg="#2ecc71")
        toggle_btn.config(text="Disable")
    else:
        status_lbl.config(text="Disabled", fg="#e74c3c")
        toggle_btn.config(text="Enable")
    updateClicking()

root = tkinter.Tk()
root.title("Auto Clicker")
root.geometry("220x130")
root.resizable(False, False)

toggle_btn = tkinter.Button(root, text="Enable", command=toggle, width=16, height=2, font=("Arial", 11))
toggle_btn.pack(pady=12)

status_lbl = tkinter.Label(root, text="Disabled", fg="#e74c3c", font=("Arial", 15, "bold"))
status_lbl.pack()

mouse.Listener(on_click=onMouseClick, daemon=True).start()
root.mainloop()

# -- GUI -- #