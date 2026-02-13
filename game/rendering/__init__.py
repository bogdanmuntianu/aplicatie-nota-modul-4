"""Rendering and visual effects"""

import pygame
import math
from typing import Tuple


class Renderer:
    """Main renderer - handles all drawing"""
    
    def __init__(self, width, height, fps=60, title="Gravity Platformer"):
        self.width = width
        self.height = height
        self.fps = fps
        self.title = title
        self.clock = pygame.time.Clock()
        self.screen = None
        self.font = None
        self.init_pygame()
    
    def init_pygame(self):
        """Initialize Pygame"""
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption(self.title)
        self.font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 18)
    
    def clear(self, color=(30, 30, 40)):
        """Clear screen"""
        self.screen.fill(color)
    
    def draw_rectangle(self, x, y, width, height, color, rotation=0):
        """Draw rectangle"""
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(self.screen, color, rect)
    
    def draw_circle(self, x, y, radius, color):
        """Draw circle"""
        pygame.draw.circle(self.screen, color, (int(x), int(y)), int(radius))
    
    def draw_text(self, text, x, y, color=(255, 255, 255), size="normal"):
        """Draw text"""
        font = self.font if size == "normal" else self.small_font
        surface = font.render(str(text), True, color)
        self.screen.blit(surface, (x, y))
    
    def draw_player(self, player, rotation=0):
        """Draw player with rotation"""
        x, y = int(player.x), int(player.y)
        w, h = int(player.width), int(player.height)
        
        # Draw player as a rotated rectangle
        if rotation == 0:
            pygame.draw.rect(self.screen, (100, 200, 255), (x, y, w, h))
        else:
            # Create a surface and rotate it
            surface = pygame.Surface((w, h), pygame.SRCALPHA)
            pygame.draw.rect(surface, (100, 200, 255), (0, 0, w, h))
            rotated = pygame.transform.rotate(surface, rotation)
            rect = rotated.get_rect(center=(x + w//2, y + h//2))
            self.screen.blit(rotated, rect)
        
        # Draw eyes
        eye_color = (255, 255, 255)
        if rotation == 0:
            pygame.draw.circle(self.screen, eye_color, (x + 5, y + 5), 2)
            pygame.draw.circle(self.screen, eye_color, (x + w - 5, y + 5), 2)
        elif rotation == 90:
            pygame.draw.circle(self.screen, eye_color, (x + w - 5, y + 5), 2)
            pygame.draw.circle(self.screen, eye_color, (x + w - 5, y + h - 5), 2)
        elif rotation == 180:
            pygame.draw.circle(self.screen, eye_color, (x + 5, y + h - 5), 2)
            pygame.draw.circle(self.screen, eye_color, (x + w - 5, y + h - 5), 2)
        elif rotation == 270:
            pygame.draw.circle(self.screen, eye_color, (x + 5, y + 5), 2)
            pygame.draw.circle(self.screen, eye_color, (x + 5, y + h - 5), 2)
    
    def draw_platform(self, platform, color=(100, 100, 100)):
        """Draw platform"""
        pygame.draw.rect(self.screen, color, 
                        (int(platform.x), int(platform.y), 
                         int(platform.width), int(platform.height)))
        pygame.draw.rect(self.screen, (150, 150, 150), 
                        (int(platform.x), int(platform.y), 
                         int(platform.width), int(platform.height)), 2)
    
    def draw_checkpoint(self, checkpoint, color=(0, 255, 0)):
        """Draw checkpoint"""
        pygame.draw.rect(self.screen, color, 
                        (int(checkpoint.x), int(checkpoint.y), 
                         int(checkpoint.width), int(checkpoint.height)))
        pygame.draw.rect(self.screen, (255, 255, 255), 
                        (int(checkpoint.x), int(checkpoint.y), 
                         int(checkpoint.width), int(checkpoint.height)), 2)
    
    def draw_obstacle(self, obstacle, color=(255, 100, 100)):
        """Draw obstacle"""
        pygame.draw.rect(self.screen, color, 
                        (int(obstacle.x), int(obstacle.y), 
                         int(obstacle.width), int(obstacle.height)))
    
    def draw_goal(self, x, y, size=30, color=(255, 255, 0)):
        """Draw goal marker"""
        pygame.draw.circle(self.screen, color, (int(x), int(y)), int(size))
        pygame.draw.circle(self.screen, (255, 255, 255), (int(x), int(y)), int(size), 2)
    
    def draw_ui(self, timer=0, gravity_name="DOWN"):
        """Draw UI elements"""
        # Timer
        self.draw_text(f"Time: {timer:.1f}s", 10, 10, (255, 255, 255), "normal")
        
        # Gravity indicator
        gravity_colors = {
            "DOWN": (255, 100, 100),
            "UP": (100, 200, 255),
            "LEFT": (100, 255, 100),
            "RIGHT": (255, 200, 100),
        }
        color = gravity_colors.get(gravity_name, (255, 255, 255))
        self.draw_text(f"Gravity: {gravity_name}", 10, 40, color, "normal")
        
        # Controls hint
        self.draw_text("ARROW KEYS: Move | SPACE: Jump | Q/E: Change Gravity | ESC: Quit", 
                      10, self.height - 30, (200, 200, 200), "small")
    
    def flip(self):
        """Display rendered frame"""
        pygame.display.flip()
    
    def tick(self):
        """Tick clock and return dt"""
        dt = self.clock.tick(self.fps) / 1000.0
        return dt
    
    def quit(self):
        """Cleanup"""
        pygame.quit()


class ParticleSystem:
    """Particle effects"""
    
    def __init__(self):
        self.particles = []
    
    def emit_gravity_change_particles(self, x, y, count=5):
        """Emit particles when gravity changes"""
        import random
        for _ in range(count):
            vx = random.uniform(-3, 3)
            vy = random.uniform(-3, 3)
            self.particles.append({
                'x': x,
                'y': y,
                'vx': vx,
                'vy': vy,
                'life': 0.5,
                'max_life': 0.5,
                'color': (150, 255, 150)
            })
    
    def emit_impact_particles(self, x, y, count=3):
        """Emit particles on impact"""
        import random
        for _ in range(count):
            vx = random.uniform(-2, 2)
            vy = random.uniform(-2, 2)
            self.particles.append({
                'x': x,
                'y': y,
                'vx': vx,
                'vy': vy,
                'life': 0.3,
                'max_life': 0.3,
                'color': (255, 150, 100)
            })
    
    def update(self, dt):
        """Update and remove dead particles"""
        for particle in self.particles[:]:
            particle['life'] -= dt
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            
            if particle['life'] <= 0:
                self.particles.remove(particle)
    
    def render(self, renderer):
        """Draw particles"""
        for particle in self.particles:
            alpha = (particle['life'] / particle['max_life']) * 255
            size = max(1, int((particle['life'] / particle['max_life']) * 3))
            renderer.draw_circle(particle['x'], particle['y'], size, particle['color'])


class ScreenShake:
    """Screen shake effect on impact"""
    
    def __init__(self):
        self.intensity = 0
        self.duration = 0
    
    def trigger(self, intensity=5, duration=0.1):
        """Trigger screen shake"""
        self.intensity = intensity
        self.duration = duration
    
    def update(self, dt):
        """Update shake effect"""
        if self.duration > 0:
            self.duration -= dt
        else:
            self.intensity = 0
    
    def get_offset(self):
        """Get offset for shake effect"""
        import random
        if self.intensity > 0:
            return (random.randint(-int(self.intensity), int(self.intensity)),
                   random.randint(-int(self.intensity), int(self.intensity)))
        return (0, 0)


class VisualEffects:
    """Visual polish - trails, animations, etc."""
    
    @staticmethod
    def create_fall_trail(player_x, player_y):
        """Create trail effect for falling"""
        # TODO: Generate trail particles
        pass
    
    @staticmethod
    def rotate_player(renderer, player, angle):
        """Smoothly rotate player based on gravity"""
        # TODO: Animate rotation
        pass
    
    @staticmethod
    def animate_background(gradient_color):
        """Animate background gradient"""
        # TODO: Animate gradient
        pass
