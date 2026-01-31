import pyautogui
import time
import random
import threading
from pynput import keyboard

# --- НАСТРОЙКИ СИСТЕМЫ ---
active = False
counter = 0

def status_bar():
    """Простая анимация работы в консоли"""
    symbols = ["/", "-", "\\", "|"]
    idx = 0
    while True:
        if active:
            print(f"\r[ {symbols[idx % 4]} ] STRIKING... Total: {counter}", end="")
            idx += 1
            time.sleep(0.1)

def click_logic():
    global active, counter
    while True:
        if active:
            # Рандомный разброс, чтобы имитировать руку человека
            x, y = pyautogui.position()
            move_x = x + random.randint(-2, 2)
            move_y = y + random.randint(-2, 2)
            
            pyautogui.click(move_x, move_y)
            counter += 1
            
            # Задержка, чтобы ноут не закипел (0.05 - 0.1 сек)
            time.sleep(random.uniform(0.05, 0.1))

def on_press(key):
    global active
    try:
        if key == keyboard.Key.f6:
            active = not active
            print(f"\n[ SYSTEM ] {'START' if active else 'PAUSE'}")
        elif key == keyboard.Key.f10:
            print(f"\n[ EXIT ] Total clicks: {counter}")
            return False
    except AttributeError:
        pass

# Приветственный интерфейс
print("="*30)
print("   OVERDRIVE-STRIKER v1.0   ")
print("="*30)
print("F6  - START/STOP")
print("F10 - TERMINATE")
print("-"*30)

# Запуск потоков
threading.Thread(target=click_logic, daemon=True).start()
threading.Thread(target=status_bar, daemon=True).start()

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
