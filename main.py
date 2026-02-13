#!/usr/bin/env python3
"""
Gravity Platformer - Main Game Entry Point

A 2D platformer where players can change gravity direction to move on 
floors, walls, and ceilings.

Run: python3 main.py
"""

import sys
import json
import pygame
from pathlib import Path

from game.core import Game, GameState, Player, Platform, Checkpoint, Obstacle
from game.core.physics import PhysicsEngine
from game.core.gravity import GravitySystem, GravityDirection
from game.rendering import Renderer, ParticleSystem, ScreenShake


class GravityPlatformer:
    """Main game class - orchestrates all systems"""
    
    def __init__(self, config_file="config.json"):
        """Initialize the game"""
        self.config = self.load_config(config_file)
        self.running = True
        self.game = None
        
        # Initialize systems
        self.renderer = Renderer(
            self.config['game']['width'],
            self.config['game']['height'],
            self.config['game']['fps']
        )
        self.physics_engine = PhysicsEngine(self.config['physics'])
        self.gravity_system = GravitySystem()
        self.particle_system = ParticleSystem()
        self.screen_shake = ScreenShake()
        
        self.timer = 0.0
        self.spawn_x = self.config['player']['start_x']
        self.spawn_y = self.config['player']['start_y']
        
        print("🎮 Gravity Platformer Initialized")
        print(f"   Resolution: {self.config['game']['width']}x{self.config['game']['height']}")
        print(f"   FPS: {self.config['game']['fps']}")
    
    @staticmethod
    def load_config(config_file):
        """Load game configuration from JSON"""
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"❌ Config file not found: {config_file}")
            sys.exit(1)
    
    def init_level(self):
        """Initialize game level"""
        width = self.config['game']['width']
        height = self.config['game']['height']
        
        # Create game
        self.game = Game(self.config)
        
        # Create player
        self.game.player = Player(self.spawn_x, self.spawn_y)
        
        # Create platforms (simple test level)
        platforms = [
            # Floor
            Platform(0, height - 50, width, 50),
            # Some platforms
            Platform(100, height - 200, 150, 30),
            Platform(350, height - 150, 150, 30),
            Platform(600, height - 250, 150, 30),
            # Walls (optional)
            Platform(-50, 0, 50, height),  # Left wall
            Platform(width, 0, 50, height),  # Right wall
        ]
        self.game.platforms = platforms
        
        # Create checkpoints
        checkpoint1 = Checkpoint(100, height - 220)
        checkpoint2 = Checkpoint(350, height - 170)
        checkpoint3 = Checkpoint(600, height - 270)
        self.game.checkpoints = [checkpoint1, checkpoint2, checkpoint3]
        
        # Create obstacles
        obstacle1 = Obstacle(250, height - 100, 40, 40)
        obstacle2 = Obstacle(500, height - 200, 40, 40)
        self.game.obstacles = [obstacle1, obstacle2]
        
        # Create goal
        self.game.goal = {'x': width - 80, 'y': height - 100}
        
        # Reset timer
        self.timer = 0.0
    
    def handle_input(self):
        """Handle player input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    self.game.player.jump()
                elif event.key == pygame.K_q:
                    self.gravity_system.prev_gravity()
                    self.particle_system.emit_gravity_change_particles(
                        self.game.player.x + self.game.player.width // 2,
                        self.game.player.y + self.game.player.height // 2
                    )
                elif event.key == pygame.K_e:
                    self.gravity_system.next_gravity()
                    self.particle_system.emit_gravity_change_particles(
                        self.game.player.x + self.game.player.width // 2,
                        self.game.player.y + self.game.player.height // 2
                    )
        
        # Continuous key input for movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.game.player.move(-1)
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.game.player.move(1)
        else:
            self.game.player.stop_move()
    
    def update(self, dt):
        """Update game state"""
        if not self.game:
            return
        
        # Update gravity system
        self.gravity_system.update(dt)
        
        # Update physics
        gravity_vector = self.gravity_system.get_gravity_vector()
        self.physics_engine.update_entity(
            self.game.player,
            gravity_vector,
            self.game.platforms,
            self.game.obstacles,
            dt
        )
        
        # Check obstacle collision
        if self.game.player.hit_obstacle:
            self.game.player.x = self.spawn_x
            self.game.player.y = self.spawn_y
            self.game.player.velocity_x = 0
            self.game.player.velocity_y = 0
            self.game.player.hit_obstacle = False
            self.timer = 0.0
            self.screen_shake.trigger(10, 0.1)
            self.particle_system.emit_impact_particles(
                self.game.player.x + self.game.player.width // 2,
                self.game.player.y + self.game.player.height // 2,
                count=10
            )
        
        # Check goal
        goal_collision = (
            self.game.player.x < self.game.goal['x'] + 30 and
            self.game.player.x + self.game.player.width > self.game.goal['x'] - 30 and
            self.game.player.y < self.game.goal['y'] + 30 and
            self.game.player.y + self.game.player.height > self.game.goal['y'] - 30
        )
        
        if goal_collision:
            print(f"✅ Level Complete! Time: {self.timer:.1f}s")
            self.init_level()  # Reset level
        
        # Update particles and effects
        self.particle_system.update(dt)
        self.screen_shake.update(dt)
        
        # Update timer
        self.timer += dt
        
        # Boundary check (reset if fall off screen)
        width = self.config['game']['width']
        height = self.config['game']['height']
        if self.game.player.y > height + 100:
            self.game.player.x = self.spawn_x
            self.game.player.y = self.spawn_y
            self.game.player.velocity_x = 0
            self.game.player.velocity_y = 0
            self.timer = 0.0
    
    def render(self):
        """Render game"""
        if not self.game:
            return
        
        # Clear screen
        self.renderer.clear((30, 30, 40))
        
        # Get screen shake offset
        shake_x, shake_y = self.screen_shake.get_offset()
        
        # Draw platforms
        for platform in self.game.platforms:
            self.renderer.draw_platform(platform)
        
        # Draw checkpoints
        for checkpoint in self.game.checkpoints:
            self.renderer.draw_checkpoint(checkpoint)
        
        # Draw obstacles
        for obstacle in self.game.obstacles:
            self.renderer.draw_obstacle(obstacle)
        
        # Draw goal
        self.renderer.draw_goal(self.game.goal['x'], self.game.goal['y'])
        
        # Draw player
        rotation = self.gravity_system.get_rotation_angle()
        self.renderer.draw_player(self.game.player, rotation)
        
        # Draw particles
        self.particle_system.render(self.renderer)
        
        # Draw UI
        gravity_name = self.gravity_system.current_gravity.name
        self.renderer.draw_ui(self.timer, gravity_name)
        
        # Draw velocity info
        velocity = (self.game.player.velocity_x ** 2 + self.game.player.velocity_y ** 2) ** 0.5
        self.renderer.draw_text(f"Vel: {velocity:.1f}", 10, 70, (200, 200, 200), "small")
        
        # Flip display
        self.renderer.flip()
    
    def run(self):
        """Main game loop"""
        print("▶️  Starting game loop...")
        print("🎮 Controls:")
        print("   Arrow Keys / WASD - Move")
        print("   SPACE - Jump")
        print("   Q/E - Change Gravity")
        print("   ESC - Quit")
        print()
        
        try:
            self.init_level()
            
            while self.running:
                # Handle input
                self.handle_input()
                
                # Update
                dt = self.renderer.tick()
                self.update(dt)
                
                # Render
                self.render()
                
        except KeyboardInterrupt:
            print("\n✅ Game stopped by user")
        except Exception as e:
            print(f"❌ Error: {e}")
            raise
        finally:
            self.quit()
    
    def quit(self):
        """Shutdown game"""
        self.running = False
        self.renderer.quit()
        print("🛑 Shutting down...")


if __name__ == "__main__":
    game = GravityPlatformer()
    game.run()

