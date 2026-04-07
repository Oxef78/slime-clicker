import re

def refactor_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    if "ui.py" in file_path:
        # Fonts
        content = re.sub(r"SysFont\('Segoe UI', 48", "SysFont('Segoe UI', 90", content)
        content = re.sub(r"SysFont\('Segoe UI', 24", "SysFont('Segoe UI', 45", content)
        content = re.sub(r"SysFont\('Segoe UI', 16", "SysFont('Segoe UI', 30", content)
        content = re.sub(r"SysFont\('Segoe UI', 12", "SysFont('Segoe UI', 24", content)
        content = re.sub(r"SysFont\('Segoe UI', 11", "SysFont('Segoe UI', 20", content)
        content = re.sub(r"SysFont\('Segoe UI', 10", "SysFont('Segoe UI', 20", content)
        
        content = re.sub(r"SysFont\('Arial', 48", "SysFont('Arial', 90", content)
        content = re.sub(r"SysFont\('Arial', 24", "SysFont('Arial', 45", content)
        content = re.sub(r"SysFont\('Arial', 16", "SysFont('Arial', 30", content)
        content = re.sub(r"SysFont\('Arial', 12", "SysFont('Arial', 24", content)
        content = re.sub(r"SysFont\('Arial', 11", "SysFont('Arial', 20", content)
        content = re.sub(r"SysFont\('Arial', 10", "SysFont('Arial', 20", content)

        # Tab heights
        content = re.sub(r"self.height - 50", "self.height - 100", content)
        content = re.sub(r", 50\)", ", 100)", content) # Tab rect height

        # Shop rect
        content = re.sub(r"self.shop_rect = pygame.Rect\(560, 0, 240, screen_height\)", "self.shop_rect = pygame.Rect(self.width - 450, 0, 450, screen_height)", content)
        
        # Stats rect
        content = re.sub(r"rect = pygame.Rect\(10, 10, 220, 120\)", "rect = pygame.Rect(20, 20, 400, 220)", content)
        
        # Toggles
        content = re.sub(r"self.shake_toggle_rect = pygame.Rect\(10, 140, 100, 20\)", "self.shake_toggle_rect = pygame.Rect(20, 260, 180, 40)", content)
        content = re.sub(r"self.ach_toggle_rect = pygame.Rect\(120, 140, 100, 20\)", "self.ach_toggle_rect = pygame.Rect(220, 260, 180, 40)", content)

        # Shop drawing variables
        content = re.sub(r"y_offset = 60", "y_offset = 120", content)
        content = re.sub(r"btn_w, btn_h = 220, 60", "btn_w, btn_h = 410, 100", content)
        content = re.sub(r"rect.center = \(560 \+ 120, y_offset \+ btn_h // 2\)", "rect.center = (self.width - 225, y_offset + btn_h // 2)", content)
        content = re.sub(r"pygame.Rect\(570, y_offset, btn_w \* item.scale, btn_h \* item.scale\)", "pygame.Rect(self.width - 430, y_offset, btn_w * item.scale, btn_h * item.scale)", content)
        content = re.sub(r"pygame.Rect\(570, y_offset, btn_w, btn_h\)", "pygame.Rect(self.width - 430, y_offset, btn_w, btn_h)", content)

        # Center replacements
        content = re.sub(r"275", "(self.width // 2 - 200)", content)

    if "main.py" in file_path:
        content = re.sub(r"self.WIDTH, self.HEIGHT = 800, 600", "self.WIDTH, self.HEIGHT = 1920, 1080", content)
        content = re.sub(r"Slime\(275, self.HEIGHT // 2, 110\)", "Slime((self.WIDTH // 2 - 200), self.HEIGHT // 2, 220)", content)
        content = re.sub(r"pygame.FULLSCREEN \| pygame.SCALED", "pygame.FULLSCREEN", content)
        content = re.sub(r"275", "(self.WIDTH // 2 - 200)", content)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

refactor_file("c:/Users/dell/.gemini/antigravity/scratch/slime-clicker/ui.py")
refactor_file("c:/Users/dell/.gemini/antigravity/scratch/slime-clicker/main.py")
print("Refactored scaling for 1080p!")
