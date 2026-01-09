import pygame
import sys
import random
import json
import os
import time
from typing import List, Tuple, Optional
from datetime import datetime, timedelta

# 初始化pygame
pygame.init()
pygame.font.init()

# 颜色定义
class Colors:
    # 现代配色方案
    BACKGROUND = (28, 28, 38)  # 深紫色背景
    PANEL = (40, 40, 55)       # 面板颜色
    ACCENT = (255, 105, 180)   # 粉色 - 彩虹的代表色
    ACCENT2 = (100, 200, 255)  # 蓝色
    TEXT = (240, 240, 240)     # 白色文字
    TEXT_DARK = (180, 180, 180) # 深灰色文字
    BUTTON = (60, 60, 80)      # 按钮颜色
    BUTTON_HOVER = (80, 80, 100) # 按钮悬停
    BUTTON_ACTIVE = (255, 105, 180) # 按钮激活
    GOLD = (255, 215, 0)       # 金色
    OUTLINE = (30, 30, 40)     # 轮廓色
    GREEN = (100, 255, 100)    # 绿色
    RED = (255, 100, 100)      # 红色
    
    # 炒饭相关颜色
    RICE = (255, 248, 220)     # 米饭色
    EGG = (255, 255, 200)      # 蛋花色
    CARROT = (255, 165, 0)     # 胡萝卜色
    PEA = (0, 200, 0)          # 青豆色
    MEAT = (165, 42, 42)       # 肉色

# 字体加载函数
def load_font(size):
    """尝试加载中文字体"""
    try:
        # Windows系统字体
        return pygame.font.SysFont("Microsoft YaHei", size)
    except:
        try:
            # 备用字体
            return pygame.font.Font(None, size)
        except:
            return pygame.font.Font(None, size)

class Button:
    """现代风格的按钮"""
    def __init__(self, x, y, width, height, text, font_size=28):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = load_font(font_size)
        self.color = Colors.BUTTON
        self.hover_color = Colors.BUTTON_HOVER
        self.text_color = Colors.TEXT
        self.hovered = False
        self.clicked = False
        self.radius = 12  # 圆角半径
        
    def draw(self, surface):
        # 绘制圆角矩形按钮
        color = self.hover_color if self.hovered else self.color
        
        # 绘制按钮阴影
        shadow_rect = self.rect.move(0, 4)
        pygame.draw.rect(surface, Colors.OUTLINE, shadow_rect, border_radius=self.radius)
        
        # 绘制按钮主体
        pygame.draw.rect(surface, color, self.rect, border_radius=self.radius)
        
        # 绘制按钮边框
        pygame.draw.rect(surface, Colors.ACCENT, self.rect, 2, border_radius=self.radius)
        
        # 绘制文字
        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
        
        # 绘制点击效果
        if self.clicked:
            overlay = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
            overlay.fill((255, 255, 255, 50))
            surface.blit(overlay, self.rect)
            
    def update(self, mouse_pos, mouse_click):
        self.hovered = self.rect.collidepoint(mouse_pos)
        self.clicked = self.hovered and mouse_click
        return self.clicked

class SaveSystem:
    """存档系统"""
    def __init__(self):
        self.save_dir = "saves"
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir)
            
    def get_save_files(self):
        """获取所有存档文件"""
        save_files = []
        for file in os.listdir(self.save_dir):
            if file.endswith('.json'):
                save_files.append(file)
        return save_files
    
    def save_game(self, data, slot=1):
        """保存游戏"""
        save_path = os.path.join(self.save_dir, f"save_{slot}.json")
        try:
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存失败: {e}")
            return False
    
    def load_game(self, slot=1):
        """加载游戏"""
        save_path = os.path.join(self.save_dir, f"save_{slot}.json")
        try:
            if os.path.exists(save_path):
                with open(save_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"加载失败: {e}")
        return None

class AnimatedBackground:
    """动画背景"""
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.particles = []
        self.rainbow_colors = [
            (255, 0, 0),    # 红
            (255, 165, 0),  # 橙
            (255, 255, 0),  # 黄
            (0, 255, 0),    # 绿
            (0, 191, 255),  # 青
            (0, 0, 255),    # 蓝
            (148, 0, 211)   # 紫
        ]
        
        # 创建粒子
        for _ in range(30):
            self.particles.append({
                'x': random.randint(0, width),
                'y': random.randint(0, height),
                'size': random.randint(2, 6),
                'speed': random.uniform(0.5, 2.0),
                'color': random.choice(self.rainbow_colors),
                'phase': random.uniform(0, 2 * 3.14159)
            })
            
    def update(self):
        for p in self.particles:
            p['y'] += p['speed']
            p['phase'] += 0.05
            
            # 粒子从底部回到顶部
            if p['y'] > self.height:
                p['y'] = 0
                p['x'] = random.randint(0, self.width)
                
    def draw(self, surface):
        # 绘制深色背景
        surface.fill(Colors.BACKGROUND)
        
        # 绘制粒子
        for p in self.particles:
            # 计算闪烁效果
            alpha = int(128 + 127 * (0.5 + 0.5 * pygame.math.Vector2(0, 1).dot(
                pygame.math.Vector2(0, 1).rotate(p['phase'] * 10))))
            
            color = (p['color'][0], p['color'][1], p['color'][2], alpha)
            s = pygame.Surface((p['size'] * 2, p['size'] * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, color, (p['size'], p['size']), p['size'])
            surface.blit(s, (int(p['x']), int(p['y'])))

class DialogueSystem:
    """对话小说风格的对话系统"""
    def __init__(self):
        self.messages = []
        self.current_message = 0
        self.display_text = ""
        self.char_index = 0
        self.last_char_time = 0
        self.char_delay = 50  # 毫秒
        self.waiting_for_continue = False
        self.font = load_font(26)
        self.name_font = load_font(24)
        self.is_active = False
        
    def start_dialogue(self, messages):
        self.messages = messages
        self.current_message = 0
        self.display_text = ""
        self.char_index = 0
        self.last_char_time = pygame.time.get_ticks()
        self.waiting_for_continue = False
        self.is_active = True
        
    def update(self):
        if not self.is_active or self.current_message >= len(self.messages):
            return
            
        current_time = pygame.time.get_ticks()
        message = self.messages[self.current_message]
        
        if not self.waiting_for_continue:
            if self.char_index < len(message['text']):
                if current_time - self.last_char_time > self.char_delay:
                    self.display_text += message['text'][self.char_index]
                    self.char_index += 1
                    self.last_char_time = current_time
            else:
                self.waiting_for_continue = True
                
    def draw(self, surface):
        if not self.is_active:
            return
            
        # 创建对话框
        dialog_rect = pygame.Rect(50, surface.get_height() - 200, 
                                 surface.get_width() - 100, 180)
        
        # 绘制对话框背景
        pygame.draw.rect(surface, Colors.PANEL, dialog_rect, border_radius=15)
        pygame.draw.rect(surface, Colors.ACCENT, dialog_rect, 3, border_radius=15)
        
        # 绘制说话者名字框
        message = self.messages[self.current_message]
        name_rect = pygame.Rect(dialog_rect.x + 20, dialog_rect.y - 25, 200, 40)
        pygame.draw.rect(surface, Colors.ACCENT, name_rect, border_radius=10)
        pygame.draw.rect(surface, Colors.TEXT, name_rect, 2, border_radius=10)
        
        # 绘制说话者名字
        name_surf = self.name_font.render(message['name'], True, Colors.TEXT)
        surface.blit(name_surf, (name_rect.x + 15, name_rect.y + 10))
        
        # 绘制对话文本
        text_y = dialog_rect.y + 30
        words = self.display_text.split(' ')
        line = ""
        lines = []
        
        for word in words:
            test_line = f"{line} {word}".strip()
            if self.font.size(test_line)[0] < dialog_rect.width - 40:
                line = test_line
            else:
                lines.append(line)
                line = word
        if line:
            lines.append(line)
            
        for i, line_text in enumerate(lines[:5]):  # 最多5行
            text_surf = self.font.render(line_text, True, Colors.TEXT)
            surface.blit(text_surf, (dialog_rect.x + 20, text_y + i * 35))
            
        # 绘制继续提示
        if self.waiting_for_continue:
            continue_text = self.font.render("点击继续...", True, Colors.ACCENT2)
            surface.blit(continue_text, (dialog_rect.right - 150, dialog_rect.bottom - 40))
            
    def handle_click(self):
        if not self.is_active:
            return False
            
        if self.waiting_for_continue:
            self.current_message += 1
            if self.current_message < len(self.messages):
                self.display_text = ""
                self.char_index = 0
                self.waiting_for_continue = False
                return False
            else:
                self.is_active = False
                return True
        else:
            # 快速显示完整文本
            self.display_text = self.messages[self.current_message]['text']
            self.char_index = len(self.display_text)
            self.waiting_for_continue = True
            return False

class FriedRice:
    """炒饭类"""
    def __init__(self, name, ingredients, price, special_effect=""):
        self.name = name
        self.ingredients = ingredients
        self.price = price
        self.special_effect = special_effect
        self.color = self._generate_color()
        
    def _generate_color(self):
        # 根据配料生成颜色
        colors = []
        if "鸡蛋" in self.ingredients:
            colors.append(Colors.EGG)
        if "胡萝卜" in self.ingredients:
            colors.append(Colors.CARROT)
        if "青豆" in self.ingredients:
            colors.append(Colors.PEA)
        if "肉" in self.ingredients:
            colors.append(Colors.MEAT)
            
        if not colors:
            colors.append(Colors.RICE)
            
        # 平均颜色
        avg_color = tuple(sum(c[i] for c in colors) // len(colors) for i in range(3))
        return avg_color
        
    def draw(self, surface, x, y, size=80):
        # 绘制炒饭图标
        rice_rect = pygame.Rect(x, y, size, size)
        pygame.draw.rect(surface, self.color, rice_rect, border_radius=15)
        pygame.draw.rect(surface, Colors.OUTLINE, rice_rect, 2, border_radius=15)
        
        # 绘制炒饭名称
        font = load_font(20)
        name_surf = font.render(self.name, True, Colors.TEXT)
        name_rect = name_surf.get_rect(center=(x + size//2, y + size + 20))
        surface.blit(name_surf, name_rect)
        
        # 绘制价格
        price_surf = font.render(f"¥{self.price}", True, Colors.GOLD)
        price_rect = price_surf.get_rect(center=(x + size//2, y + size + 45))
        surface.blit(price_surf, price_rect)

class GameState:
    """游戏状态管理"""
    def __init__(self):
        self.day = 1
        self.money = 500
        self.mood = 100
        self.reputation = 50
        self.inventory = []
        self.total_earnings = 0
        self.customers_served = 0
        self.perfect_orders = 0
        self.game_start_time = datetime.now()
        self.last_play_time = datetime.now()
        self.days_played = 1
        
    def to_dict(self):
        """转换为字典用于保存"""
        return {
            'day': self.day,
            'money': self.money,
            'mood': self.mood,
            'reputation': self.reputation,
            'inventory': self.inventory,
            'total_earnings': self.total_earnings,
            'customers_served': self.customers_served,
            'perfect_orders': self.perfect_orders,
            'days_played': self.days_played,
            'last_play_time': self.last_play_time.isoformat()
        }
    
    def from_dict(self, data):
        """从字典加载"""
        self.day = data.get('day', 1)
        self.money = data.get('money', 500)
        self.mood = data.get('mood', 100)
        self.reputation = data.get('reputation', 50)
        self.inventory = data.get('inventory', [])
        self.total_earnings = data.get('total_earnings', 0)
        self.customers_served = data.get('customers_served', 0)
        self.perfect_orders = data.get('perfect_orders', 0)
        self.days_played = data.get('days_played', 1)
        self.last_play_time = datetime.fromisoformat(data.get('last_play_time', datetime.now().isoformat()))
        
    def end_day(self):
        """结束一天"""
        self.day += 1
        self.days_played += 1
        # 每天结束恢复部分心情
        self.mood = min(100, self.mood + 30)
        self.last_play_time = datetime.now()

class Tooltip:
    """工具提示框"""
    def __init__(self):
        self.text = ""
        self.visible = False
        self.position = (0, 0)
        self.font = load_font(20)
        
    def show(self, text, position):
        self.text = text
        self.visible = True
        self.position = position
        
    def hide(self):
        self.visible = False
        
    def draw(self, surface):
        if not self.visible or not self.text:
            return
            
        # 分割文本为多行
        lines = self.text.split('\n')
        max_width = 0
        total_height = 0
        
        # 计算最大宽度和总高度
        for line in lines:
            width, height = self.font.size(line)
            max_width = max(max_width, width)
            total_height += height + 2
            
        # 创建工具提示背景
        padding = 10
        rect = pygame.Rect(
            self.position[0], 
            self.position[1],
            max_width + padding * 2,
            total_height + padding * 2
        )
        
        # 确保工具提示不会超出屏幕
        if rect.right > surface.get_width():
            rect.x = surface.get_width() - rect.width - 10
        if rect.bottom > surface.get_height():
            rect.y = surface.get_height() - rect.height - 10
            
        # 绘制背景
        pygame.draw.rect(surface, Colors.PANEL, rect, border_radius=8)
        pygame.draw.rect(surface, Colors.ACCENT, rect, 2, border_radius=8)
        
        # 绘制文本
        y = rect.y + padding
        for line in lines:
            text_surf = self.font.render(line, True, Colors.TEXT)
            surface.blit(text_surf, (rect.x + padding, y))
            y += text_surf.get_height() + 2

class MainMenu:
    """主菜单"""
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.background = AnimatedBackground(screen_width, screen_height)
        self.title_font = load_font(72)
        self.subtitle_font = load_font(36)
        
        # 创建按钮
        button_width = 300
        button_height = 70
        button_x = (screen_width - button_width) // 2
        button_start_y = screen_height // 2 + 50
        
        self.new_game_button = Button(button_x, button_start_y, button_width, button_height, "新游戏")
        self.load_button = Button(button_x, button_start_y + 90, button_width, button_height, "加载存档")
        self.settings_button = Button(button_x, button_start_y + 180, button_width, button_height, "设置")
        self.quit_button = Button(button_x, button_start_y + 270, button_width, button_height, "退出")
        
        # 存档选择界面
        self.show_save_slots = False
        self.save_buttons = []
        self.back_button = Button(50, 50, 150, 50, "返回", 24)
        
        # 彩虹老板娘动画
        self.rainbow_x = screen_width // 2
        self.rainbow_y = screen_height // 4
        self.rainbow_angle = 0
        
        # 旋转的炒饭粒子
        self.rice_particles = []
        for _ in range(20):
            angle = random.uniform(0, 2 * 3.14159)
            radius = random.uniform(50, 150)
            self.rice_particles.append({
                'angle': angle,
                'radius': radius,
                'speed': random.uniform(0.01, 0.03),
                'size': random.randint(3, 8)
            })
        
    def update(self):
        self.background.update()
        self.rainbow_angle += 0.02
        
        # 更新炒饭粒子
        for p in self.rice_particles:
            p['angle'] += p['speed']
            
    def draw(self, surface):
        self.background.draw(surface)
        
        if self.show_save_slots:
            self._draw_save_slots(surface)
        else:
            self._draw_main_menu(surface)
        
    def _draw_main_menu(self, surface):
        """绘制主菜单界面"""
        # 绘制店名
        title_text = self.title_font.render("彩虹炒饭店", True, Colors.ACCENT)
        title_shadow = self.title_font.render("彩虹炒饭店", True, Colors.OUTLINE)
        
        # 绘制阴影
        surface.blit(title_shadow, (self.screen_width//2 - title_text.get_width()//2 + 4, 
                                   self.screen_height//4 - 100 + 4))
        
        # 绘制主标题
        surface.blit(title_text, (self.screen_width//2 - title_text.get_width()//2, 
                                 self.screen_height//4 - 100))
        
        # 绘制副标题
        subtitle = self.subtitle_font.render("Rainbow Fried Rice", True, Colors.ACCENT2)
        surface.blit(subtitle, (self.screen_width//2 - subtitle.get_width()//2, 
                               self.screen_height//4 - 30))
        
        # 绘制彩虹老板娘
        self._draw_rainbow(surface)
        
        # 绘制旋转的炒饭粒子
        self._draw_rice_particles(surface)
        
        # 绘制按钮
        self.new_game_button.draw(surface)
        self.load_button.draw(surface)
        self.settings_button.draw(surface)
        self.quit_button.draw(surface)
        
    def _draw_save_slots(self, surface):
        """绘制存档选择界面"""
        # 绘制背景
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        surface.blit(overlay, (0, 0))
        
        # 绘制标题
        title_font = load_font(48)
        title = title_font.render("选择存档", True, Colors.ACCENT)
        surface.blit(title, (self.screen_width//2 - title.get_width()//2, 50))
        
        # 绘制存档槽位
        save_system = SaveSystem()
        save_files = save_system.get_save_files()
        
        for i in range(3):  # 最多3个存档槽位
            slot_rect = pygame.Rect(self.screen_width//2 - 200, 150 + i * 120, 400, 100)
            
            # 检查是否有存档
            has_save = any(f"save_{i+1}.json" in f for f in save_files)
            
            # 绘制存档槽位背景
            color = Colors.PANEL if not has_save else Colors.GREEN
            pygame.draw.rect(surface, color, slot_rect, border_radius=10)
            pygame.draw.rect(surface, Colors.ACCENT, slot_rect, 2, border_radius=10)
            
            # 绘制存档信息
            if has_save:
                try:
                    with open(f"saves/save_{i+1}.json", 'r', encoding='utf-8') as f:
                        save_data = json.load(f)
                    save_text = f"存档 {i+1}: 第{save_data.get('day', 1)}天 - ¥{save_data.get('money', 0)}"
                    time_text = f"最后游玩: {datetime.fromisoformat(save_data.get('last_play_time', datetime.now().isoformat())).strftime('%Y-%m-%d %H:%M')}"
                except:
                    save_text = f"存档 {i+1}: 数据损坏"
                    time_text = ""
            else:
                save_text = f"存档 {i+1}: 空"
                time_text = ""
                
            text_font = load_font(24)
            text_surf = text_font.render(save_text, True, Colors.TEXT)
            time_surf = load_font(18).render(time_text, True, Colors.TEXT_DARK)
            
            surface.blit(text_surf, (slot_rect.x + 20, slot_rect.y + 20))
            surface.blit(time_surf, (slot_rect.x + 20, slot_rect.y + 55))
            
            # 创建存档按钮
            if len(self.save_buttons) <= i:
                self.save_buttons.append(Button(slot_rect.x, slot_rect.y, slot_rect.width, slot_rect.height, ""))
                
        # 绘制返回按钮
        self.back_button.draw(surface)
        
    def _draw_rainbow(self, surface):
        # 绘制彩虹老板娘
        center_x = self.screen_width // 2
        center_y = self.screen_height // 4 + 50
        
        # 绘制身体
        body_radius = 60
        pygame.draw.circle(surface, Colors.ACCENT, (center_x, center_y), body_radius)
        
        # 绘制彩虹光环
        halo_radius = body_radius + 30
        for i, color in enumerate(Colors.ACCENT):
            angle = self.rainbow_angle + i * (2 * 3.14159 / 7)
            x = center_x + halo_radius * pygame.math.Vector2(1, 0).rotate(angle * 57.3).x
            y = center_y + halo_radius * pygame.math.Vector2(1, 0).rotate(angle * 57.3).y
            pygame.draw.circle(surface, color, (int(x), int(y)), 10)
            
        # 绘制眼睛
        eye_radius = 10
        eye_offset = 20
        pygame.draw.circle(surface, Colors.TEXT, 
                          (center_x - eye_offset, center_y - 10), eye_radius)
        pygame.draw.circle(surface, Colors.TEXT, 
                          (center_x + eye_offset, center_y - 10), eye_radius)
        
        # 绘制嘴巴
        mouth_rect = pygame.Rect(center_x - 20, center_y + 10, 40, 20)
        pygame.draw.arc(surface, Colors.TEXT, mouth_rect, 3.14159, 2 * 3.14159, 3)
        
        # 绘制文字气泡
        bubble_font = load_font(20)
        bubble_text = bubble_font.render("欢迎光临！", True, Colors.TEXT)
        bubble_rect = pygame.Rect(center_x - 80, center_y - 120, 160, 40)
        pygame.draw.rect(surface, Colors.PANEL, bubble_rect, border_radius=10)
        pygame.draw.rect(surface, Colors.ACCENT, bubble_rect, 2, border_radius=10)
        surface.blit(bubble_text, (center_x - bubble_text.get_width()//2, 
                                  center_y - 110))
        
    def _draw_rice_particles(self, surface):
        center_x = self.screen_width // 2
        center_y = self.screen_height // 4 + 50
        
        for p in self.rice_particles:
            x = center_x + p['radius'] * pygame.math.Vector2(1, 0).rotate(p['angle'] * 57.3).x
            y = center_y + p['radius'] * pygame.math.Vector2(1, 0).rotate(p['angle'] * 57.3).y
            pygame.draw.circle(surface, Colors.RICE, (int(x), int(y)), p['size'])
            
    def handle_event(self, mouse_pos, mouse_click):
        if self.show_save_slots:
            # 处理存档选择界面
            for i, button in enumerate(self.save_buttons):
                if button.update(mouse_pos, mouse_click):
                    return "load", i + 1  # 返回存档槽位号
                    
            if self.back_button.update(mouse_pos, mouse_click):
                self.show_save_slots = False
                self.save_buttons = []
                
        else:
            # 处理主菜单按钮
            new_game_clicked = self.new_game_button.update(mouse_pos, mouse_click)
            load_clicked = self.load_button.update(mouse_pos, mouse_click)
            settings_clicked = self.settings_button.update(mouse_pos, mouse_click)
            quit_clicked = self.quit_button.update(mouse_pos, mouse_click)
            
            if new_game_clicked:
                return "new_game", None
            elif load_clicked:
                self.show_save_slots = True
            elif settings_clicked:
                return "settings", None
            elif quit_clicked:
                return "quit", None
                
        return None, None

class ShopScene:
    """店铺场景"""
    def __init__(self, screen_width, screen_height, game_state, save_slot=1):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.game_state = game_state
        self.save_slot = save_slot
        self.save_system = SaveSystem()
        
        # 炒饭菜单
        self.fried_rice_menu = [
            FriedRice("彩虹特制炒饭", ["鸡蛋", "胡萝卜", "青豆", "肉", "彩虹魔法"], 88, "心情+100"),
            FriedRice("黄金蛋炒饭", ["鸡蛋", "葱花"], 28, "基础体力回复"),
            FriedRice("海鲜炒饭", ["虾仁", "鱿鱼", "鸡蛋", "青豆"], 68, "幸运+50"),
            FriedRice("素菜炒饭", ["胡萝卜", "玉米", "青豆", "香菇"], 38, "健康+30"),
            FriedRice("霸王炒饭", ["牛肉", "鸡肉", "猪肉", "鸡蛋", "各种蔬菜"], 128, "力量MAX"),
            FriedRice("初恋炒饭", ["草莓", "奶油", "彩虹糖"], 58, "回忆+80"),
        ]
        
        # 当前选中的炒饭
        self.selected_rice = None
        
        # 炒饭详情弹窗
        self.show_rice_details = False
        self.rice_details_rect = None
        
        # 营业状态
        self.business_hours = 6  # 6小时营业时间
        self.time_left = self.business_hours * 60  # 转换为分钟
        self.customers_per_day = 8  # 每天最多接待8位顾客
        self.customers_served_today = 0
        self.daily_earnings = 0
        self.daily_perfect_orders = 0
        
        # 创建按钮 - 调整位置避免重叠
        self.back_button = Button(50, 100, 150, 50, "返回", 24)
        self.buy_button = Button(screen_width - 200, screen_height - 100, 150, 50, "推荐", 24)
        self.buy_button.color = Colors.ACCENT
        self.buy_button.hover_color = (255, 130, 200)
        self.save_button = Button(screen_width - 200, 100, 150, 50, "保存游戏", 24)
        
        # 对话系统
        self.dialogue = DialogueSystem()
        
        # 工具提示
        self.tooltip = Tooltip()
        
        # 顾客列表
        self.customers = [
            {"name": "学生小明", "dialogue": "今天考试得了满分，来份炒饭庆祝！", "preference": "黄金蛋炒饭"},
            {"name": "上班族李姐", "dialogue": "加班好累，需要补充能量...", "preference": "霸王炒饭"},
            {"name": "外国游客", "dialogue": "This looks delicious! 彩虹炒饭 please!", "preference": "彩虹特制炒饭"},
            {"name": "健身达人", "dialogue": "需要高蛋白，少油少盐", "preference": "海鲜炒饭"},
            {"name": "养生阿姨", "dialogue": "要清淡点的，不要太油腻", "preference": "素菜炒饭"},
            {"name": "热恋情侣", "dialogue": "想要一份浪漫的炒饭！", "preference": "初恋炒饭"},
            {"name": "美食博主", "dialogue": "我要拍照发朋友圈，来份好看点的！", "preference": "彩虹特制炒饭"},
            {"name": "外卖小哥", "dialogue": "赶时间，快点做！", "preference": "黄金蛋炒饭"},
        ]
        
        # 特殊事件顾客
        self.special_customers = [
            {"name": "神秘食客", "dialogue": "给我来一份...最特别的炒饭。", "preference": "彩虹特制炒饭", "special": True},
            {"name": "美食评论家", "dialogue": "我是来写美食评论的，请给我你的拿手菜。", "preference": "霸王炒饭", "special": True},
        ]
        
        self.current_customer = self._get_random_customer()
        
        # 营业结束标志
        self.business_ended = False
        
        # 启动欢迎对话
        self.dialogue.start_dialogue([
            {"name": "彩虹", "text": f"第{self.game_state.day}天营业开始！"},
            {"name": "彩虹", "text": f"欢迎光临彩虹炒饭店！今天的第一位客人是{self.current_customer['name']}。"},
            {"name": self.current_customer["name"], "text": self.current_customer["dialogue"]},
            {"name": "彩虹", "text": "请从菜单中选择一份炒饭推荐给客人吧！记得考虑客人的喜好哦~"},
        ])
        
    def _get_random_customer(self):
        """随机获取顾客，有几率出现特殊顾客"""
        if random.random() < 0.1 and self.game_state.reputation > 70:  # 10%几率出现特殊顾客
            return random.choice(self.special_customers)
        return random.choice(self.customers)
        
    def update(self):
        self.dialogue.update()
        
        # 更新营业时间（只有在营业中且没有对话时才更新时间）
        if not self.dialogue.is_active and self.time_left > 0 and not self.business_ended:
            self.time_left -= 1 / 60  # 每帧减少1/60分钟
            
            # 自动保存检查（每5分钟自动保存一次）
            if int(self.time_left) % 5 == 0:  # 每5分钟自动保存
                self.auto_save()
        
        # 检查是否结束营业
        if (self.time_left <= 0 or self.customers_served_today >= self.customers_per_day) and not self.business_ended:
            if not self.dialogue.is_active:
                self._end_business_day()
                
    def draw(self, surface):
        # 绘制背景
        surface.fill(Colors.BACKGROUND)
        
        # 绘制标题和状态
        self._draw_status_bar(surface)
        
        # 绘制炒饭菜单
        self._draw_menu(surface)
        
        # 绘制彩虹老板娘
        self._draw_rainbow(surface)
        
        # 绘制当前顾客（只有在有顾客时才绘制）
        if self.current_customer:
            self._draw_customer(surface)
        
        # 绘制对话
        self.dialogue.draw(surface)
        
        # 绘制按钮
        self.back_button.draw(surface)
        self.save_button.draw(surface)
        if self.selected_rice and not self.show_rice_details and not self.business_ended:
            self.buy_button.draw(surface)
            
        # 绘制炒饭详情弹窗
        if self.show_rice_details and self.selected_rice:
            self._draw_rice_details_popup(surface)
            
        # 绘制工具提示
        self.tooltip.draw(surface)
        
    def _draw_status_bar(self, surface):
        """绘制状态栏"""
        # 绘制状态栏背景
        status_bg = pygame.Rect(0, 0, self.screen_width, 80)
        pygame.draw.rect(surface, Colors.PANEL, status_bg)
        pygame.draw.line(surface, Colors.ACCENT, (0, 80), (self.screen_width, 80), 2)
        
        # 绘制天数
        day_font = load_font(28)
        day_text = day_font.render(f"第{self.game_state.day}天", True, Colors.ACCENT)
        surface.blit(day_text, (30, 25))
        
        # 绘制金钱
        money_font = load_font(24)
        money_text = money_font.render(f"💰 ¥{self.game_state.money}", True, Colors.GOLD)
        surface.blit(money_text, (180, 28))
        
        # 绘制心情
        mood_color = Colors.GREEN if self.game_state.mood > 70 else Colors.ACCENT if self.game_state.mood > 30 else Colors.RED
        mood_text = money_font.render(f"😊 {self.game_state.mood}/100", True, mood_color)
        surface.blit(mood_text, (300, 28))
        
        # 绘制声誉
        rep_text = money_font.render(f"⭐ {self.game_state.reputation}/100", True, Colors.ACCENT2)
        surface.blit(rep_text, (450, 28))
        
        # 绘制营业时间
        time_left = max(0, self.time_left)
        hours = int(time_left // 60)
        minutes = int(time_left % 60)
        
        time_color = Colors.GREEN if time_left > 120 else Colors.ACCENT if time_left > 30 else Colors.RED
        time_text = money_font.render(f"🕒 {hours:02d}:{minutes:02d}", True, time_color)
        surface.blit(time_text, (600, 28))
        
        # 绘制今日数据
        today_text = money_font.render(f"今日: {self.customers_served_today}/{self.customers_per_day}客 | ¥{self.daily_earnings}", True, Colors.TEXT)
        surface.blit(today_text, (750, 28))
        
    def _draw_menu(self, surface):
        # 绘制菜单标题
        menu_font = load_font(28)
        menu_title = menu_font.render("今日菜单", True, Colors.TEXT)
        surface.blit(menu_title, (self.screen_width - 400, 100))
        
        # 绘制炒饭列表
        for i, rice in enumerate(self.fried_rice_menu):
            x = self.screen_width - 400
            y = 150 + i * 110
            
            # 绘制炒饭卡片
            card_rect = pygame.Rect(x, y, 350, 100)
            is_selected = (self.selected_rice == rice)
            
            card_color = Colors.ACCENT if is_selected else Colors.PANEL
            pygame.draw.rect(surface, card_color, card_rect, border_radius=10)
            pygame.draw.rect(surface, Colors.OUTLINE, card_rect, 2, border_radius=10)
            
            # 绘制炒饭图标
            rice.draw(surface, x + 20, y + 10, 40)
            
            # 绘制炒饭信息
            info_font = load_font(20)
            name_surf = info_font.render(rice.name, True, Colors.TEXT)
            price_surf = info_font.render(f"¥{rice.price}", True, Colors.GOLD)
            effect_surf = info_font.render(rice.special_effect, True, Colors.ACCENT2)
            
            surface.blit(name_surf, (x + 80, y + 15))
            surface.blit(price_surf, (x + 80, y + 45))
            surface.blit(effect_surf, (x + 200, y + 45))
            
            # 检查鼠标悬停显示工具提示
            mouse_pos = pygame.mouse.get_pos()
            if card_rect.collidepoint(mouse_pos) and not self.show_rice_details:
                tooltip_text = f"{rice.name}\n价格: ¥{rice.price}\n效果: {rice.special_effect}\n配料: {', '.join(rice.ingredients)}"
                self.tooltip.show(tooltip_text, (mouse_pos[0] + 10, mouse_pos[1] + 10))
                
    def _draw_rainbow(self, surface):
        # 绘制彩虹老板娘
        rainbow_x = 200
        rainbow_y = 300
        pygame.draw.circle(surface, Colors.ACCENT, (rainbow_x, rainbow_y), 40)
        
        # 绘制眼睛
        pygame.draw.circle(surface, Colors.TEXT, (rainbow_x - 15, rainbow_y - 10), 8)
        pygame.draw.circle(surface, Colors.TEXT, (rainbow_x + 15, rainbow_y - 10), 8)
        
        # 根据心情绘制嘴巴
        mouth_rect = pygame.Rect(rainbow_x - 20, rainbow_y + 5, 40, 20)
        if self.game_state.mood > 70:
            pygame.draw.arc(surface, Colors.TEXT, mouth_rect, 3.14159, 2 * 3.14159, 3)
        elif self.game_state.mood > 30:
            pygame.draw.line(surface, Colors.TEXT, 
                           (rainbow_x - 15, rainbow_y + 15),
                           (rainbow_x + 15, rainbow_y + 15), 3)
        else:
            pygame.draw.arc(surface, Colors.TEXT, mouth_rect, 0, 3.14159, 3)
            
    def _draw_customer(self, surface):
        """绘制顾客 - 添加了None检查"""
        if not self.current_customer:
            return
            
        customer_font = load_font(24)
        customer_name = customer_font.render(self.current_customer["name"], True, Colors.TEXT)
        
        # 特殊顾客有特殊边框
        is_special = self.current_customer.get("special", False)
        
        # 绘制顾客头像
        customer_rect = pygame.Rect(100, 250, 80, 80)
        pygame.draw.rect(surface, Colors.BUTTON, customer_rect, border_radius=40)
        border_color = Colors.GOLD if is_special else Colors.ACCENT2
        pygame.draw.rect(surface, border_color, customer_rect, 3, border_radius=40)
        
        # 绘制顾客表情
        face_font = load_font(36)
        face_text = face_font.render("😀" if is_special else "🙂", True, Colors.TEXT)
        surface.blit(face_text, (110, 260))
        
        # 绘制偏好提示
        pref_font = load_font(18)
        pref_text = pref_font.render(f"喜欢: {self.current_customer['preference']}", True, Colors.ACCENT2)
        
        surface.blit(customer_name, (70, 340))
        surface.blit(pref_text, (40, 380))
        
        # 如果是特殊顾客，显示特殊标识
        if is_special:
            special_text = pref_font.render("✨ 特殊顾客 ✨", True, Colors.GOLD)
            surface.blit(special_text, (60, 400))
            
    def _draw_rice_details_popup(self, surface):
        """绘制炒饭详情弹窗"""
        # 创建半透明覆盖层
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        surface.blit(overlay, (0, 0))
        
        # 创建详情弹窗
        popup_width = 500
        popup_height = 400
        popup_x = (self.screen_width - popup_width) // 2
        popup_y = (self.screen_height - popup_height) // 2
        
        self.rice_details_rect = pygame.Rect(popup_x, popup_y, popup_width, popup_height)
        
        # 绘制弹窗背景
        pygame.draw.rect(surface, Colors.PANEL, self.rice_details_rect, border_radius=15)
        pygame.draw.rect(surface, Colors.ACCENT, self.rice_details_rect, 3, border_radius=15)
        
        # 绘制关闭按钮
        close_btn = Button(popup_x + popup_width - 40, popup_y + 10, 30, 30, "×", 24)
        close_btn.draw(surface)
        
        # 绘制炒饭图标
        self.selected_rice.draw(surface, popup_x + 20, popup_y + 20, 100)
        
        # 绘制炒饭信息
        title_font = load_font(32)
        detail_font = load_font(22)
        
        title_text = title_font.render(self.selected_rice.name, True, Colors.TEXT)
        price_text = detail_font.render(f"价格: ¥{self.selected_rice.price}", True, Colors.GOLD)
        effect_text = detail_font.render(f"特殊效果: {self.selected_rice.special_effect}", True, Colors.ACCENT2)
        
        surface.blit(title_text, (popup_x + 140, popup_y + 40))
        surface.blit(price_text, (popup_x + 140, popup_y + 85))
        surface.blit(effect_text, (popup_x + 140, popup_y + 115))
        
        # 绘制配料标题
        ingredients_title = detail_font.render("配料:", True, Colors.TEXT_DARK)
        surface.blit(ingredients_title, (popup_x + 30, popup_y + 150))
        
        # 绘制配料列表
        for i, ing in enumerate(self.selected_rice.ingredients):
            icon_rect = pygame.Rect(popup_x + 30 + (i % 5) * 70, popup_y + 180 + (i // 5) * 50, 50, 40)
            pygame.draw.rect(surface, self._get_ingredient_color(ing), icon_rect, border_radius=5)
            pygame.draw.rect(surface, Colors.OUTLINE, icon_rect, 1, border_radius=5)
            
            ing_font = load_font(14)
            ing_text = ing_font.render(ing, True, Colors.TEXT)
            text_rect = ing_text.get_rect(center=icon_rect.center)
            surface.blit(ing_text, text_rect)
            
        # 绘制描述
        desc_font = load_font(18)
        desc_text = "点击菜单中的炒饭可以查看详情，再次点击或点击弹窗外可关闭。"
        wrapped_desc = self._wrap_text(desc_text, desc_font, popup_width - 60)
        for i, line in enumerate(wrapped_desc):
            desc_surf = desc_font.render(line, True, Colors.TEXT_DARK)
            surface.blit(desc_surf, (popup_x + 30, popup_y + popup_height - 60 + i * 25))
            
    def _wrap_text(self, text, font, max_width):
        """将文本换行以适应宽度"""
        words = text.split(' ')
        lines = []
        current_line = ""
        
        for word in words:
            test_line = f"{current_line} {word}".strip()
            if font.size(test_line)[0] <= max_width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word
                
        if current_line:
            lines.append(current_line)
            
        return lines
        
    def _get_ingredient_color(self, ingredient):
        colors = {
            "鸡蛋": Colors.EGG,
            "胡萝卜": Colors.CARROT,
            "青豆": Colors.PEA,
            "肉": Colors.MEAT,
            "彩虹魔法": Colors.ACCENT,
            "葱花": (200, 255, 200),
            "虾仁": (255, 200, 200),
            "鱿鱼": (255, 150, 150),
            "玉米": (255, 255, 150),
            "香菇": (150, 100, 50),
            "牛肉": (139, 69, 19),
            "鸡肉": (255, 200, 150),
            "猪肉": (205, 133, 63),
            "草莓": (255, 100, 100),
            "奶油": (255, 250, 240),
            "彩虹糖": Colors.ACCENT,
        }
        return colors.get(ingredient, Colors.TEXT_DARK)
        
    def handle_event(self, mouse_pos, mouse_click):
        # 处理炒饭详情弹窗
        if self.show_rice_details:
            # 检查是否点击关闭按钮
            close_rect = pygame.Rect(self.rice_details_rect.right - 40, self.rice_details_rect.top + 10, 30, 30)
            if mouse_click and (close_rect.collidepoint(mouse_pos) or not self.rice_details_rect.collidepoint(mouse_pos)):
                self.show_rice_details = False
                return None
                
        # 处理工具提示
        self.tooltip.hide()
        
        # 处理返回按钮
        if self.back_button.update(mouse_pos, mouse_click):
            return "menu"
            
        # 处理保存按钮
        if self.save_button.update(mouse_pos, mouse_click):
            if self.save_game():
                self.dialogue.start_dialogue([
                    {"name": "系统", "text": "游戏已保存！"},
                ])
                
        # 处理推荐按钮
        if self.selected_rice and not self.show_rice_details and self.current_customer and not self.business_ended and self.buy_button.update(mouse_pos, mouse_click):
            self._recommend_rice()
            
        # 处理炒饭选择
        if mouse_click and not self.dialogue.is_active:
            # 检查是否点击了炒饭菜单
            for i, rice in enumerate(self.fried_rice_menu):
                card_rect = pygame.Rect(self.screen_width - 400, 150 + i * 110, 350, 100)
                if card_rect.collidepoint(mouse_pos):
                    if self.selected_rice == rice and not self.show_rice_details:
                        # 再次点击相同的炒饭，显示详情
                        self.show_rice_details = True
                    else:
                        self.selected_rice = rice
                    break
                    
        # 处理对话点击
        if mouse_click and self.dialogue.is_active:
            dialogue_finished = self.dialogue.handle_click()
            if dialogue_finished and self.business_ended:
                # 对话结束且营业已结束，开始新的一天
                self._start_new_day()
                
        return None
        
    def _recommend_rice(self):
        """推荐炒饭给顾客"""
        if not self.selected_rice or not self.current_customer:
            return
            
        # 消耗营业时间
        self.time_left -= 10  # 每推荐一次消耗10分钟
        
        # 更新顾客服务计数
        self.customers_served_today += 1
        self.game_state.customers_served += 1
        
        # 计算推荐结果
        is_perfect = self.selected_rice.name == self.current_customer["preference"]
        is_special = self.current_customer.get("special", False)
        
        # 计算心情变化
        mood_change = 0
        rep_change = 0
        
        if is_perfect:
            mood_change = 25 if is_special else 15
            rep_change = 5 if is_special else 3
            result = "perfect"
            self.daily_perfect_orders += 1
            self.game_state.perfect_orders += 1
        elif any(ing in self.selected_rice.ingredients for ing in ["肉", "海鲜", "彩虹魔法"]):
            mood_change = 10
            rep_change = 1
            result = "good"
        else:
            mood_change = -15
            rep_change = -2
            result = "bad"
            
        # 计算收入
        earnings = self.selected_rice.price
        if is_perfect and is_special:
            earnings *= 2  # 特殊顾客完美推荐双倍奖励
            
        self.game_state.money += earnings
        self.game_state.total_earnings += earnings
        self.daily_earnings += earnings
        
        # 更新心情和声誉
        self.game_state.mood = max(0, min(100, self.game_state.mood + mood_change))
        self.game_state.reputation = max(0, min(100, self.game_state.reputation + rep_change))
        
        # 显示结果对话
        result_texts = {
            "perfect": [
                {"name": self.current_customer["name"], "text": "这正是我想要的！太棒了！"},
                {"name": "系统", "text": f"完美推荐！获得 ¥{earnings}，心情+{mood_change}，声誉+{rep_change}"},
            ],
            "good": [
                {"name": self.current_customer["name"], "text": "味道不错，谢谢！"},
                {"name": "系统", "text": f"推荐成功！获得 ¥{earnings}，心情+{mood_change}，声誉+{rep_change}"},
            ],
            "bad": [
                {"name": self.current_customer["name"], "text": "呃...这不是我想要的..."},
                {"name": "系统", "text": f"推荐失败！获得 ¥{earnings}，心情{mood_change}，声誉{rep_change}"},
            ]
        }
        
        self.dialogue.start_dialogue(result_texts[result])
        
        # 更新顾客
        if self.customers_served_today < self.customers_per_day and self.time_left > 0:
            self.current_customer = self._get_random_customer()
        else:
            self.current_customer = None
            
        # 重置选择
        self.selected_rice = None
        
    def _end_business_day(self):
        """结束当日营业"""
        self.business_ended = True
        
        # 计算当日表现
        perfect_rate = (self.daily_perfect_orders / max(1, self.customers_served_today) * 100)
        
        # 根据表现给予额外奖励
        bonus = 0
        if perfect_rate >= 80:
            bonus = 200
            bonus_text = "表现完美！额外奖励 ¥200"
        elif perfect_rate >= 50:
            bonus = 100
            bonus_text = "表现良好！额外奖励 ¥100"
        else:
            bonus_text = "继续努力！"
            
        self.game_state.money += bonus
        self.daily_earnings += bonus
        
        # 结束一天
        self.game_state.end_day()
        
        # 显示当日统计
        stats_dialogue = [
            {"name": "系统", "text": f"=== 第{self.game_state.day-1}天营业结束 ==="},
            {"name": "系统", "text": f"今日接待: {self.customers_served_today}位顾客"},
            {"name": "系统", "text": f"完美推荐: {self.daily_perfect_orders}次 ({perfect_rate:.1f}%)"},
            {"name": "系统", "text": f"今日收入: ¥{self.daily_earnings}"},
            {"name": "系统", "text": f"当前资金: ¥{self.game_state.money}"},
            {"name": "系统", "text": f"声誉等级: {self.game_state.reputation}/100"},
            {"name": "系统", "text": bonus_text},
            {"name": "系统", "text": "点击继续开始新的一天..."},
        ]
        
        self.dialogue.start_dialogue(stats_dialogue)
        
        # 自动保存
        self.save_game()
        
    def _start_new_day(self):
        """开始新的一天"""
        # 重置所有每日数据
        self.time_left = self.business_hours * 60
        self.customers_served_today = 0
        self.daily_earnings = 0
        self.daily_perfect_orders = 0
        self.business_ended = False
        
        # 获取新顾客
        self.current_customer = self._get_random_customer()
        
        # 显示新一天的对话
        self.dialogue.start_dialogue([
            {"name": "彩虹", "text": f"第{self.game_state.day}天营业开始！"},
            {"name": "彩虹", "text": f"欢迎光临彩虹炒饭店！今天的第一位客人是{self.current_customer['name']}。"},
            {"name": self.current_customer["name"], "text": self.current_customer["dialogue"]},
            {"name": "彩虹", "text": "请从菜单中选择一份炒饭推荐给客人吧！记得考虑客人的喜好哦~"},
        ])
        
    def save_game(self):
        """保存游戏"""
        save_data = self.game_state.to_dict()
        return self.save_system.save_game(save_data, self.save_slot)
        
    def auto_save(self):
        """自动保存"""
        self.save_game()

class SettingsMenu:
    """设置菜单"""
    def __init__(self, screen_width, screen_height, game_state):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.game_state = game_state
        
        self.back_button = Button(50, 50, 150, 50, "返回", 24)
        self.show_stats = False
        self.stats_button = Button(screen_width - 200, 50, 150, 50, "游戏统计", 24)
        
        # 设置选项
        self.options = [
            {"name": "音量", "value": 80, "type": "slider"},
            {"name": "音效", "value": 100, "type": "slider"},
            {"name": "对话速度", "value": 50, "type": "slider"},
            {"name": "显示FPS", "value": True, "type": "toggle"},
            {"name": "自动保存", "value": True, "type": "toggle"},
            {"name": "动画效果", "value": True, "type": "toggle"},
        ]
        
        self.slider_being_dragged = None
        
    def update(self):
        pass
        
    def draw(self, surface):
        # 绘制背景
        surface.fill(Colors.BACKGROUND)
        
        if self.show_stats:
            self._draw_stats(surface)
        else:
            self._draw_settings(surface)
        
    def _draw_settings(self, surface):
        """绘制设置界面"""
        # 绘制标题
        title_font = load_font(48)
        title = title_font.render("设置", True, Colors.ACCENT)
        surface.blit(title, (self.screen_width//2 - title.get_width()//2, 50))
        
        # 绘制设置选项
        option_font = load_font(28)
        for i, option in enumerate(self.options):
            y = 150 + i * 70
            
            # 绘制选项名
            name_text = option_font.render(option["name"], True, Colors.TEXT)
            surface.blit(name_text, (200, y))
            
            if option["type"] == "slider":
                self._draw_slider(surface, 400, y, i, option)
            elif option["type"] == "toggle":
                self._draw_toggle(surface, 400, y, i, option)
                
        # 绘制返回按钮和统计按钮
        self.back_button.draw(surface)
        self.stats_button.draw(surface)
        
    def _draw_stats(self, surface):
        """绘制游戏统计界面"""
        # 绘制标题
        title_font = load_font(48)
        title = title_font.render("游戏统计", True, Colors.ACCENT)
        surface.blit(title, (self.screen_width//2 - title.get_width()//2, 50))
        
        # 绘制统计面板
        stats_rect = pygame.Rect(100, 120, self.screen_width - 200, self.screen_height - 200)
        pygame.draw.rect(surface, Colors.PANEL, stats_rect, border_radius=15)
        pygame.draw.rect(surface, Colors.ACCENT, stats_rect, 3, border_radius=15)
        
        # 计算游玩时间
        play_time = datetime.now() - self.game_state.game_start_time
        days = play_time.days
        hours = play_time.seconds // 3600
        minutes = (play_time.seconds % 3600) // 60
        
        # 统计数据
        stats = [
            f"当前天数: 第{self.game_state.day}天",
            f"总游玩天数: {self.game_state.days_played}天",
            f"当前资金: ¥{self.game_state.money}",
            f"累计收入: ¥{self.game_state.total_earnings}",
            f"累计顾客: {self.game_state.customers_served}位",
            f"完美推荐: {self.game_state.perfect_orders}次",
            f"当前心情: {self.game_state.mood}/100",
            f"当前声誉: {self.game_state.reputation}/100",
            f"游玩时间: {days}天{hours}小时{minutes}分钟",
            f"最后游玩: {self.game_state.last_play_time.strftime('%Y年%m月%d日 %H:%M')}",
        ]
        
        # 绘制统计数据
        stats_font = load_font(24)
        for i, stat in enumerate(stats):
            if i < len(stats) / 2:
                x = 150
                y = 150 + i * 45
            else:
                x = self.screen_width // 2 + 50
                y = 150 + (i - len(stats) // 2) * 45
                
            stat_text = stats_font.render(stat, True, Colors.TEXT)
            surface.blit(stat_text, (x, y))
            
        # 绘制返回按钮
        self.back_button.draw(surface)
        
    def _draw_slider(self, surface, x, y, index, option):
        slider_width = 300
        slider_height = 20
        
        # 绘制滑动条背景
        slider_bg = pygame.Rect(x, y + 15, slider_width, slider_height)
        pygame.draw.rect(surface, Colors.PANEL, slider_bg, border_radius=10)
        
        # 绘制滑动条填充
        fill_width = int(slider_width * option["value"] / 100)
        fill_rect = pygame.Rect(x, y + 15, fill_width, slider_height)
        pygame.draw.rect(surface, Colors.ACCENT, fill_rect, border_radius=10)
        
        # 绘制滑块
        thumb_x = x + fill_width - 10
        thumb_rect = pygame.Rect(thumb_x, y + 10, 20, 30)
        pygame.draw.rect(surface, Colors.TEXT, thumb_rect, border_radius=5)
        
        # 绘制数值
        value_font = load_font(24)
        value_text = value_font.render(f"{option['value']}%", True, Colors.TEXT)
        surface.blit(value_text, (x + slider_width + 20, y))
        
    def _draw_toggle(self, surface, x, y, index, option):
        toggle_width = 60
        toggle_height = 30
        
        # 绘制切换按钮背景
        toggle_bg = pygame.Rect(x, y, toggle_width, toggle_height)
        color = Colors.ACCENT if option["value"] else Colors.PANEL
        pygame.draw.rect(surface, color, toggle_bg, border_radius=15)
        pygame.draw.rect(surface, Colors.TEXT, toggle_bg, 2, border_radius=15)
        
        # 绘制圆形滑块
        thumb_x = x + toggle_width - 20 if option["value"] else x + 20
        pygame.draw.circle(surface, Colors.TEXT, (thumb_x, y + toggle_height//2), 12)
        
    def handle_event(self, mouse_pos, mouse_click, mouse_down):
        # 处理返回按钮
        if self.back_button.update(mouse_pos, mouse_click):
            if self.show_stats:
                self.show_stats = False
            else:
                return "menu"
            
        # 处理统计按钮
        if self.stats_button.update(mouse_pos, mouse_click):
            self.show_stats = not self.show_stats
            
        # 处理设置选项
        if not self.show_stats:
            for i, option in enumerate(self.options):
                y = 150 + i * 70
                
                if option["type"] == "slider":
                    slider_rect = pygame.Rect(400, y + 10, 300, 30)
                    
                    if mouse_down and slider_rect.collidepoint(mouse_pos):
                        self.slider_being_dragged = i
                        
                    if not pygame.mouse.get_pressed()[0]:
                        self.slider_being_dragged = None
                        
                    if self.slider_being_dragged == i:
                        # 更新滑块值
                        rel_x = mouse_pos[0] - 400
                        value = max(0, min(100, int(rel_x * 100 / 300)))
                        option["value"] = value
                        
                elif option["type"] == "toggle":
                    toggle_rect = pygame.Rect(400, y, 60, 30)
                    if toggle_rect.collidepoint(mouse_pos) and mouse_click:
                        option["value"] = not option["value"]
                        
        return None

class Game:
    """主游戏类"""
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("彩虹炒饭店 - Rainbow Fried Rice Shop")
        
        # 游戏状态
        self.current_scene = "menu"
        self.game_state = GameState()
        self.save_slot = 1
        
        # 初始化场景
        self.menu = MainMenu(self.screen_width, self.screen_height)
        self.shop = None
        self.settings = SettingsMenu(self.screen_width, self.screen_height, self.game_state)
        
        # 游戏时钟
        self.clock = pygame.time.Clock()
        self.fps = 60
        
        # 鼠标状态
        self.mouse_click = False
        self.mouse_down = False
        
    def run(self):
        """运行游戏主循环"""
        running = True
        
        while running:
            # 处理事件
            self.mouse_click = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # 左键
                        self.mouse_click = True
                        self.mouse_down = True
                elif event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                        self.mouse_down = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.current_scene == "shop" or self.current_scene == "settings":
                            self.current_scene = "menu"
                        else:
                            running = False
                    elif event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                        # Ctrl+S 快速保存
                        if self.current_scene == "shop" and self.shop:
                            if self.shop.save_game():
                                # 显示保存成功消息
                                if self.shop:
                                    self.shop.dialogue.start_dialogue([
                                        {"name": "系统", "text": "游戏已保存！"},
                                    ])
            
            mouse_pos = pygame.mouse.get_pos()
            
            # 更新当前场景
            if self.current_scene == "menu":
                self.menu.update()
                action, slot = self.menu.handle_event(mouse_pos, self.mouse_click)
                    
                if action == "new_game":
                    self.game_state = GameState()
                    self.save_slot = 1
                    self.shop = ShopScene(self.screen_width, self.screen_height, self.game_state, self.save_slot)
                    self.current_scene = "shop"
                elif action == "load":
                    if slot:
                        self.load_game(slot)
                elif action == "settings":
                    self.current_scene = "settings"
                elif action == "quit":
                    running = False
                    
            elif self.current_scene == "shop" and self.shop:
                self.shop.update()
                result = self.shop.handle_event(mouse_pos, self.mouse_click)
                if result == "menu":
                    self.current_scene = "menu"
                    
            elif self.current_scene == "settings":
                self.settings.update()
                result = self.settings.handle_event(mouse_pos, self.mouse_click, self.mouse_down)
                if result == "menu":
                    self.current_scene = "menu"
            
            # 绘制当前场景
            if self.current_scene == "menu":
                self.menu.draw(self.screen)
            elif self.current_scene == "shop" and self.shop:
                self.shop.draw(self.screen)
            elif self.current_scene == "settings":
                self.settings.draw(self.screen)
            
            # 显示FPS（如果设置中开启）
            if any(opt["name"] == "显示FPS" and opt["value"] for opt in self.settings.options):
                fps_text = load_font(20).render(f"FPS: {int(self.clock.get_fps())}", True, Colors.ACCENT2)
                self.screen.blit(fps_text, (10, 10))
            
            pygame.display.flip()
            self.clock.tick(self.fps)
        
        pygame.quit()
        sys.exit()
    
    def load_game(self, slot):
        """加载游戏"""
        save_system = SaveSystem()
        save_data = save_system.load_game(slot)
        
        if save_data:
            self.game_state.from_dict(save_data)
            self.save_slot = slot
            self.shop = ShopScene(self.screen_width, self.screen_height, self.game_state, self.save_slot)
            self.current_scene = "shop"
            
            # 显示加载成功消息
            if self.shop:
                self.shop.dialogue.start_dialogue([
                    {"name": "系统", "text": f"成功加载第{self.game_state.day}天的存档！"},
                    {"name": "系统", "text": f"资金: ¥{self.game_state.money}，声誉: {self.game_state.reputation}"},
                ])

# 运行游戏
if __name__ == "__main__":
    game = Game()
    game.run()