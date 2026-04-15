class Settings:
    """存储游戏《外星人入侵》中所有设置的类"""

    def __init__(self):
        """初始化游戏的设置"""
        # 屏幕设置
        self.screen_width = 1900
        self.screen_height = 1000
        self.bg_color = (0, 0, 2, 0.1)
        self.ship_speed = 4
        self.bullet_speed = 3
        self.bullet_width = 6
        self.bullet_height = 15 
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 6 # 限制屏幕上能出现子弹的子弹数
        self.alien_speed = 2
        self.fleet_drop_speed = 4
        # fleet_direction为1表示向右移，为-1表示向左移  
        self.fleet_direction = 1
        self.ship_limit = 3