import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """管理飞船所发射子弹的类"""

    def __init__(self, ai_game):
        """在飞船所在的位置创建一个子弹对象"""
        # Bullet类继承了从模块pygame.sprite导入的Sprite类。通过使用精灵(sprite)，可将游戏中相关的元素编组，进而同时操作编组中的所有元素。为了创建子弹实例，__init__()需要当前的AlienInvasion实例，因此调用super()来继承Sprite。
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color
        # 创建子弹的属性rect。子弹并非基于图像文件的，因此必须使用pygame.Rect()类从头开始创建一个矩形。在创建这个类的实例时，必须提供矩形左上角的x坐标和y坐标，还有矩形的宽度和高度。
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height)
        # 将子弹的rect.midtop设置为飞船的rect.midtop，这样子弹将出现在飞船顶部，看起来像是飞船发射出来的。
        self.rect.midtop = ai_game.ship.rect.midtop
        # 存储用小数表示的子弹位置
        self.y = float(self.rect.y)

    def update(self):
        """向上移动子弹"""
        # 更新表示子弹位置的小数值
        self.y -= self.settings.bullet_speed
        # 更新表示子弹的rect的位置
        self.rect.y = self.y

    def draw_bullet(self):
        """在屏幕上绘制子弹"""
        pygame.draw.rect(self.screen, self.color, self.rect)