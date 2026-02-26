import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
import os
import random

# 设置视频参数
width, height = 1920, 1080
fps = 30
duration = 60  # 视频时长（秒）
total_frames = fps * duration

# 创建视频编写器
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video = cv2.VideoWriter('csgo_love_memories.mp4', fourcc, fps, (width, height))

# 定义颜色
black = (0, 0, 0)
white = (255, 255, 255)
red = (0, 0, 255)  # OpenCV中是BGR格式
gray = (128, 128, 128)

# CSGO相关素材
csgo_weapons = [
    "AWP", "M4A4", "AK-47", "Desert Eagle", "Glock-18",
    "USP-S", "P90", "UMP-45", "MP5-SD", "AUG"
]

csgo_maps = [
    "Dust II", "Mirage", "Inferno", "Nuke", "Overpass",
    "Train", "Cache", "Vertigo", "Ancient", "Anubis"
]

# 文案内容
text_content = """
我好像一直在靠着回忆爱着一个不联系的人
说实话我心里就没放下过你
只是不再告诉别人了
最难受的不是分开
是后来生活里每一个不经意的瞬间
我都突然想起你
其实你的样子我都快记不清了
声音也模糊了
可那种喜欢的感觉却一直存在
时间久了
我以为我好了
但好像又没好
你明明来过我的世界
后来却只活在我记得的从前
原来最痛的惩罚不是失去你
而是让我永远都忘不掉
"""

text_lines = [line.strip() for line in text_content.strip().split('\n') if line.strip()]

# 创建帧
for frame_num in range(total_frames):
    # 创建黑色背景
    frame = np.zeros((height, width, 3), dtype=np.uint8)

    # 计算时间进度
    progress = frame_num / total_frames

    # 1. 背景效果：CSGO风格的动态干扰
    if random.random() < 0.1:
        x1, y1 = random.randint(0, width), random.randint(0, height)
        x2, y2 = random.randint(0, width), random.randint(0, height)
        cv2.line(frame, (x1, y1), (x2, y2), gray, 1)

    # 2. 显示文案（逐行出现）
    lines_to_show = int(len(text_lines) * progress * 1.5)
    lines_to_show = min(lines_to_show, len(text_lines))

    start_y = height // 4
    line_height = 60

    for i in range(lines_to_show):
        if i < len(text_lines):
            # 创建文本
            text_img = Image.new('RGB', (width, line_height), (0, 0, 0))
            draw = ImageDraw.Draw(text_img)

            try:
                font = ImageFont.truetype('arial.ttf', 40)
            except:
                font = ImageFont.load_default()

            text = text_lines[i]
            text_width = draw.textlength(text, font=font)
            x = (width - text_width) // 2

            # 文本颜色变化
            if i == lines_to_show - 1:
                color = red  # 当前行红色高亮
            else:
                color = white

            draw.text((x, 10), text, fill=color, font=font)

            # 转换为OpenCV格式
            text_frame = cv2.cvtColor(np.array(text_img), cv2.COLOR_RGB2BGR)
            y_pos = start_y + i * line_height

            if y_pos + line_height <= height:
                frame[y_pos:y_pos + line_height, :] = text_frame

    # 3. 随机添加CSGO元素
    if progress > 0.2 and progress < 0.8 and random.random() < 0.3:
        # 创建CSGO元素文本
        element_type = random.choice(['weapon', 'map'])
        if element_type == 'weapon':
            element = random.choice(csgo_weapons)
        else:
            element = random.choice(csgo_maps)

        text_img = Image.new('RGB', (300, 60), (0, 0, 0))
        draw = ImageDraw.Draw(text_img)

        try:
            font = ImageFont.truetype('arial.ttf', 30)
        except:
            font = ImageFont.load_default()

        draw.text((10, 10), element, fill=gray, font=font)

        text_frame = cv2.cvtColor(np.array(text_img), cv2.COLOR_RGB2BGR)
        x_pos = random.randint(0, width - 300)
        y_pos = random.randint(0, height - 60)

        frame[y_pos:y_pos + 60, x_pos:x_pos + 300] = text_frame

    # 4. 添加CSGO风格的边框
    cv2.rectangle(frame, (50, 50), (width - 50, height - 50), gray, 2)

    # 5. 添加动态效果：扫描线
    scan_line_y = int(height * progress)
    cv2.line(frame, (0, scan_line_y), (width, scan_line_y), red, 2)

    # 写入视频
    video.write(frame)

    # 显示进度
    if frame_num % (fps * 5) == 0:
        print(f"正在生成视频: {int(progress * 100)}%")

# 释放资源
video.release()
cv2.destroyAllWindows()

print("视频已生成: csgo_love_memories.mp4")