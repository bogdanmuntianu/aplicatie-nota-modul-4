"""Core game systems - Physics, Entities, Game State"""

from enum import Enum


class GravityDirection(Enum):
    """4-directional gravity"""
    DOWN = (0, 1)      # Normal gravity
    UP = (0, -1)       # Ceiling
    LEFT = (-1, 0)     # Left wall
    RIGHT = (1, 0)     # Right wall


class GameState(Enum):
    """Game state machine"""
    MENU = "menu"
    LOADING = "loading"
    PLAYING = "playing"
    PAUSED = "paused"
    LEVEL_COMPLETE = "level_complete"
    GAME_OVER = "game_over"
    EDITOR = "editor"


class Game:
    """Main game orchestrator"""
    
    def __init__(self, config):
        self.config = config
        self.state = GameState.PLAYING
        self.current_level = 0
        self.player = None
        self.platforms = []
        self.checkpoints = []
        self.obstacles = []
        self.goal = None
        
    def update(self, dt):
        """Update game state"""
        if self.player:
            self.player.update(dt)
    
    def change_gravity(self, direction):
        """Change gravity direction"""
        pass


class Entity:
    """Base class for all game entities"""
    
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.velocity_x = 0
        self.velocity_y = 0
    
    def update(self, dt):
        """Update entity"""
        pass
    
    def check_collision(self, other):
        """Check AABB collision"""
        return (self.x < other.x + other.width and
                self.x + self.width > other.x and
                self.y < other.y + other.height and
                self.y + self.height > other.y)


class Player(Entity):
    """Player character"""
    
    def __init__(self, x, y):
        super().__init__(x, y, 20, 30)
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False
        self.rotation = 0
        self.abilities = []
        self.hit_obstacle = False
        self.move_input = 0  # -1, 0, or 1
    
    def jump(self, jump_strength=-12):
        """Jump"""
        if self.on_ground:
            self.velocity_y = jump_strength
            self.on_ground = False
            return True
        return False
    
    def move(self, direction):
        """Move left (-1) or right (1)"""
        self.move_input = direction
        speed = 5
        self.velocity_x = direction * speed
    
    def stop_move(self):
        """Stop moving"""
        self.move_input = 0
        self.velocity_x = 0
    
    def update(self, dt):
        """Update player"""
        pass


class Platform(Entity):
    """Static or moving platform"""
    
    def __init__(self, x, y, width, height, moving=False):
        super().__init__(x, y, width, height)
        self.moving = moving
        self.move_path = []
        self.affected_by_gravity = False
    
    def update(self, dt):
        """Update platform position if moving"""
        if self.moving:
            pass


class Obstacle(Entity):
    """Obstacle - resets player to spawn"""
    
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self.hazard = True


class Checkpoint(Entity):
    """Checkpoint for respawning"""
    
    def __init__(self, x, y):
        super().__init__(x, y, 30, 30)
        self.id = None
    
    @property
    def center(self):
        """Get center position"""
        return (self.x + self.width // 2, self.y + self.height // 2)
