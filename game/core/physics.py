"""Physics engine for gravity and collisions"""

import math
from typing import List, Tuple


class PhysicsConfig:
    """Physics parameters"""
    GRAVITY_NORMAL = 0.5
    GRAVITY_LOW = 0.2
    GRAVITY_HIGH = 1.0
    TERMINAL_VELOCITY = 15
    FRICTION_NORMAL = 0.9
    FRICTION_LOW = 0.3  # Low friction zone


class PhysicsEngine:
    """Handles physics simulation"""
    
    def __init__(self, config=None):
        self.config = config or {}
        self.gravity_scale = self.config.get('gravity', PhysicsConfig.GRAVITY_NORMAL)
        self.friction = PhysicsConfig.FRICTION_NORMAL
        self.terminal_velocity = self.config.get('terminal_velocity', PhysicsConfig.TERMINAL_VELOCITY)
    
    def apply_gravity(self, entity, gravity_vector: Tuple[float, float], dt: float):
        """Apply gravity to an entity"""
        gx, gy = gravity_vector
        
        # Apply gravity acceleration
        entity.velocity_x += gx * self.gravity_scale * dt * 60  # Normalize to 60 FPS
        entity.velocity_y += gy * self.gravity_scale * dt * 60
        
        # Cap terminal velocity
        mag = math.sqrt(entity.velocity_x**2 + entity.velocity_y**2)
        if mag > self.terminal_velocity:
            scale = self.terminal_velocity / mag
            entity.velocity_x *= scale
            entity.velocity_y *= scale
    
    def apply_friction(self, entity, dt: float, apply_friction=True):
        """Apply friction to entity movement"""
        if apply_friction:
            entity.velocity_x *= self.friction
            entity.velocity_y *= self.friction
    
    def detect_collisions(self, entity, platforms: List, obstacles: List = None) -> List:
        """Detect collisions with platforms and obstacles"""
        collisions = []
        
        # Check platforms
        for platform in platforms:
            if self.check_aabb(entity, platform):
                collisions.append(('platform', platform))
        
        # Check obstacles
        if obstacles:
            for obstacle in obstacles:
                if self.check_aabb(entity, obstacle):
                    collisions.append(('obstacle', obstacle))
        
        return collisions
    
    @staticmethod
    def check_aabb(entity1, entity2) -> bool:
        """AABB collision check"""
        return (entity1.x < entity2.x + entity2.width and
                entity1.x + entity1.width > entity2.x and
                entity1.y < entity2.y + entity2.height and
                entity1.y + entity1.height > entity2.y)
    
    def resolve_collision(self, entity, platform, gravity_vector):
        """Resolve collision response"""
        # Simple collision response - push entity out
        dx = (entity.x + entity.width / 2) - (platform.x + platform.width / 2)
        dy = (entity.y + entity.height / 2) - (platform.y + platform.height / 2)
        
        if abs(dx) > abs(dy):  # Horizontal collision
            if dx > 0:
                entity.x = platform.x + platform.width
            else:
                entity.x = platform.x - entity.width
            entity.velocity_x = 0
        else:  # Vertical collision
            if dy > 0:
                entity.y = platform.y + platform.height
            else:
                entity.y = platform.y - entity.height
            entity.velocity_y = 0
            entity.on_ground = True
    
    def update_entity(self, entity, gravity_vector, platforms, obstacles, dt: float):
        """Full physics update for entity"""
        # Apply gravity
        self.apply_gravity(entity, gravity_vector, dt)
        
        # Update position based on velocity
        entity.x += entity.velocity_x
        entity.y += entity.velocity_y
        
        # Collision detection and response
        collisions = self.detect_collisions(entity, platforms, obstacles)
        entity.on_ground = False
        
        for collision_type, collision_entity in collisions:
            if collision_type == 'platform':
                self.resolve_collision(entity, collision_entity, gravity_vector)
            elif collision_type == 'obstacle':
                # Obstacle hit resets player
                entity.hit_obstacle = True
