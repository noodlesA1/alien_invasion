import pygame
import sys
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats

# 从Python标准库的模块time中导入sleep()函数，以便能够在飞船被外星人撞到后让游戏暂停一会儿。此外，还导入了GameStats。
from time import sleep


class AlienInvasion:
    # 管理游戏资源和行为的类

    def __init__(self):
        # 初始化游戏并创建游戏资源
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien Invasion")
        # 创建一个用于存储游戏统计信息的实例，并将其命名为stats。每当飞船被外星人撞到时，都将调用reset_stats()来重置统计信息。
        self.stats = GameStats(self)
        self.clock = pygame.time.Clock()
        self.ship = Ship(self)
        # 我们将在AlienInvasion中创建一个编组(group)，用于存储所有有效的子弹，以便管理发射出去的所有子弹。这个编组是Group类（来自pygame.sprite模块）的一个实例。Group类类似于列表，但提供了有助于开发游戏的额外功能。在主循环中，将使用这个编组在屏幕上绘制子弹，以及更新每颗子弹的位置。
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

    def _check_keydown_events(self, event):
        # 响应按键
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def _check_keyup_events(self, event):
        # 响应松开按键
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _check_events(self):
        # 响应按键和鼠标事件
        # 在Pygame中，事件都是通过pygame.event.get()方法获取的，因此需要在_check_events()方法中指定要检查的事件类型。每当用户按键时，都将在Pygame中产生一个KEYDOWN事件。
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        # 更新子弹的位置并删除已消失的子弹
        # 更新子弹的位置
        self.bullets.update()
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        self._check_bullet_alien_collisions()
        # 删除已消失的子弹
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def _check_bullet_alien_collisions(self):
        # 响应子弹和外星人碰撞
        # 我们将使用函数sprite.groupcollide()检测两个编组的成员之间的碰撞。sprite.groupcollide()函数将一个编组中每个元素的rect与另一个编组中每个元素的rect进行比较。在这里，是将每颗子弹的rect与每个外星人的rect进行比较，并返回一个字典，其中包含发生了碰撞的子弹和外星人。在这个字典中，键表示特定的子弹，而关联的值表示被该子弹击中的外星人    、
        # 这些新增的代码将self.bullets中的所有子弹与self.aliens中的所有外星人进行比较，看它们是否重叠了在一起。每当有子弹和外星人的rect重叠时，groupcollide()就在返回的字典中添加一个键值对。两个值为True的实参告诉Pygame在发生碰撞时删除对应的子弹和外星人。［要模拟能够飞到屏幕上边缘的高能子弹（它会消灭击中的每个外星人，但自己不受影响）​，可将第一个布尔实参设置为False，并保留第二个布尔实参为True。这样被击中的外星人将消失，但所有的子弹始终有效，直到抵达屏幕的上边缘后消失。］
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        if not self.aliens:
            # 删除现有的子弹并创建一群新的外星人
            self.bullets.empty()
            self._create_fleet()

    def _creat_alien(self, x_position, y_position):
        # 创建一个外星人
        alien = Alien(self)
        alien.x = x_position
        alien.rect.x = x_position
        alien.rect.y = y_position
        self.aliens.add(alien)

    def _create_fleet(self):
        # 创建外星人群
        # 创建一个外星人，再不断添加，直到没有空间添加外星人为止
        # 外星人的间距为外星人的宽度
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 5 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._creat_alien(current_x, current_y)
                current_x += 2 * alien_width
            current_x = alien_width
            current_y += 2 * alien_height

    def _update_screen(self):
        # 填充背景颜色
        self.screen.fill(self.settings.bg_color)
        # bullets.sprites()方法返回一个列表，其中包含bullets编组中的所有精灵。为了在屏幕上绘制发射出的所有子弹，遍历bullets编组中的精灵，并对每个精灵都调用draw_bullet()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        # 绘制位置和飞船图像
        self.ship.blitme()
        self.aliens.draw(self.screen)
        # 更新屏幕上的图像，并切换到新屏幕
        pygame.display.flip()

    def _check_fleet_edges(self):
        # 有外星人到达边缘时采取相应的措施
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        # 将整群外星人下移，并改变它们的移动方向
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _update_aliens(self):
        # 更新外星人群中所有外星人的位置
        self._check_fleet_edges()
        self.aliens.update()
        # spritecollideany()函数接受两个实参：一个精灵和一个编组。它检查编组是否有成员与精灵发生了碰撞，并在找到与精灵发生碰撞的成员后停止遍历编组。
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_aliens_bottom()

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            # 响应被外星人撞到的飞船
            # 将ships_left减1
            self.stats.ships_left -= 1
            # 清空余下的外星人和子弹
            self.aliens.empty()
            self.bullets.empty()
            # 创建一群新的外星人，并将飞船放到屏幕底部中央
            self._create_fleet()
            self.ship.center_ship()
            # 暂停
            sleep(0.5)
        else:
            self.stats.game_active = False

    def _check_aliens_bottom(self):
        # 检查是否有外星人到达了屏幕的下边缘
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                # 像飞船被撞到一样进行处理
                self._ship_hit()
                break

    def run_game(self):
        # 开始游戏的主循环
        while True:
            self._check_events()
            self.ship.update()
            self.bullets.update()
            self._update_bullets()
            self._update_aliens()
            self._update_screen()
            self.clock.tick(60)  # 设置帧率为60帧每秒


if __name__ == "__main__":
    # 创建游戏实例并运行游戏
    ai = AlienInvasion()
    ai.run_game()
