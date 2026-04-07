import json
import os

class SaveManager:
    def __init__(self, filename="save_data.json"):
        self.filename = filename
        
    def save(self, data):
        try:
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False
            
    def load(self):
        if not os.path.exists(self.filename):
            return None
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading data: {e}")
            return None
