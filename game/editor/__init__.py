"""Level editor - tool for creating custom levels"""

from dataclasses import dataclass
from typing import List, Dict
import json


@dataclass
class EditorElement:
    """Element in the level editor"""
    element_type: str  # 'platform', 'obstacle', 'checkpoint', etc.
    x: float
    y: float
    width: float = 50
    height: float = 50
    properties: Dict = None


class LevelEditor:
    """Simple level editor interface"""
    
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        self.elements: List[EditorElement] = []
        self.selected_element = None
        self.tool_mode = "select"  # select, draw_platform, draw_obstacle, etc.
    
    def add_element(self, element_type, x, y, width=50, height=50):
        """Add element to level"""
        element = EditorElement(
            element_type=element_type,
            x=x,
            y=y,
            width=width,
            height=height
        )
        self.elements.append(element)
        return element
    
    def remove_element(self, element):
        """Remove element from level"""
        if element in self.elements:
            self.elements.remove(element)
    
    def get_element_at(self, x, y):
        """Get element at position"""
        for element in reversed(self.elements):
            if (element.x <= x <= element.x + element.width and
                element.y <= y <= element.y + element.height):
                return element
        return None
    
    def set_start_position(self, x, y):
        """Set player start position"""
        # TODO: Store start position
        pass
    
    def set_end_position(self, x, y):
        """Set level end/goal position"""
        # TODO: Store end position
        pass
    
    def test_level(self):
        """Test the level in-game"""
        # TODO: Launch level with current elements
        pass
    
    def save_level(self, filename, with_seed=False):
        """Save level to file"""
        level_data = {
            'width': self.width,
            'height': self.height,
            'elements': [
                {
                    'type': e.element_type,
                    'x': e.x,
                    'y': e.y,
                    'width': e.width,
                    'height': e.height,
                    'properties': e.properties or {}
                }
                for e in self.elements
            ]
        }
        
        with open(filename, 'w') as f:
            json.dump(level_data, f, indent=2)
        
        print(f"✅ Level saved to {filename}")
    
    def load_level(self, filename):
        """Load level from file"""
        try:
            with open(filename, 'r') as f:
                level_data = json.load(f)
            
            self.width = level_data.get('width', 800)
            self.height = level_data.get('height', 600)
            self.elements.clear()
            
            for elem_data in level_data.get('elements', []):
                element = EditorElement(
                    element_type=elem_data['type'],
                    x=elem_data['x'],
                    y=elem_data['y'],
                    width=elem_data['width'],
                    height=elem_data['height'],
                    properties=elem_data.get('properties', {})
                )
                self.elements.append(element)
            
            print(f"✅ Level loaded from {filename}")
            return True
        except Exception as e:
            print(f"❌ Error loading level: {e}")
            return False
    
    def export_as_seed(self):
        """Export current level as seed"""
        # TODO: Generate seed file with level data
        pass
    
    def import_from_seed(self, seed_file):
        """Import level from seed file"""
        # TODO: Load level from seed
        pass


class EditorUI:
    """UI for the level editor"""
    
    def __init__(self, editor):
        self.editor = editor
        self.tools = [
            ('select', 'Select'),
            ('platform', 'Add Platform'),
            ('obstacle', 'Add Obstacle'),
            ('checkpoint', 'Add Checkpoint'),
            ('start', 'Set Start'),
            ('end', 'Set End'),
        ]
    
    def render_toolbar(self):
        """Render toolbar buttons"""
        # TODO: Draw UI elements
        pass
    
    def handle_click(self, x, y, button):
        """Handle mouse click"""
        if self.editor.tool_mode == 'select':
            self.editor.selected_element = self.editor.get_element_at(x, y)
        elif self.editor.tool_mode == 'platform':
            self.editor.add_element('platform', x, y)
        elif self.editor.tool_mode == 'obstacle':
            self.editor.add_element('obstacle', x, y)
        elif self.editor.tool_mode == 'checkpoint':
            self.editor.add_element('checkpoint', x, y, 30, 30)
