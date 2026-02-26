import pygame
from moviepy.editor import VideoClip
import numpy as np

# 初始化pygame
pygame.init()
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
FPS = 30

# 定义颜色和角色
CT_COLOR = (0, 0, 255)  # 反恐精英（蓝色，1V5的主角）
T_COLOR = (255, 0, 0)   # 恐怖分子（红色，5个敌人）
主角位置 = [WIDTH//2, HEIGHT//2]
敌人位置 = [
    [WIDTH//4, HEIGHT//4],
    [WIDTH//4, HEIGHT*3//4],
    [WIDTH*3//4, HEIGHT//4],
    [WIDTH*3//4, HEIGHT*3//4],
    [WIDTH//2, HEIGHT//4]
]
敌人存活状态 = [True, True, True, True, True]
击杀计时 = 0
击杀间隔 = 1.5  # 每1.5秒击杀一个敌人

def make_frame(t):
    """
    生成每个时刻的视频帧
    :param t: 当前时间（秒）
    :return: numpy数组格式的帧数据
    """
    global 击杀计时, 敌人存活状态
    screen.fill((0, 0, 0))  # 黑色背景（模拟游戏地图）

    # 更新击杀状态
    if sum(敌人存活状态) > 0:
        击杀计时 += 1/FPS
        if 击杀计时 >= 击杀间隔:
            # 找到第一个存活的敌人，标记为已击杀
            for i in range(len(敌人存活状态)):
                if 敌人存活状态[i]:
                    敌人存活状态[i] = False
                    击杀计时 = 0
                    break

    # 绘制主角
    pygame.draw.circle(screen, CT_COLOR, (int(主角位置[0]), int(主角位置[1])), 30)
    # 绘制存活的敌人
    for i in range(len(敌人位置)):
        if 敌人存活状态[i]:
            pygame.draw.circle(screen, T_COLOR, (int(敌人位置[i][0]), int(敌人位置[i][1])), 25)

    # 绘制文字提示
    font = pygame.font.SysFont("SimHei", 50)
    text = font.render(f"CSGO 1V5 剩余敌人：{sum(敌人存活状态)}", True, (255, 255, 255))
    screen.blit(text, (50, 50))

    # 刷新画面
    pygame.display.flip()
    clock.tick(FPS)

    # 将pygame画面转换为numpy数组（moviepy支持的格式）
    frame = pygame.surfarray.array3d(screen)
    frame = np.transpose(frame, (1, 0, 2))  # 调整维度顺序
    return frame

# 生成视频（时长10秒，对应5个敌人逐个击杀）
video = VideoClip(make_frame, duration=10)
# 导出视频
video.write_videofile("csgo_1v5_animation.mp4", fps=FPS, codec="libx264")
# 释放资源
pygame.quit()
print("动画版CSGO 1V5视频生成成功！")