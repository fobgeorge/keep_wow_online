import pyautogui
import pynput.mouse as mouse
import keyboard
import time
import datetime as dt

positions = []

def on_click(x, y, button, pressed):
    x=(int)(x)
    y=(int)(y)
    if button == mouse.Button.left and pressed:
        positions.append((x, y))
        print(f'记录位置: ({x}, {y})')
    elif button == mouse.Button.right and pressed:
        # 停止监听
        return False

def click_positions():
    for pos in positions:
        pyautogui.click(pos[0], pos[1])
        print(f'点击位置: ({pos[0]}, {pos[1]})')
        time.sleep(1)  # 每次点击后等待0.5秒

    # 记录结束时间
    end_time = dt.datetime.now()
    print(f'点击操作完成，结束时间: {end_time.strftime("%Y-%m-%d %H:%M:%S")}')

if __name__ == "__main__":
    print('开始录制鼠标左键点击位置，点击右键时结束录制...')
    with mouse.Listener(on_click=on_click) as listener:
        listener.join()
    print('录制结束。开始执行点击操作...')
    EXIT_KEY = 'esc'
    print(f"**按下 '{EXIT_KEY}' 键即可退出循环。**")
    print("-" * 30)

    while True:
        click_positions()
        print('等待5秒后再次执行点击操作...')
        time.sleep(1)
        if keyboard.is_pressed(EXIT_KEY):
            print("\n检测到退出键按下，正在退出循环...")
            break