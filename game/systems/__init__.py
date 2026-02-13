"""Game systems - Replay, Checkpoints, Abilities, Scoring"""

from dataclasses import dataclass, field
from typing import List, Tuple
from collections import deque


@dataclass
class InputFrame:
    """Single frame of input"""
    frame_number: int
    move_left: bool = False
    move_right: bool = False
    jump: bool = False
    gravity_change: int = -1  # -1 = no change, 0-3 = direction


class ReplaySystem:
    """Records and replays player inputs"""
    
    def __init__(self, max_frames=6000):  # 100 seconds at 60 FPS
        self.frames: deque[InputFrame] = deque(maxlen=max_frames)
        self.recording = False
        self.playback = False
        self.playback_index = 0
    
    def record_frame(self, move_left, move_right, jump, gravity_change):
        """Record player input for current frame"""
        frame = InputFrame(
            frame_number=len(self.frames),
            move_left=move_left,
            move_right=move_right,
            jump=jump,
            gravity_change=gravity_change
        )
        self.frames.append(frame)
    
    def get_playback_input(self):
        """Get input for current playback frame"""
        if self.playback_index < len(self.frames):
            frame = self.frames[self.playback_index]
            self.playback_index += 1
            return frame
        return None
    
    def save_recording(self, filename):
        """Save recording to file"""
        # TODO: Serialize frames to JSON/binary
        pass
    
    def load_recording(self, filename):
        """Load recording from file"""
        # TODO: Deserialize frames from file
        pass
    
    def get_ghost_player_data(self):
        """Get all positions for ghost player visualization"""
        # TODO: Simulate playback and return positional data
        pass


class CheckpointSystem:
    """Manages checkpoints and respawning"""
    
    def __init__(self):
        self.checkpoints: List[dict] = []
        self.current_checkpoint = 0
        self.checkpoint_times: List[float] = []
    
    def add_checkpoint(self, checkpoint_id, x, y):
        """Add checkpoint to level"""
        self.checkpoints.append({
            'id': checkpoint_id,
            'x': x,
            'y': y
        })
    
    def reach_checkpoint(self, checkpoint_id, time_elapsed):
        """Player reached checkpoint"""
        if checkpoint_id < len(self.checkpoints):
            self.current_checkpoint = checkpoint_id
            self.checkpoint_times.append(time_elapsed)
    
    def respawn(self):
        """Respawn at current checkpoint"""
        if self.current_checkpoint < len(self.checkpoints):
            cp = self.checkpoints[self.current_checkpoint]
            return cp['x'], cp['y']
        return None
    
    def get_best_time_to_checkpoint(self, checkpoint_id):
        """Get best time to reach checkpoint"""
        if checkpoint_id < len(self.checkpoint_times):
            return self.checkpoint_times[checkpoint_id]
        return float('inf')


class AbilitySystem:
    """Manages unlockable abilities"""
    
    ABILITIES = {
        'dash': {'name': 'Dash', 'unlocks_at': 2},
        'double_jump': {'name': 'Double Jump', 'unlocks_at': 4},
        'slow_motion': {'name': 'Slow Motion', 'unlocks_at': 6},
        'teleport': {'name': 'Teleport', 'unlocks_at': 8},
    }
    
    def __init__(self):
        self.unlocked_abilities = set()
        self.current_difficulty = 1
    
    def update_difficulty(self, difficulty):
        """Check for new ability unlocks"""
        self.current_difficulty = difficulty
        
        for ability_id, ability_data in self.ABILITIES.items():
            if difficulty >= ability_data['unlocks_at']:
                self.unlocked_abilities.add(ability_id)
    
    def use_ability(self, ability_id):
        """Use an unlocked ability"""
        if ability_id in self.unlocked_abilities:
            # TODO: Trigger ability effect
            return True
        return False
    
    def get_available_abilities(self):
        """Get list of available abilities"""
        return list(self.unlocked_abilities)


class ScoringSystem:
    """Manages score and leaderboard"""
    
    def __init__(self):
        self.score = 0
        self.timer = 0.0
        self.level_scores = {}  # level_id -> score
        self.personal_bests = {}  # level_id -> time
    
    def add_score(self, points):
        """Add points to score"""
        self.score += points
    
    def set_level_time(self, level_id, time):
        """Record time for level"""
        if level_id not in self.personal_bests:
            self.personal_bests[level_id] = time
        else:
            self.personal_bests[level_id] = min(self.personal_bests[level_id], time)
    
    def get_level_pb(self, level_id):
        """Get personal best for level"""
        return self.personal_bests.get(level_id, None)
    
    def save_scores(self, filename):
        """Save scores to file"""
        # TODO: Serialize to JSON
        pass
    
    def load_scores(self, filename):
        """Load scores from file"""
        # TODO: Deserialize from JSON
        pass
