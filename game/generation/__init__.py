"""Procedural level generation - generates levels with guaranteed playability"""

import random
from typing import List, Tuple
from dataclasses import dataclass


@dataclass
class PathNode:
    """Node in the guaranteed path"""
    x: float
    y: float
    radius: float = 30  # Safe area around node


class LevelGenerator:
    """Main level generation orchestrator"""
    
    def __init__(self, width=800, height=600, seed=None):
        self.width = width
        self.height = height
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)
        
        self.difficulty = 1
        self.biome_type = "normal"
    
    def generate_level(self, difficulty=1):
        """Generate a complete level"""
        self.difficulty = difficulty
        
        # Step 1: Generate guaranteed path
        path = self.generate_guaranteed_path()
        
        # Step 2: Add obstacles around path
        obstacles = self.add_obstacles_around_path(path)
        
        # Step 3: Add decorative elements and checkpoints
        checkpoints = self.add_checkpoints(path)
        
        # Step 4: Validate level is still playable
        if not self.validate_level_playability(path, obstacles):
            return self.generate_level(difficulty)  # Retry
        
        return {
            'path': path,
            'obstacles': obstacles,
            'checkpoints': checkpoints,
            'seed': self.seed,
            'difficulty': difficulty,
            'biome': self.biome_type
        }
    
    def generate_guaranteed_path(self) -> List[PathNode]:
        """
        Step 1: Generate a safe path from start to finish
        
        Algorithm:
        - Start at bottom-left
        - Generate waypoints to top-right
        - Ensure each segment is navigable (platforms/walls)
        """
        path = []
        
        # TODO: Implement path generation
        # - Use Perlin noise or similar for natural path
        # - Ensure gaps between nodes are jumpable
        # - Place platforms/walls along path
        
        return path
    
    def add_obstacles_around_path(self, path: List[PathNode]) -> List[dict]:
        """
        Step 2: Add obstacles and hazards around the path
        
        - Don't block the guaranteed path
        - Increase with difficulty
        """
        obstacles = []
        
        # TODO: Place obstacles
        # - Keep safe radius around path
        # - Vary obstacle types based on biome
        # - More obstacles at higher difficulty
        
        return obstacles
    
    def add_checkpoints(self, path: List[PathNode]) -> List[dict]:
        """Add checkpoints along the path"""
        checkpoints = []
        
        # TODO: Place checkpoints
        # - Every N nodes
        # - At difficult sections
        # - At biome transitions
        
        return checkpoints
    
    def validate_level_playability(self, path, obstacles):
        """
        Verify the level is actually playable
        
        - No impossible jumps
        - Start and end are reachable
        - Path doesn't overlap obstacles
        """
        # TODO: Implement validation
        return True
    
    def set_biome(self, biome_type):
        """Set biome for next generation"""
        valid_biomes = ['normal', 'low_gravity', 'high_speed', 'reverse_controls', 'zero_friction']
        if biome_type in valid_biomes:
            self.biome_type = biome_type


class BiomeGenerator:
    """Generates biome-specific level variations"""
    
    @staticmethod
    def generate_low_gravity(base_level):
        """Low Gravity Zone - higher jumps, stronger gravity"""
        # TODO: Modify gravity physics
        # TODO: Adjust platform spacing
        return base_level
    
    @staticmethod
    def generate_high_speed(base_level):
        """High Speed Zone - fast-moving platforms"""
        # TODO: Add moving platforms
        # TODO: Reduce platform sizes
        return base_level
    
    @staticmethod
    def generate_reverse_controls(base_level):
        """Reverse Controls Zone - inverted input"""
        # TODO: Mark level as reverse controls
        return base_level
    
    @staticmethod
    def generate_zero_friction(base_level):
        """Zero Friction Zone - slippery surfaces"""
        # TODO: Set friction to 0
        # TODO: Widen platforms
        return base_level


class DifficultyProgression:
    """Manages difficulty scaling"""
    
    @staticmethod
    def get_level_difficulty(level_number):
        """Calculate difficulty for level N"""
        # Scale: 1-3 easy, 4-6 medium, 7+ hard
        if level_number <= 3:
            return max(1, level_number)
        elif level_number <= 6:
            return 2 + (level_number - 3) * 0.5
        else:
            return 4 + (level_number - 6) * 0.3
    
    @staticmethod
    def get_obstacle_count(difficulty):
        """Number of obstacles based on difficulty"""
        return int(5 * difficulty)
    
    @staticmethod
    def get_platform_count(difficulty):
        """Number of platforms based on difficulty"""
        return int(8 + 4 * difficulty)
