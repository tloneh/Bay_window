import tkinter as tk
import tkinter.font
import random
import sys
import math

# ================== 可自定义区域 ==================
# 随机显示的文字列表（可替换成你想要的句子）
TEXTS = [
    "早安，记得吃早餐，今天也要元气满满。", "午休别太累，闭眼休息一会儿。", "晚上别熬夜，早点睡，皮肤和心情都会变好。",
    "今天也要开开心心的哦～", "记得按时吃饭，注意身体！", "工作再忙也要记得休息呀。",
    "天气转凉，记得多穿点衣服。", "你今天也很棒！继续加油～", "愿你今天遇到的都是好事。",
    "累了就靠一靠，有我在呢。", "烦恼先放一边，喝口水缓缓。", "做自己的小太阳，一直发光。",
    "别对自己太苛刻，你已经很努力了。", "不管多晚，都有人在这儿等你消息。", "天冷加衣，别着凉。"
]
# 配置参数
MAX_POPUPS = 180          # 弹窗上限（达到后自动开始关闭）
POPUP_WIDTH = 280         # 弹窗宽度（像素）
POPUP_HEIGHT = 100        # 弹窗高度（像素）
CREATE_INTERVAL_MS =150   # 新弹窗创建间隔（毫秒）
AUTO_CLOSE_MS = 27000     # 每个弹窗自动关闭时间（毫秒，设为0则不自动关闭）
FONT_NAME = "微软雅黑"    # Windows常用；可替换为"苹方"/"PingFang SC"/"Noto Sans CJK JP"/"Noto Sans SC"等
FONT_SIZE = 18            # 字体大小（尽量≥16以保证清晰）
# ===================================================

# 全局变量
root = None
windows = []
current_mode = "random"  # 初始模式为随机
heart_positions = []      # 心形坐标列表
bg_colors = [
    "#FFB6C1", "#FFD700", "#98FB98", "#87CEFA", "#DDA0DD", "#FFA07A",
    "#20B2AA", "#FF69B4", "#BA55D3", "#00CED1", "#FF6347", "#3CB371",
    "#FF6B6B", "#4ECDC4", "#45B7D1", "#FED766", "#F0B8B8", "#B4F8C8",
    "#B4E7CE", "#A9DEF9", "#A9C9FF", "#D4A5FF", "#FFA5C9", "#FFDAB9"
]
fg_colors = [
    "#2C3E50", "#34495E", "#7F8C8D", "#16A085", "#27AE60", "#2980B9",
    "#8E44AD", "#C0392B", "#D35400", "#F39C12", "#1ABC9C", "#16A085"
]

def random_color_pair():
    """返回一组高对比度的随机背景色与前景色"""
    bg = random.choice(bg_colors)
    # 粗略提高对比度：浅色背景配深色字，深色背景配浅色字
    r, g, b = int(bg[1:3], 16), int(bg[3:5], 16), int(bg[5:7], 16)
    brightness = (r * 299 + g * 587 + b * 114) / 1000
    fg = random.choice(fg_colors if brightness > 140 else ["#FFFFFF", "#F8F9FA", "#E9ECEF", "#DEE2E6"])
    return bg, fg

def generate_heart_positions():
    """生成心形排列的坐标点"""
    positions = []
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    center_x = screen_width // 2
    center_y = screen_height // 3
    scale = min(screen_width, screen_height) // 50  # 调整缩放比例
    count = 0
    # 每度生成一个点，共360个心形点
    for t in range(0, 360, 2):
        rad = math.radians(t)
        # 正确的心形参数方程
        x = 16 * (math.sin(rad) ** 3)
        y = 13 * math.cos(rad) - 5 * math.cos(2 * rad) - 2 * math.cos(3 * rad) - math.cos(4 * rad)
        
        # 缩放并居中，注意y轴方向
        x_scaled = int(center_x + x * scale)
        y_scaled = int(center_y - y * scale)  # 减去y值，因为屏幕坐标系y轴向下
        
        # 确保坐标在屏幕范围内
        if (0 <= x_scaled <= screen_width - POPUP_WIDTH and 
            0 <= y_scaled <= screen_height - POPUP_HEIGHT):
            positions.append((x_scaled, y_scaled))
            count+=1

    print(positions, count)
    return positions

def create_popup():
    """创建一个弹窗，根据当前模式选择位置"""
    if len(windows) >= MAX_POPUPS:
        return

    # 屏幕尺寸
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # 根据模式选择位置
    if current_mode == "random":
        x = random.randint(0, max(0, screen_width - POPUP_WIDTH))
        y = random.randint(0, max(0, screen_height - POPUP_HEIGHT))
    else:  # heart模式
        global heart_positions
        if not heart_positions:  # 如果心形坐标为空，则重新生成
            heart_positions = generate_heart_positions()
        
        # 循环使用心形坐标：当用完时重新生成
        if heart_positions:
            x, y = heart_positions.pop(0)
        else:
            # 如果生成失败，则使用随机位置
            x = random.randint(0, max(0, screen_width - POPUP_WIDTH))
            y = random.randint(0, max(0, screen_height - POPUP_HEIGHT))
        
        # 如果心形坐标即将用完，提前生成下一组
        if len(heart_positions) < 10:
            heart_positions.extend(generate_heart_positions())

    # 随机外观
    bg, fg = random_color_pair()
    try:
        font_obj = tk.font.Font(family=FONT_NAME, size=FONT_SIZE, weight="bold")
    except:
        font_obj = tk.font.Font(size=FONT_SIZE, weight="bold")  # 字体不存在时回退

    # 创建顶层窗口
    win = tk.Toplevel(root)
    win.title("💖")
    win.geometry(f"{POPUP_WIDTH}x{POPUP_HEIGHT}+{x}+{y}")
    win.configure(bg=bg)
    win.resizable(False, False)
    win.attributes("-topmost", True)  # 始终置顶

    # 随机文字
    text = random.choice(TEXTS)
    label = tk.Label(
        win,
        text=text,
        bg=bg,
        fg=fg,
        font=font_obj,
        wraplength=POPUP_WIDTH - 20,
        justify="center",
        padx=10,
        pady=10
    )
    label.pack(expand=True)

    # 可选：自动关闭
    if AUTO_CLOSE_MS > 0:
        win.after(AUTO_CLOSE_MS, win.destroy)

    # 记录与上限检查
    windows.append(win)
    if len(windows) >= MAX_POPUPS:
        root.after(1200, close_all_by_timer)  # 达到上限后稍等片刻再统一关闭

def close_all_by_timer():
    """达到上限后，逐个关闭弹窗（营造消散效果）"""
    if windows:
        win = windows.pop()
        win.destroy()
        root.after(40, close_all_by_timer)  # 每40ms关闭一个，节奏适中

def on_keypress(event):
    """按键事件处理"""
    if event.keysym == "Escape":
        close_all_now()
    elif event.keysym == "1":
        switch_mode("random")
    elif event.keysym == "2":
        switch_mode("heart")

def close_all_now():
    """立即关闭所有弹窗并结束程序"""
    for win in windows[:]:
        win.destroy()
    windows.clear()
    root.quit()
    root.destroy()

def spawn_loop():
    """循环创建弹窗"""
    create_popup()
    if len(windows) < MAX_POPUPS:
        root.after(CREATE_INTERVAL_MS, spawn_loop)

def switch_mode(mode):
    """切换弹窗模式"""
    global current_mode
    if current_mode != mode:
        current_mode = mode
        # 清除当前弹窗
        for win in windows[:]:
            win.destroy()
        windows.clear()
        # 清空心形坐标缓存并重新生成
        if mode == "heart":
            heart_positions.clear()
            if root:
                heart_positions.extend(generate_heart_positions())
        # 重新开始弹窗循环
        spawn_loop()

def main():
    global root
    root = tk.Tk()
    # 主窗口不隐藏，确保能接收按键事件
    root.title("弹窗程序,ESC:退出")
    root.geometry("300x100")

    # 按键绑定
    root.bind("<Escape>", on_keypress)
    root.bind("1", on_keypress)
    root.bind("2", on_keypress)
    root.focus_set()  # 确保窗口能接收到按键事件
    root.attributes("-topmost", True)  # 确保窗口始终在最前面

    # 开始弹窗循环
    spawn_loop()
    root.mainloop()

if __name__ == "__main__":
    main()