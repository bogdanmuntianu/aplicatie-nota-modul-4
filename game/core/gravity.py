"""Gravity system - handles 4-directional gravity"""

from enum import Enum
from typing import Tuple


class GravityDirection(Enum):
    """4-directional gravity"""
    DOWN = (0, 1)      # Normal gravity
    UP = (0, -1)       # Ceiling
    LEFT = (-1, 0)     # Left wall
    RIGHT = (1, 0)     # Right wall
    
    def opposite(self):
        """Get opposite direction"""
        if self == GravityDirection.DOWN:
            return GravityDirection.UP
        elif self == GravityDirection.UP:
            return GravityDirection.DOWN
        elif self == GravityDirection.LEFT:
            return GravityDirection.RIGHT
        else:
            return GravityDirection.LEFT


class GravitySystem:
    """Manages gravity state and transitions"""
    
    def __init__(self):
        self.current_gravity = GravityDirection.DOWN
        self.last_gravity = GravityDirection.DOWN
        self.transition_time = 0
        self.transition_duration = 0.2  # seconds
        self.transition_effect_triggered = False
    
    def change_gravity(self, new_direction: GravityDirection):
        """Change gravity direction with transition"""
        if new_direction != self.current_gravity:
            self.last_gravity = self.current_gravity
            self.current_gravity = new_direction
            self.transition_time = 0
            self.transition_effect_triggered = False
    
    def update(self, dt):
        """Update gravity transitions"""
        if self.transition_time < self.transition_duration:
            self.transition_time += dt
    
    def get_gravity_vector(self) -> Tuple[float, float]:
        """Get current gravity direction as normalized vector"""
        return self.current_gravity.value
    
    def get_rotation_angle(self) -> float:
        """Get rotation angle for player based on gravity"""
        gravity_map = {
            GravityDirection.DOWN: 0,      # 0 degrees
            GravityDirection.RIGHT: 90,    # 90 degrees
            GravityDirection.UP: 180,      # 180 degrees
            GravityDirection.LEFT: 270,    # 270 degrees
        }
        return gravity_map[self.current_gravity]
    
    def next_gravity(self):
        """Cycle to next gravity direction (clockwise)"""
        cycle = [GravityDirection.DOWN, GravityDirection.RIGHT, 
                 GravityDirection.UP, GravityDirection.LEFT]
        current_idx = cycle.index(self.current_gravity)
        next_idx = (current_idx + 1) % len(cycle)
        self.change_gravity(cycle[next_idx])
    
    def prev_gravity(self):
        """Cycle to previous gravity direction (counter-clockwise)"""
        cycle = [GravityDirection.DOWN, GravityDirection.RIGHT, 
                 GravityDirection.UP, GravityDirection.LEFT]
        current_idx = cycle.index(self.current_gravity)
        prev_idx = (current_idx - 1) % len(cycle)
        self.change_gravity(cycle[prev_idx])


class DynamicLevel:
    """Level elements affected by gravity changes"""
    
    def __init__(self):
        self.moving_platforms = []  # Platforms that move with gravity
        self.doors = []             # Doors that open/close
        self.spikes = []            # Spikes that retract
    
    def on_gravity_change(self, old_gravity, new_gravity):
        """Called when gravity changes"""
        # TODO: Move platforms
        # TODO: Open/close doors
        # TODO: Retract/extend spikes
        pass
