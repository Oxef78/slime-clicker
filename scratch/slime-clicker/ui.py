import pygame
import math
import time

class ShopItem:
    def __init__(self, name, description, base_cost, cost_mult, type, value, color):
        self.name = name
        self.description = description
        self.base_cost = base_cost
        self.cost = base_cost
        self.cost_mult = cost_mult
        self.type = type 
        self.value = value
        self.color = color
        self.owned = 0
        self.scale = 1.0
        
    def buy(self):
        self.owned += 1
        self.cost = int(self.cost * self.cost_mult)
        self.scale = 0.95

class Skill:
    def __init__(self, name, description, duration, cooldown, color, key_hint, base_power):
        self.name = name
        self.description = description
        self.duration = duration
        self.base_cooldown = cooldown
        self.cooldown = cooldown
        self.timer = 0.0 
        self.state = 'ready' 
        self.color = color
        self.key_hint = key_hint
        self.level = 1
        self.base_upgrade_cost = 500
        self.upgrade_cost = 500
        self.base_power = base_power
        self.power = base_power

class Achievement:
    def __init__(self, name, description, icon_char):
        self.name = name
        self.description = description
        self.icon_char = icon_char
        self.earned = False
        self.popup_time = 0.0 # Using float for consistency

class Mutation:
    def __init__(self, name, description, cost, type, value, color):
        self.name = name
        self.description = description
        self.cost = cost
        self.type = type
        self.value = value
        self.color = color
        self.owned = False
        self.active = False

        self.active = False

class TreeNode:
    def __init__(self, id, name, description, cost, effect_type, value, pos, reqs=None):
        self.id = id
        self.name = name
        self.description = description
        self.cost = cost
        self.effect_type = effect_type
        self.value = value
        self.pos = pos
        self.reqs = reqs if reqs else []
        self.unlocked = False
        self.bought = False
        self.rect = pygame.Rect(0, 0, 0, 0)

class PremiumItem:
    def __init__(self, id, name, description, cost_real, cost_aether, item_type, value, color, icon_text):
        self.id = id
        self.name = name
        self.description = description
        self.cost_real = cost_real
        self.cost_aether = cost_aether
        self.type = item_type
        self.value = value
        self.color = color
        self.icon_text = icon_text
        self.purchased = False
        self.rect = pygame.Rect(0, 0, 0, 0)

class Building:
    def __init__(self, id, name, description, base_cost, crystal_cost, effect_type, value_per_level, color):
        self.id = id
        self.name = name
        self.description = description
        self.level = 0
        self.base_cost = base_cost
        self.crystal_cost = crystal_cost
        self.effect_type = effect_type
        self.value_per_level = value_per_level
        self.color = color
        self.rect = pygame.Rect(0, 0, 0, 0) # For sidebar card
        self.isometric_pos = (0, 0) # For world view
        
    def get_cost(self):
        return int(self.base_cost * (2.5 ** self.level))
    
    def get_crystal_cost(self):
        return int(self.crystal_cost * (1.5 ** self.level))

    def get_total_bonus(self):
        return self.level * self.value_per_level

class EnemySlime:
    def __init__(self, color=(150, 0, 0)):
        self.color = color
        self.shake = 0.0
        self.hit_flash = 0.0
        
    def draw(self, screen, rect):
        # Larger, more menacing slime drawing
        glow_col = (max(0, self.color[0]-50), max(0, self.color[1]-50), max(0, self.color[2]-50))
        # Wobble effect
        wobble = math.sin(time.time() * 4) * 5
        s_rect = rect.inflate(wobble, -wobble)
        
        # Glow
        pygame.draw.ellipse(screen, (*glow_col, 100), s_rect.inflate(40, 40))
        # Body
        body_color = self.color
        if self.hit_flash > 0:
            # Flash white
            body_color = (min(255, self.color[0] + 100), min(255, self.color[1] + 100), min(255, self.color[2] + 100))
            
        pygame.draw.ellipse(screen, body_color, s_rect)
        # Eyes
        eye_color = (255, 255, 255) if self.hit_flash <= 0 else (255, 0, 0)
        pygame.draw.circle(screen, eye_color, (s_rect.centerx - 40, s_rect.centery - 20), 15)
        pygame.draw.circle(screen, eye_color, (s_rect.centerx + 40, s_rect.centery - 20), 15)
        # Angry pupils
        pygame.draw.circle(screen, (0, 0, 0), (s_rect.centerx - 40, s_rect.centery - 15), 5)
        pygame.draw.circle(screen, (0, 0, 0), (s_rect.centerx + 40, s_rect.centery - 15), 5)

class ThemeData:
    def __init__(self):
        self.main_col: tuple[int, int, int] = (100, 150, 255)
        self.accent_col: tuple[int, int, int] = (150, 200, 255)
        self.bg_col: tuple[int, int, int] = (5, 5, 15)
        self.glass_alpha: int = 150
        self.glow_pow: float = 1.0
        self.border_w: int = 2
        self.style: str = "liquid"
        self.glint: bool = False

class UI:
    def __init__(self, screen_width, screen_height):
        pygame.font.init()
        self.width = screen_width
        self.height = screen_height
        
        try:
            self.title_font = pygame.font.SysFont('Segoe UI', 90, bold=True)
            self.sub_font = pygame.font.SysFont('Segoe UI', 45)
            self.item_font = pygame.font.SysFont('Segoe UI', 30, bold=True)
            self.desc_font = pygame.font.SysFont('Segoe UI', 24)
            self.small_font = pygame.font.SysFont('Segoe UI', 20)
            self.hint_font = pygame.font.SysFont('Segoe UI', 20, bold=True)
        except:
            self.title_font = pygame.font.SysFont('Arial', 90, bold=True)
            self.sub_font = pygame.font.SysFont('Arial', 45)
            self.item_font = pygame.font.SysFont('Arial', 30, bold=True)
            self.desc_font = pygame.font.SysFont('Arial', 24)
            self.small_font = pygame.font.SysFont('Arial', 20)
            self.hint_font = pygame.font.SysFont('Arial', 20, bold=True)
            
        self.shop_rect = pygame.Rect(self.width - 450, 0, 450, screen_height)
        self.ascend_rect = pygame.Rect(self.width // 2 - 60, 440, 120, 40)

        self.shake_toggle_rect = pygame.Rect(20, 260, 180, 40)  # kept for legacy click logic
        self.ach_toggle_rect = pygame.Rect(220, 260, 180, 40)
        self.full_toggle_rect = pygame.Rect(420, 260, 220, 40)

        # ── Options Menu ──
        self.options_open = False
        btn_sz = 60
        self.gear_btn_rect = pygame.Rect(self.width - 450 - btn_sz - 16, 16, btn_sz, btn_sz)
        # options panel (centered)
        pan_w, pan_h = 700, 680
        self.opt_panel_rect = pygame.Rect((screen_width - pan_w) // 2, (screen_height - pan_h) // 2, pan_w, pan_h)
        # sliders (drawn relative to panel)
        self.music_vol = 0.6   # 0.0 – 1.0
        self.sfx_vol   = 0.8
        self.music_slider_rect = pygame.Rect(0, 0, 1, 1)  # updated at draw-time
        self.sfx_slider_rect   = pygame.Rect(0, 0, 1, 1)
        self.dragging_slider = None   # 'music' | 'sfx' | None
        # close button
        self.opt_close_rect = pygame.Rect(0, 0, 1, 1)
        # fullscreen + shake inside options
        self.opt_fs_btn_rect   = pygame.Rect(0, 0, 1, 1)
        self.opt_shake_btn_rect = pygame.Rect(0, 0, 1, 1)
        self.opt_ach_btn_rect  = pygame.Rect(0, 0, 1, 1)
        self.opt_quit_btn_rect = pygame.Rect(0, 0, 1, 1)
        self.opt_res_rects = []  # list of (rect, (w,h)) for resolution buttons

        self.show_achievements = False
        self.current_tab = "game"
        self.target_tab = "game"
        self.prev_tab = "game"
        self.tab_alpha = 255
        self.tab_rects = {}
        self.theme = ThemeData()
        from typing import Optional
        self.current_popup: Optional[Achievement] = None
        
        self.items = [
            ShopItem("Spore Infusion", "Boosts base click.", 15, 1.15, 'click', 1, (140, 220, 255)),
            ShopItem("Liquid Core", "Stronger synthesis.", 150, 1.18, 'click', 8, (100, 255, 200)),
            ShopItem("Auto-Catalyst", "Passive synthesis.", 800, 1.2, 'auto', 5, (150, 255, 150)),
            ShopItem("Prime Mover", "Heavy production.", 5000, 1.25, 'auto', 25, (255, 150, 100)),
            ShopItem("Ancient Amber", "Pure Multiplier.", 25000, 3.0, 'click_mult', 2, (255, 215, 100)),
            ShopItem("Crystalline Focus", "+2% Crit Chance", 1000, 2.5, 'crit_chance', 0.02, (200, 100, 255)),
            ShopItem("Vicious Edge", "+1x Crit Mult", 2500, 2.2, 'crit_mult', 1.0, (255, 50, 100))
        ]

        self.skills = [
            Skill("Overdrive", "2x Click Power", 10, 45, (255, 100, 100), "1", 2.0),
            Skill("Pulse", "+50% CPS", 15, 60, (100, 150, 255), "2", 1.5),
            Skill("Midas", "5x Click Gold", 5, 120, (255, 215, 0), "3", 5.0)
        ]

        self.mutations = [
            Mutation("Explosive Clicks", "Clicks trigger small area bursts.", 50, "explosive", 1.0, (255, 100, 100)),
            Mutation("Golden Slime", "0.5% chance for 10x gold click.", 100, "golden_chance", 0.005, (255, 215, 0)),
            Mutation("Elastic Body", "Combo meter decays 30% slower.", 75, "combo_decay", 0.7, (100, 255, 100)),
            Mutation("Void Core", "+50% DMG to Void Stages.", 200, "stage_dmg", 1.5, (150, 50, 255)),
            Mutation("Crystalline Skin", "+10% Critical Multiplier.", 150, "crit_mult", 0.1, (0, 255, 255))
        ]
        self.active_mutations = []

        self.achievements = {
            "first_clicks": Achievement("First Steps", "Get 100 total clicks", "🖱️"),
            "master_slime": Achievement("Slime Master", "Reach Stage 3", "🧪"),
            "wealthy": Achievement("Wealthy", "Reach 10,000 score", "💰"),
            "ascended": Achievement("The Chosen One", "Ascend for the first time", "✨"),
            "combo_king": Achievement("Combo King", "Reach a 50x combo", "🔥"),
            "gladiator": Achievement("Gladiator", "Defeat 5 Bosses", "⚔️")
        }
        self.current_popup = None # type: Achievement | None
        self.mining_rock_rect = pygame.Rect(0, 0, 0, 0)
        self.arena_boss_rect = pygame.Rect(0, 0, 0, 0)
        self.enemy_visual = EnemySlime()
        
        # Slime Sanctuary Buildings (ID, Name, Desc, Gold, Crystal, Effect, Val, Color)
        self.buildings = [
            Building("hut", "Slime Hut", "Housing for more workers. +10 Base CPS.", 10000, 50, "cps_base", 10, (150, 255, 150)),
            Building("altar", "Alchemy Altar", "Catalyzes luck. +1% Crit Chance.", 50000, 200, "crit_c", 0.01, (200, 100, 255)),
            Building("academy", "Academy", "Knowledge is power. +5% XP Gain.", 100000, 500, "xp_gain", 0.05, (100, 200, 255)),
            Building("mint", "Gold Mint", "Pure profit. +10% Gold Multiplier.", 250000, 1000, "gold_m", 0.1, (255, 215, 0))
        ]
        
        # Ascension Tree (ID, Name, Desc, Cost, Effect, Value, Pos, Reqs)
        self.tree_nodes = [
            # Branch 1: Physical (Clicks) - Left
            TreeNode("phys_1", "Hardened Skin", "+20% Click Power", 1, "click_p", 0.2, (150, 450)),
            TreeNode("phys_2", "Shattered Blows", "+5% Crit Chance", 3, "crit_c", 0.05, (100, 350), ["phys_1"]),
            TreeNode("phys_3", "Titan's Grip", "+50% Click Power", 8, "click_p", 0.5, (100, 250), ["phys_2"]),
            
            # Branch 2: Liquid (CPS/Skills) - Middle-Left
            TreeNode("liq_1", "Swift Flow", "-10% Cooldowns", 1, "cd_red", 0.1, (250, 450)),
            TreeNode("liq_2", "Overflow", "+20% Skill Duration", 3, "skill_dur", 0.2, (250, 350), ["liq_1"]),
            TreeNode("liq_3", "Living Water", "+25% CPS", 8, "cps_p", 0.25, (250, 250), ["liq_2"]),
            
            # Branch 3: Crystal (Grotto/Economy) - Middle-Right
            TreeNode("crys_1", "Deep Sight", "+5% Grotto Chance", 1, "grotto_chance", 0.05, (350, 450)),
            TreeNode("crys_2", "Crystal Echo", "2x Grotto Gold", 4, "grotto_gold", 1.0, (400, 350), ["crys_1"]),
            TreeNode("crys_3", "Prismatic Heart", "-20% Lab Cost", 10, "lab_cost_red", 0.2, (400, 250), ["crys_2"]),
            
            # Branch 4: Arena            # Arena
            TreeNode("aren_1", "Fighter Spirit", "1.2x Arena Damage", 6, "arena_dmg", 0.2, (450, 150)),
            TreeNode("aren_2", "Tactician", "Arena Timer +5s", 8, "arena_timer", 5, (500, 200), ["aren_1"]),
            TreeNode("aren_3", "Boss Slayer", "1.5x Arena Rewards", 12, "arena_rew", 0.5, (550, 250), ["aren_2"])
        ]
        
        self.premium_items = [
            PremiumItem("aether_small", "Handful of Aether", "Get 150 Aether for the shop.", "$1.99", -1, "aether", 150, (255, 100, 255), "💠+"),
            PremiumItem("aether_large", "Aether Cache", "Get 600 Aether for the shop.", "$5.99", -1, "aether", 600, (255, 150, 255), "💠++"),
            PremiumItem("time_warp", "24H Time Warp", "Instantly gain 24 hours of current CPS.", "N/A", 100, "time_warp", 24, (100, 255, 255), "⏳"),
            PremiumItem("auto_miner", "Off-line Auto Miner", "Grotto mines crystals while game is closed.", "N/A", 400, "auto_miner", 1, (255, 200, 100), "⛏️"),
            PremiumItem("skin_cosmic", "Cosmic Slime Skin", "A premium visual overhaul.", "N/A", 300, "skin", "cosmic", (150, 50, 255), "✨")
        ]
        
        # UI Polish
        self.scanline_surf = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        for y in range(0, screen_height, 3):
            pygame.draw.line(self.scanline_surf, (0, 0, 0, 15), (0, y), (screen_width, y))


    def update_theme(self, game):
        # Adapt UI to all 7 slime stages
        stage = game.slime.stage
        if stage == 0: # Pure
            self.theme.main_col, self.theme.accent_col = (100, 150, 255), (150, 200, 255)
            self.theme.style, self.theme.bg_col, self.theme.glint = "liquid", (5, 5, 15), False
        elif stage == 1: # Radiant
            self.theme.main_col, self.theme.accent_col = (100, 255, 200), (150, 255, 230)
            self.theme.style, self.theme.bg_col, self.theme.glint = "liquid", (5, 15, 12), False
        elif stage == 2: # Sage
            self.theme.main_col, self.theme.accent_col = (150, 255, 100), (230, 255, 150)
            self.theme.style, self.theme.bg_col, self.theme.glint = "crystal", (10, 18, 5), True
        elif stage == 3: # Astral
            self.theme.main_col, self.theme.accent_col = (180, 130, 255), (220, 200, 255)
            self.theme.style, self.theme.bg_col, self.theme.glint = "cosmic", (15, 10, 25), True
        elif stage == 4: # Inferno
            self.theme.main_col, self.theme.accent_col = (255, 80, 20), (255, 200, 100)
            self.theme.style, self.theme.bg_col, self.theme.glint = "sharp", (20, 5, 5), False
        elif stage == 5: # Void
            self.theme.main_col, self.theme.accent_col = (100, 0, 255), (150, 50, 255)
            self.theme.style, self.theme.bg_col, self.theme.glint = "cosmic", (5, 0, 15), True
        elif stage >= 6: # Divine
            self.theme.main_col, self.theme.accent_col = (255, 215, 0), (255, 255, 255)
            self.theme.style, self.theme.bg_col, self.theme.glint = "crystal", (25, 22, 10), True
            
        # Pulse FX
        pulse = (math.sin(time.time() * 3) + 1) * 0.15
        self.theme.glow_pow = 1.0 + pulse
        
        # Tab Transition Logic
        if self.target_tab != self.current_tab:
            self.tab_alpha -= 15
            if self.tab_alpha <= 0:
                self.current_tab = self.target_tab
                self.tab_alpha = 0
        elif self.tab_alpha < 255:
            self.tab_alpha += 15
            if self.tab_alpha > 255: self.tab_alpha = 255
        
    def draw_glass(self, screen, rect, color=None, alpha=None, border_radius=15, glow=False):
        main_c = color if isinstance(color, tuple) else self.theme.main_col
        main_a = int(alpha) if alpha is not None else self.theme.glass_alpha
        accent_c = self.theme.accent_col
        
        # Apply style modifiers
        final_radius = border_radius
        if self.theme.style == "sharp": final_radius = 4
        elif self.theme.style == "crystal": glow = True
        
        s = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        pygame.draw.rect(s, (*main_c, main_a), (0, 0, rect.width, rect.height), border_radius=final_radius)
        
        # Shiny border
        pygame.draw.rect(s, (*accent_c, 40), (0, 0, rect.width, rect.height), width=self.theme.border_w, border_radius=final_radius)
        
        if glow:
            for i in range(1, 4):
                pygame.draw.rect(s, (*main_c, int(20 * self.theme.glow_pow // i)), (0, 0, rect.width, rect.height), width=i*2, border_radius=final_radius)
        
        # Glint Effect
        if self.theme.glint and rect.width > 0:
            glint_pos = (time.time() * 200) % (rect.width * 2) - rect.width
            pygame.draw.line(s, (255, 255, 255, 30), (glint_pos, 0), (glint_pos + 40, rect.height), 12)

        # Tab Alpha Application
        if self.tab_alpha < 255:
            s.set_alpha(self.tab_alpha)
            
        screen.blit(s, rect.topleft)

    def draw_xp_bar(self, screen, current_xp, max_xp):
        accent_color = self.theme.accent_col
        bar_w, bar_h = 400, 12
        x, y = (self.width // 2 - 200) - bar_w // 2, 210
        bg_rect = pygame.Rect(x, y, bar_w, bar_h)
        self.draw_glass(screen, bg_rect, (20, 20, 25), 200, 6)
        progress = min(1.0, current_xp / max_xp)
        if progress > 0:
            fill_w = int((bar_w - 4) * progress)
            fill_rect = pygame.Rect(x + 2, y + 2, fill_w, bar_h - 4)
            pygame.draw.rect(screen, accent_color, fill_rect, border_radius=4)
            pygame.draw.rect(screen, (255, 255, 255, 80), (x+2, y+2, fill_w, (bar_h-4)//2), border_radius=4)

    def draw_skills(self, screen, dt, current_score):
        x, y = 20, 330
        size = 90
        for skill in self.skills:
            rect = pygame.Rect(x, y, size, size)
            if skill.state == 'active':
                skill.timer -= dt
                if skill.timer <= 0:
                    skill.state = 'cooling'
                    skill.timer = skill.cooldown
            elif skill.state == 'cooling':
                skill.timer -= dt
                if skill.timer <= 0:
                    skill.state = 'ready'
            
            # Glow for active state
            if skill.state == 'active':
                glow_size = int(size + 6 + math.sin(time.time() * 10) * 4)
                glow_rect = pygame.Rect(0, 0, glow_size, glow_size)
                glow_rect.center = rect.center
                self.draw_glass(screen, glow_rect, skill.color, 100, 15, glow=True)

            bg_col = skill.color if skill.state == 'ready' else (40, 40, 45)
            self.draw_glass(screen, rect, bg_col, 180 if skill.state == 'ready' else 100, 12)
            
            # Skill Icon/Letter
            letter = self.item_font.render(skill.name[0], True, (255, 255, 255))
            screen.blit(letter, (rect.centerx - letter.get_width()//2, rect.centery - letter.get_height()//2 - 8))
            
            # Level Text
            lvl_text = self.hint_font.render(f"Lv.{skill.level}", True, (200, 200, 200))
            screen.blit(lvl_text, (rect.centerx - lvl_text.get_width()//2, rect.centery + 8))

            if skill.state == 'cooling':
                cd_h = int(size * (skill.timer / skill.cooldown))
                cd_surf = pygame.Surface((size, size), pygame.SRCALPHA)
                pygame.draw.rect(cd_surf, (0, 0, 0, 180), (0, size - cd_h, size, cd_h), border_radius=12)
                screen.blit(cd_surf, rect.topleft)
                
                # Cooldown timer text
                cd_text = self.hint_font.render(f"{int(skill.timer)}s", True, (255, 255, 255))
                screen.blit(cd_text, (rect.centerx - cd_text.get_width()//2, rect.centery - cd_text.get_height()//2))

            # Hover interaction
            if rect.collidepoint(pygame.mouse.get_pos()):
                # Highlight
                pygame.draw.rect(screen, (255, 255, 255, 100), rect, width=2, border_radius=12)
                
                can_afford = current_score >= skill.upgrade_cost
                cost_color = (255, 255, 100) if can_afford else (255, 100, 100)
                cost_text = self.hint_font.render(f"Upgrade: {skill.upgrade_cost}", True, cost_color)
                screen.blit(cost_text, (rect.centerx - cost_text.get_width()//2, rect.bottom + 4))
                
                # Tooltip with Level Stats
                power_desc = f"Power: {skill.power:.1f}x"
                next_power = skill.power + (skill.base_power * 0.2)
                tooltip = f"{skill.description} | {power_desc} -> {next_power:.1f}x"
                self.draw_tooltip(screen, pygame.mouse.get_pos(), tooltip)

            hint = self.hint_font.render(skill.key_hint, True, (255, 255, 255))
            hint_bg = pygame.Rect(rect.right - 24, rect.bottom - 24, 28, 28)
            pygame.draw.rect(screen, (30, 30, 30), hint_bg, border_radius=6)
            screen.blit(hint, (hint_bg.centerx - hint.get_width()//2, hint_bg.centery - hint.get_height()//2))
            
            y += size + 35

    def draw_score(self, screen, score, cps, color, combo, combo_timer, prestige_mult, score_pulse=0.0):
        # Pulsing score
        scale = 1.0 + score_pulse * 0.15
        score_text = self.title_font.render(f"{int(score)}", True, (255, 255, 255))
        orig_w, orig_h = score_text.get_size()
        
        if scale != 1.0:
            new_w, new_h = int(orig_w * scale), int(orig_h * scale)
            score_text = pygame.transform.smoothscale(score_text, (new_w, new_h))
        
        cps_text = self.sub_font.render(f"{cps:.1f} / s", True, color)
        # Use fixed Y or offset? Let's use 70 as base for score
        screen.blit(score_text, ((self.width // 2 - 200) - score_text.get_width()//2, 70 - (score_text.get_height() - orig_h)//2))
        screen.blit(cps_text, ((self.width // 2 - 200) - cps_text.get_width()//2, 130))
        
        if prestige_mult > 1.0:
            prest_text = self.desc_font.render(f"Prestige Power: x{prestige_mult:.1f}", True, (200, 200, 200))
            screen.blit(prest_text, ((self.width // 2 - 200) - prest_text.get_width()//2, 40))
        
        if combo > 0 and combo_timer > 0:
            combo_text = self.sub_font.render(f"{combo} COMBO!", True, (255, 255, 255))
            screen.blit(combo_text, ((self.width // 2 - 200) - combo_text.get_width()//2, 170))
            # Combo mini-bar
            bar_w = 60
            pygame.draw.rect(screen, (200, 200, 200, 100), ((self.width // 2 - 200) - bar_w//2, 200, bar_w, 3))
            pygame.draw.rect(screen, (255, 255, 255), ((self.width // 2 - 200) - bar_w//2, 200, int(bar_w * (combo_timer/1.5)), 3))

    def draw_shop(self, screen, current_score, dt, accent_color, slime_stage):
        panel_color = (15, 18, 22)
        self.draw_glass(screen, self.shop_rect, panel_color, 220, 0)
        y_offset = 120
        btn_w, btn_h = 410, 100
        for item in self.items:
            item.scale += (1.0 - item.scale) * 12 * dt
            rect = pygame.Rect(self.width - 430, y_offset, btn_w * item.scale, btn_h * item.scale)
            rect.center = (self.width - 225, y_offset + btn_h // 2)
            can_afford = current_score >= item.cost
            bg_color = (45, 50, 65) if can_afford else (30, 30, 35)
            if rect.collidepoint(pygame.mouse.get_pos()) and can_afford:
                bg_color = (60, 75, 90)
            
            # Affordability glow
            alpha = 255 if can_afford else 120
            self.draw_glass(screen, rect, bg_color, alpha, 12, glow=can_afford)
            name = self.item_font.render(item.name, True, (255, 255, 255))
            cost = self.item_font.render(f"Cost: {item.cost}", True, (accent_color) if can_afford else (200, 80, 80))
            owned = self.desc_font.render(f"Owned: {item.owned}", True, (150, 150, 150))
            screen.blit(name, (rect.left + 15, rect.top + 5))
            screen.blit(cost, (rect.left + 15, rect.top + 22))
            screen.blit(owned, (rect.left + 15, rect.top + 38))
            
            if rect.collidepoint(pygame.mouse.get_pos()):
                self.draw_tooltip(screen, pygame.mouse.get_pos(), item.description)
                
            y_offset += btn_h + 5
            
        # Ascend Button moved to its own method
        pass

    def draw_ascend_button(self, screen, current_score):
        btn_w, btn_h = 410, 100
        self.ascend_rect = pygame.Rect(570, self.height - 70, btn_w, btn_h)
        glow = int(180 + math.sin(time.time() * 5) * 40)
        self.draw_glass(screen, self.ascend_rect, (255, 215, 0), glow, 10, glow=True)
        asc_t = self.item_font.render("ASCEND", True, (0, 0, 0))
        screen.blit(asc_t, (self.ascend_rect.centerx - asc_t.get_width()//2, self.ascend_rect.centery - asc_t.get_height()//2))

    def draw_settings(self, screen, shake_enabled, is_fullscreen):
        # Shake toggle
        col = (100, 255, 100) if shake_enabled else (255, 100, 100)
        self.draw_glass(screen, self.shake_toggle_rect, col, 150, 6)
        txt = self.small_font.render(f"Shake: {'ON' if shake_enabled else 'OFF'}", True, (255, 255, 255))
        screen.blit(txt, (self.shake_toggle_rect.centerx - txt.get_width()//2, self.shake_toggle_rect.centery - txt.get_height()//2))
        
        # Achievement toggle
        col_ach = (150, 150, 150)
        self.draw_glass(screen, self.ach_toggle_rect, col_ach, 150, 6)
        txt_ach = self.small_font.render("Hall of Fame", True, (255, 255, 255))
        screen.blit(txt_ach, (self.ach_toggle_rect.centerx - txt_ach.get_width()//2, self.ach_toggle_rect.centery - txt_ach.get_height()//2))

        # Fullscreen toggle
        col_full = (150, 200, 255)
        self.draw_glass(screen, self.full_toggle_rect, col_full, 150, 6)
        txt_f = self.small_font.render(f"{'WINDOWED' if is_fullscreen else 'FULLSCREEN'}", True, (255, 255, 255))
        screen.blit(txt_f, (self.full_toggle_rect.centerx - txt_f.get_width()//2, self.full_toggle_rect.centery - txt_f.get_height()//2))

    def draw_tooltip(self, screen, pos, text):
        surf = self.desc_font.render(text, True, (255, 255, 255))
        padding = 8
        rect = pygame.Rect(pos[0] - surf.get_width() - 20, pos[1], surf.get_width() + padding*2, surf.get_height() + padding*2)
        s = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        pygame.draw.rect(s, (30, 35, 45, 230), (0, 0, rect.width, rect.height), border_radius=4)
        pygame.draw.rect(s, (255, 255, 255, 60), (0, 0, rect.width, rect.height), width=1, border_radius=4)
        screen.blit(s, rect.topleft)
        screen.blit(surf, (rect.left + padding, rect.top + padding))

    def handle_shop_click(self, pos, current_score):
        y_offset = 120
        btn_w, btn_h = 410, 100
        for item in self.items:
            rect = pygame.Rect(self.width - 430, y_offset, btn_w, btn_h)
            if rect.collidepoint(pos) and current_score >= item.cost:
                cost = item.cost
                item.buy()
                return item, cost
            y_offset += btn_h + 5
        return None, 0

    def handle_skill_click(self, pos, current_score):
        x, y = 20, 330
        size = 90
        for skill in self.skills:
            rect = pygame.Rect(x, y, size, size)
            if rect.collidepoint(pos):
                if current_score >= skill.upgrade_cost:
                    cost = skill.upgrade_cost
                    skill.level += 1
                    skill.upgrade_cost = int(skill.upgrade_cost * 2.8) # Steeper scaling
                    
                    # Apply buffs based on skill
                    skill.power += skill.base_power * 0.2
                    if skill.name == "Overdrive": 
                        skill.duration += 1.5
                        skill.cooldown = max(20, skill.cooldown - 2)
                    elif skill.name == "Pulse": 
                        skill.duration += 2.0
                        skill.cooldown = max(30, skill.cooldown - 3)
                    elif skill.name == "Midas": 
                        skill.duration += 1.0
                        skill.cooldown = max(60, skill.cooldown - 5)
                    return skill, cost
            y += size + 35
        return None, 0

    def draw_achievement_popup(self, screen, dt):
        if not self.current_popup: return
        
        self.current_popup.popup_time -= dt
        if self.current_popup.popup_time <= 0:
            self.current_popup = None
            return

        # Slide in from bottom
        w, h = 220, 50
        x, y = 20, self.height - h - 50
        rect = pygame.Rect(x, y, w, h)
        
        alpha = 255
        if self.current_popup.popup_time < 0.5:
            alpha = int(255 * (self.current_popup.popup_time / 0.5))
        elif self.current_popup.popup_time > 2.5:
            alpha = int(255 * (3.0 - self.current_popup.popup_time) / 0.5)

        s = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(s, (40, 45, 60, alpha), (0, 0, w, h), border_radius=8)
        pygame.draw.rect(s, (255, 215, 0, alpha), (0, 0, w, h), width=2, border_radius=8)
        
        icon = self.title_font.render(self.current_popup.icon_char, True, (255, 255, 255)) # Note: SysFont might not support emoji well
        name = self.item_font.render(self.current_popup.name, True, (255, 255, 255))
        desc = self.desc_font.render(self.current_popup.description, True, (200, 200, 200))

        s.blit(name, (10, 5))
        s.blit(desc, (10, 25))
        screen.blit(s, rect.topleft)

    def draw_achievements_overlay(self, screen):
        if not self.show_achievements: return
        
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        
        panel_w, panel_h = 400, 450
        panel_rect = pygame.Rect((self.width - panel_w)//2, (self.height - panel_h)//2, panel_w, panel_h)
        self.draw_glass(overlay, panel_rect, (30, 35, 100), 240, 20)
        
        title = self.title_font.render("Hall of Fame", True, (255, 215, 0))
        overlay.blit(title, (panel_rect.centerx - title.get_width()//2, panel_rect.top + 20))
        
        y = panel_rect.top + 100
        for ach in self.achievements.values():
            col = (255, 255, 255) if ach.earned else (100, 100, 100)
            a_name = self.item_font.render(ach.name, True, col)
            a_desc = self.desc_font.render(ach.description, True, (col[0]-40, col[1]-40, col[2]-40))
            
            icon_col = (255, 215, 0) if ach.earned else (50, 50, 100)
            pygame.draw.rect(overlay, icon_col, (panel_rect.left + 30, y, 40, 40), border_radius=8)
            
            overlay.blit(a_name, (panel_rect.left + 85, y))
            overlay.blit(a_desc, (panel_rect.left + 85, y + 22))
            
            if ach.earned:
                check = self.item_font.render("✓", True, (100, 255, 100))
                overlay.blit(check, (panel_rect.right - 50, y + 10))
            
            y += 60
            
        screen.blit(overlay, (0, 0))

    def draw(self, screen, game):
        # Base background handled in main.py
        
        if self.current_tab == "game":
            self.draw_game_tab(screen, game)
        elif self.current_tab == "lab":
            self.draw_lab_tab(screen, game)
        elif self.current_tab == "grotto":
            self.draw_grotto_tab(screen, game)
        elif self.current_tab == "arena":
            self.draw_arena_tab(screen, game)
        elif self.current_tab == "tree":
            self.draw_tree_tab(screen, game)
        elif self.current_tab == "sanctuary":
            self.draw_sanctuary_tab(screen, game)
        elif self.current_tab == "premium":
            self.draw_premium_tab(screen, game)
            
        self.draw_tabs(screen)
        
        if self.show_achievements:
            self.draw_achievements_overlay(screen)

        # Always-on-top: gear button + options overlay
        self.draw_gear_button(screen, self.options_open)
        if self.options_open:
            self.draw_options_menu(screen, game)
            
        # Popup update/draw
        if self.current_popup:
            self.draw_achievement_popup(screen, 0.016)

    # ─────────────────────────────────────────────
    #  GEAR BUTTON
    # ─────────────────────────────────────────────
    def draw_gear_button(self, screen, is_open):
        r = self.gear_btn_rect
        col = (120, 120, 200) if is_open else (70, 70, 110)
        self.draw_glass(screen, r, col, 200, border_radius=12, glow=is_open)
        # Draw a simple gear glyph as text
        icon = self.item_font.render("OPT", True, (220, 220, 255))
        screen.blit(icon, icon.get_rect(center=r.center))

    # ─────────────────────────────────────────────
    #  OPTIONS OVERLAY
    # ─────────────────────────────────────────────
    def draw_options_menu(self, screen, game):
        # Semi-transparent dim
        dim = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        dim.fill((0, 0, 0, 160))
        screen.blit(dim, (0, 0))

        p = self.opt_panel_rect
        self.draw_glass(screen, p, (20, 22, 38), alpha=240, border_radius=20, glow=True)

        # Title
        title = self.sub_font.render("OPTIONS", True, (200, 180, 255))
        screen.blit(title, title.get_rect(centerx=p.centerx, top=p.top + 24))
        pygame.draw.line(screen, (80, 80, 130), (p.left + 30, p.top + 80), (p.right - 30, p.top + 80), 1)

        sy = p.top + 100
        def row_label(text, y):
            lbl = self.item_font.render(text, True, (170, 170, 220))
            screen.blit(lbl, (p.left + 40, y))

        # ── MUSIC VOLUME ──
        row_label("Music Volume", sy)
        track_w = 300
        track_rect = pygame.Rect(p.right - 360, sy + 4, track_w, 22)
        pygame.draw.rect(screen, (50, 50, 80), track_rect, border_radius=8)
        fill_w = int(track_w * self.music_vol)
        pygame.draw.rect(screen, (130, 100, 255), pygame.Rect(track_rect.x, track_rect.y, fill_w, 22), border_radius=8)
        knob_x = track_rect.x + fill_w
        pygame.draw.circle(screen, (220, 200, 255), (knob_x, track_rect.centery), 14)
        self.music_slider_rect = track_rect  # save for click
        vol_pct = self.desc_font.render(f"{int(self.music_vol*100)}%", True, (200, 200, 200))
        screen.blit(vol_pct, (track_rect.right + 14, sy + 2))
        sy += 70

        # ── SFX VOLUME ──
        row_label("SFX Volume", sy)
        sfx_track = pygame.Rect(p.right - 360, sy + 4, track_w, 22)
        pygame.draw.rect(screen, (50, 50, 80), sfx_track, border_radius=8)
        fill_w2 = int(track_w * self.sfx_vol)
        pygame.draw.rect(screen, (100, 200, 255), pygame.Rect(sfx_track.x, sfx_track.y, fill_w2, 22), border_radius=8)
        pygame.draw.circle(screen, (180, 240, 255), (sfx_track.x + fill_w2, sfx_track.centery), 14)
        self.sfx_slider_rect = sfx_track
        sfx_pct = self.desc_font.render(f"{int(self.sfx_vol*100)}%", True, (200, 200, 200))
        screen.blit(sfx_pct, (sfx_track.right + 14, sy + 2))
        sy += 70

        pygame.draw.line(screen, (60, 60, 100), (p.left + 30, sy), (p.right - 30, sy), 1)
        sy += 20

        # ── TOGGLE BUTTONS ── (2 per row)
        btn_w, btn_h = 280, 55
        gap = 30

        def toggle_btn(rect, label, active, on_col, off_col):
            col = on_col if active else off_col
            self.draw_glass(screen, rect, col, 200, border_radius=10, glow=active)
            txt = self.item_font.render(label, True, (255, 255, 255))
            screen.blit(txt, txt.get_rect(center=rect.center))

        # Fullscreen toggle
        self.opt_fs_btn_rect = pygame.Rect(p.left + 40, sy, btn_w, btn_h)
        toggle_btn(self.opt_fs_btn_rect,
                   "Fullscreen: ON" if game.is_fullscreen else "Fullscreen: OFF",
                   game.is_fullscreen, (60, 120, 60), (80, 50, 50))

        # Screen Shake
        self.opt_shake_btn_rect = pygame.Rect(p.left + 40 + btn_w + gap, sy, btn_w, btn_h)
        toggle_btn(self.opt_shake_btn_rect,
                   "Shake: ON" if game.shake_enabled else "Shake: OFF",
                   game.shake_enabled, (60, 120, 60), (80, 50, 50))
        sy += btn_h + 18

        # Hall of Fame
        self.opt_ach_btn_rect = pygame.Rect(p.left + 40, sy, btn_w, btn_h)
        toggle_btn(self.opt_ach_btn_rect, "Hall of Fame", True, (100, 80, 180), (100, 80, 180))
        sy += btn_h + 20

        pygame.draw.line(screen, (60, 60, 100), (p.left + 30, sy), (p.right - 30, sy), 1)
        sy += 16

        # ── RESOLUTION SELECTOR (windowed only) ──
        row_label("Window Size", sy)
        resolutions = [(1280, 720, "1280x720"), (1600, 900, "1600x900"), (1920, 1080, "1920x1080")]
        self.opt_res_rects = []
        rx = p.left + 40
        for rw, rh, rlabel in resolutions:
            is_active = (not game.is_fullscreen and game.display_w == rw and game.display_h == rh)
            rr = pygame.Rect(rx, sy + 38, 180, 45)
            self.opt_res_rects.append((rr, (rw, rh)))
            col = (80, 130, 200) if is_active else (50, 55, 75)
            self.draw_glass(screen, rr, col, 200, border_radius=8, glow=is_active)
            rt = self.desc_font.render(rlabel, True, (255,255,255))
            screen.blit(rt, rt.get_rect(center=rr.center))
            rx += 190
        sy += 105

        pygame.draw.line(screen, (60, 60, 100), (p.left + 30, sy), (p.right - 30, sy), 1)
        sy += 18

        # ── QUIT BUTTON ──
        self.opt_quit_btn_rect = pygame.Rect(p.centerx - 120, sy, 240, 55)
        self.draw_glass(screen, self.opt_quit_btn_rect, (180, 40, 40), 200, border_radius=10, glow=True)
        quit_txt = self.item_font.render("QUIT GAME", True, (255, 200, 200))
        screen.blit(quit_txt, quit_txt.get_rect(center=self.opt_quit_btn_rect.center))

        # ── CLOSE BUTTON (X) ──
        self.opt_close_rect = pygame.Rect(p.right - 52, p.top + 12, 40, 40)
        self.draw_glass(screen, self.opt_close_rect, (120, 40, 40), 200, border_radius=8)
        close_txt = self.item_font.render("X", True, (255, 150, 150))
        screen.blit(close_txt, close_txt.get_rect(center=self.opt_close_rect.center))

    # ─────────────────────────────────────────────
    #  OPTIONS CLICK HANDLER  (returns action str or None)
    # ─────────────────────────────────────────────
    def handle_options_click(self, pos, game, running_ref):
        """Returns 'quit' to signal the game loop should stop, else None."""
        if self.opt_close_rect.collidepoint(pos):
            self.options_open = False
            return None
        if self.opt_fs_btn_rect.collidepoint(pos):
            game.is_fullscreen = not game.is_fullscreen
            if game.is_fullscreen:
                game.screen = pygame.display.set_mode((game.WIDTH, game.HEIGHT), pygame.FULLSCREEN)
            else:
                game.screen = pygame.display.set_mode((game.display_w, game.display_h))
            return None
        if self.opt_shake_btn_rect.collidepoint(pos):
            game.shake_enabled = not game.shake_enabled
            return None
        if self.opt_ach_btn_rect.collidepoint(pos):
            self.options_open = False
            self.show_achievements = True
            return None
        if self.opt_quit_btn_rect.collidepoint(pos):
            return 'quit'
        # Resolution buttons
        for rr, (rw, rh) in self.opt_res_rects:
            if rr.collidepoint(pos):
                game.display_w, game.display_h = rw, rh
                if not game.is_fullscreen:
                    game.screen = pygame.display.set_mode((rw, rh))
                return None
        # Slider clicks
        if self.music_slider_rect.collidepoint(pos):
            self.dragging_slider = 'music'
            self._update_slider('music', pos[0])
        elif self.sfx_slider_rect.collidepoint(pos):
            self.dragging_slider = 'sfx'
            self._update_slider('sfx', pos[0])
        return None

    def handle_options_drag(self, pos):
        """Call every frame while mouse button held down."""
        if self.dragging_slider == 'music':
            self._update_slider('music', pos[0])
        elif self.dragging_slider == 'sfx':
            self._update_slider('sfx', pos[0])

    def handle_options_release(self):
        self.dragging_slider = None

    def _update_slider(self, which, mouse_x):
        if which == 'music':
            r = self.music_slider_rect
        else:
            r = self.sfx_slider_rect
        val = max(0.0, min(1.0, (mouse_x - r.x) / r.width))
        if which == 'music':
            self.music_vol = val
            pygame.mixer.music.set_volume(val)
        else:
            self.sfx_vol = val
            # SFX channels volume applied on next play

    def draw_tabs(self, screen):
        tabs = [("GAME", "game"), ("LAB", "lab"), ("GROTTO", "grotto"), ("ARENA", "arena"), ("TREE", "tree"), ("VILLAGE", "sanctuary"), ("SHOP", "premium")]
        w = self.width // len(tabs)
        for i, (name, tab_id) in enumerate(tabs):
            rect = pygame.Rect(i * w, self.height - 100, w, 100)
            is_active = self.target_tab == tab_id
            self.draw_glass(screen, rect, self.theme.accent_col if is_active else self.theme.main_col, alpha=120 if is_active else 60)
            
            color = (255, 255, 255) if is_active else (140, 140, 140)
            txt = self.item_font.render(name, True, color)
            screen.blit(txt, txt.get_rect(center=rect.center))
            
            if rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
                if self.target_tab != tab_id:
                    self.target_tab = tab_id

    def draw_game_tab(self, screen, game):
        # Sidebar & Shop
        self.draw_shop(screen, game.score, 0.016, game.slime.color, game.slime.stage)
        
        # Skills
        self.draw_skills(screen, 0.016, game.score)
        
        self.draw_score(screen, game.score, game.get_total_cps(), game.slime.color, game.combo, game.combo_timer, game.prestige_mult, game.score_pulse)
        self.draw_xp_bar(screen, game.xp, game.xp_target)
        self.draw_settings(screen, game.shake_enabled, game.is_fullscreen)
        self.draw_stats(screen, game)
        
        # Overlay FX
        screen.blit(self.scanline_surf, (0, 0))

        if game.slime.stage >= 6:
            self.draw_ascend_button(screen, game.score)

    def draw_stats(self, screen, game):
        # Positioned at bottom-right, above the tab bar and away from the shop panel
        panel_w, panel_h = 380, 200
        rect = pygame.Rect(self.width - 450 - panel_w - 20, self.height - 110 - panel_h, panel_w, panel_h)
        self.draw_glass(screen, rect, (30, 30, 45), alpha=160, border_radius=14)
        
        title = self.item_font.render("LIFETIME STATS", True, (200, 200, 255))
        screen.blit(title, (rect.x + 20, rect.y + 14))
        pygame.draw.line(screen, (100, 100, 200, 80), (rect.x + 16, rect.y + 56), (rect.right - 16, rect.y + 56), 1)
        
        play_time = int(time.time() - game.start_time)
        hrs = play_time // 3600
        mins = (play_time % 3600) // 60
        
        stats = [
            ("Total Clicks", f"{game.total_clicks:,}"),
            ("Bosses Defeated", str(max(0, game.arena_level - 1))),
            ("Max Combo", str(game.max_combo)),
            ("Time Played", f"{hrs}h {mins}m")
        ]
        
        y = rect.y + 66
        for label, val in stats:
            lbl_txt = self.desc_font.render(label, True, (140, 140, 180))
            val_txt = self.desc_font.render(val, True, (230, 230, 255))
            screen.blit(lbl_txt, (rect.x + 20, y))
            screen.blit(val_txt, (rect.right - val_txt.get_width() - 20, y))
            y += 32

    def draw_lab_tab(self, screen, game):
        # Laboratory background
        screen.fill((5, 5, 18))
        
        # Draw background tanks with liquid
        self.draw_liquid_tank(screen, pygame.Rect(45, 150, 65, 220), (150, 50, 255), wave_offset=time.time()*1.8)
        self.draw_liquid_tank(screen, pygame.Rect(self.width - 110, 150, 65, 220), (255, 50, 150), wave_offset=time.time()*2.2)
        
        # Central Tank for Slime
        tank_rect = pygame.Rect(self.width // 2 - 140, 80, 280, 350)
        # Background of tank
        pygame.draw.rect(screen, (10, 15, 30), tank_rect, border_radius=25)
        
        # Draw liquid in central tank (low level)
        self.draw_liquid_tank(screen, tank_rect, (0, 180, 255, 60), wave_offset=time.time()*0.5, fill_percent=0.3, draw_glass_frame=False)
        
        # Tank edges
        self.draw_glass(screen, tank_rect, (0, 200, 255), 40, border_radius=25, glow=True)
        
        # Slime in Lab View
        # main loop handles logic, we just reposition for drawing
        game.slime.x, game.slime.y = tank_rect.centerx, tank_rect.centery
        is_cosmic = any(p.id == 'skin_cosmic' and p.purchased for p in game.ui.premium_items)
        game.slime.draw(screen, is_cosmic=is_cosmic)
        
        if self.ascend_rect is not None:
            hover = self.ascend_rect.collidepoint(pygame.mouse.get_pos())
            col = self.theme.accent_col if hover else self.theme.main_col
            self.draw_glass(screen, self.ascend_rect, col, glow=hover)
            txt = self.item_font.render("ASCEND", True, (255, 255, 255))
            screen.blit(txt, txt.get_rect(center=self.ascend_rect.center))
        
        # Crystals Header
        header_rect = pygame.Rect(self.width // 2 - 100, 20, 200, 100)
        self.draw_glass(screen, header_rect, (0, 255, 255), 80)
        c_txt = self.item_font.render(f"💎 {game.crystals}", True, (255, 255, 255))
        screen.blit(c_txt, c_txt.get_rect(center=header_rect.center))
        
        # Lab Sidebars
        mut_rect = pygame.Rect(15, 100, 180, 420)
        self.draw_glass_panel(screen, mut_rect, (150, 50, 255), "MUTATIONS")
        
        # List mutations
        my = mut_rect.top + 40
        for mut in self.mutations:
            rect = pygame.Rect(mut_rect.x + 10, my, mut_rect.width - 20, 100)
            self.draw_mutation_card(screen, rect, mut, game.crystals)
            my += 60

        log_rect = pygame.Rect(self.width - 195, 100, 180, 420)
        self.draw_glass_panel(screen, log_rect, (255, 50, 150), "GENETIC LOG")
        
        # Draw active mutations in log
        ly_val: int = 140
        for mut_l in self.mutations:
            if mut_l.active:
                txt_mut = self.desc_font.render(f"> {mut_l.name} ACTIVE", True, mut_l.color)
                screen.blit(txt_mut, (log_rect.x + 10, ly_val))
                ly_val = int(ly_val) + 20

    def draw_mutation_card(self, screen, rect, mut, current_crystals):
        can_afford = current_crystals >= mut.cost or mut.owned
        bg_col = (40, 40, 60) if can_afford else (20, 20, 25)
        if rect.collidepoint(pygame.mouse.get_pos()) and can_afford:
            bg_col = (60, 60, 90)
            
        self.draw_glass(screen, rect, bg_col, 150 if can_afford else 80, border_radius=8, glow=mut.active)
        
        # Name
        name_col = (255, 255, 255) if can_afford else (100, 100, 100)
        name_txt = self.hint_font.render(mut.name, True, name_col)
        screen.blit(name_txt, (rect.x + 8, rect.y + 5))
        
        # Cost or Status
        if mut.owned:
            status_txt = self.hint_font.render("OWNED" if not mut.active else "ACTIVE", True, mut.color)
        else:
            status_txt = self.hint_font.render(f"💎 {mut.cost}", True, (0, 255, 255) if can_afford else (200, 80, 80))
        screen.blit(status_txt, (rect.x + 8, rect.y + 22))

    def handle_lab_click(self, pos, current_crystals, companions):
        mut_rect = pygame.Rect(15, 100, 180, 420)
        my = mut_rect.top + 40
        
        # Soul Companion: Crystal (Cost reduction)
        cost_mult = 0.95 if any(c.spirit_type == 'crystal' for c in companions) else 1.0
        
        for mut in self.mutations:
            rect = pygame.Rect(mut_rect.x + 10, my, mut_rect.width - 20, 100)
            if rect.collidepoint(pos):
                final_cost = int(mut.cost * cost_mult)
                if mut.owned:
                    mut.active = not mut.active
                    return "toggle", 0
                elif current_crystals >= final_cost:
                    mut.owned = True
                    mut.active = True
                    return "buy", final_cost
            my += 60
        return None, 0

    def draw_liquid_tank(self, screen, rect, color, wave_offset=0, fill_percent=0.7, draw_glass_frame=True):
        if draw_glass_frame:
            # Glass backdrop
            self.draw_glass(screen, rect, (20, 20, 35), 120, border_radius=12)
        
        # Liquid surface (sin wave)
        liquid_surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        fill_height = fill_percent * rect.height
        
        # Create points for the liquid polygon
        points = [(0, rect.height)]
        for x in range(0, rect.width + 1, 2):
            # Combined sin waves for more complex fluid feel
            y_wave = math.sin(x * 0.08 + wave_offset) * 4 + math.cos(x * 0.15 - wave_offset * 0.5) * 2
            y = rect.height - fill_height + y_wave
            points.append((x, y))
        points.append((rect.width, rect.height))
        
        # Draw the liquid
        pygame.draw.polygon(liquid_surface, color if len(color) == 4 else (*color, 140), points)
        
        # Specular highlight on surface
        if len(points) > 2:
            # Use list of points for lines call
            line_pts = [ (p[0], p[1]) for p in points[1:-1] ]
            pygame.draw.lines(liquid_surface, (255, 255, 255, 80), False, line_pts, 2)
            
        # Add some random bubbles rising
        bubble_time = time.time()
        for i in range(5):
            bx = (i * 20 + bubble_time * 20) % rect.width
            by = (rect.height - (i * 40 + bubble_time * 50) % (fill_height * 0.8))
            if by > rect.height - fill_height:
                pygame.draw.circle(liquid_surface, (255, 255, 255, 40), (int(bx), int(by)), 2)

        screen.blit(liquid_surface, rect.topleft)
        
        # Glass reflection shine
        if draw_glass_frame:
            shine_w = rect.width // 4
            shine_rect = pygame.Rect(rect.x + 8, rect.y + 8, shine_w, rect.height - 16)
            pygame.draw.rect(screen, (255, 255, 255, 15), shine_rect, border_radius=6)

    def draw_glass_panel(self, screen, rect, color, title=""):
        self.draw_glass(screen, rect, color, 45)
        if title:
            t_txt = self.hint_font.render(title, True, color)
            screen.blit(t_txt, (rect.x + 12, rect.y + 8))
            pygame.draw.line(screen, (*color, 100), (rect.x + 10, rect.y + 25), (rect.right - 10, rect.y + 25), 1)

    def trigger_achievement(self, key):
        if key in self.achievements and not self.achievements[key].earned:
            self.achievements[key].earned = True
            self.achievements[key].popup_time = 3.0
            self.current_popup = self.achievements[key]
            return True
        return False
    def draw_grotto_tab(self, screen, game):
        # Cave background (Darker, rocky)
        screen.fill((10, 8, 15))
        
        # Draw some rocky background shapes
        for i in range(5):
             rx = 40 + i * 120
             ry = 150 + (i % 2) * 40
             pygame.draw.circle(screen, (30, 25, 40), (rx, ry), 80)
        
        # Main mining rock
        rock_rect = pygame.Rect(self.width // 2 - 120, self.height // 2 - 140, 240, 200)
        self.mining_rock_rect = rock_rect
        glow = int(100 + math.sin(time.time() * 3) * 50)
        self.draw_glass(screen, rock_rect, (50, 40, 70), 200, border_radius=30, glow=True)
        
        # Crystal clusters on the rock
        for i in range(3):
            cx = rock_rect.centerx + math.cos(i * 2 + time.time()) * 40
            cy = rock_rect.centery + math.sin(i * 2 + time.time()) * 40
            pygame.draw.circle(screen, (0, 255, 255, 180), (int(cx), int(cy)), 15)
            pygame.draw.circle(screen, (255, 255, 255, 220), (int(cx), int(cy)), 5)
        
        # Mining Info
        info_rect = pygame.Rect(self.width // 2 - 150, 40, 300, 60)
        self.draw_glass(screen, info_rect, (0, 150, 255), 60)
        m_txt = self.item_font.render("CRYSTAL GROTTO", True, (0, 255, 255))
        screen.blit(m_txt, m_txt.get_rect(center=(info_rect.centerx, info_rect.centery - 10)))
        
        hint_txt = self.desc_font.render("Click the Crystalline Mass to mine crystals!", True, (150, 150, 180))
        screen.blit(hint_txt, hint_txt.get_rect(center=(info_rect.centerx, info_rect.centery + 15)))

        # Crystal counter
        c_txt = self.item_font.render(f"EQUIPPED: 💎 {game.crystals}", True, (255, 255, 255))
        screen.blit(c_txt, (self.width // 2 - c_txt.get_width()//2, self.height - 110))

    def draw_arena_tab(self, screen, game):
        # Arena background
        screen.fill((20, 10, 10))
        
        # Draw central combat area
        self.arena_boss_rect = pygame.Rect(self.width // 2 - 150, 150, 300, 250)
        self.enemy_visual.draw(screen, self.arena_boss_rect)
        
        # Draw Boss HP Bar
        hp_bar_rect = pygame.Rect(100, 50, self.width - 200, 30)
        pygame.draw.rect(screen, (50, 20, 20), hp_bar_rect, border_radius=15)
        
        hp_pct = max(0, game.boss_hp / game.boss_max_hp)
        fill_w = int((hp_bar_rect.width - 4) * hp_pct)
        if fill_w > 0:
            fill_rect = pygame.Rect(hp_bar_rect.x + 2, hp_bar_rect.y + 2, fill_w, hp_bar_rect.height - 4)
            pygame.draw.rect(screen, (255, 50, 100), fill_rect, border_radius=13)
            
        hp_txt = self.hint_font.render(f"BOSS HP: {int(game.boss_hp)} / {game.boss_max_hp}", True, (255, 255, 255))
        screen.blit(hp_txt, hp_txt.get_rect(center=hp_bar_rect.center))
        
        # Level Indicator
        lvl_txt = self.item_font.render(f"ARENA LEVEL {game.arena_level}", True, (255, 100, 100))
        screen.blit(lvl_txt, (self.width // 2 - lvl_txt.get_width()//2, 20))
        
        # Timer
        timer_col = (255, 255, 255) if game.arena_timer > 5 else (255, 50, 100)
        time_txt = self.title_font.render(f"{max(0, int(game.arena_timer))}", True, timer_col)
        screen.blit(time_txt, (self.width - 80, 100))
        
        # Combat Hint
        hint_txt = self.desc_font.render("DEFEAT THE BOSS BEFORE TIME RUNS OUT!", True, (150, 100, 100))
        screen.blit(hint_txt, hint_txt.get_rect(center=(self.width // 2, 420)))

    def handle_grotto_click(self, pos):
        if hasattr(self, 'mining_rock_rect') and self.mining_rock_rect.collidepoint(pos):
            return True
        return False
        
    def draw_tree_tab(self, screen, game):
        # Cosmic Background
        screen.fill(self.theme.bg_col)
        
        # Parallax Stars
        t = time.time()
        for i in range(50):
            speed = (i % 5 + 1) * 0.2
            x = (i * 137 + t * speed * 50) % self.width
            y = (i * 261 + t * speed * 30) % self.height
            size = (i % 3) + 1
            pygame.draw.circle(screen, (200, 200, 255, 100), (int(x), int(y)), size)
            
        # Nebula Glow (Central)
        neb_col = self.theme.main_col
        nebula_surf = pygame.Surface((600, 600), pygame.SRCALPHA)
        for r in range(10):
            pygame.draw.circle(nebula_surf, (*neb_col, 5), (300, 300), 300 - r*20)
        screen.blit(nebula_surf, nebula_surf.get_rect(center=(self.width//2, self.height//2)), special_flags=pygame.BLEND_ADD)

        # Header
        h_rect = pygame.Rect(self.width//2 - 200, 30, 400, 60)
        self.draw_glass(screen, h_rect, self.theme.main_col, 180, glow=True)
        title = self.title_font.render("CELESTIAL TREE", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=h_rect.center))
        
        # PP Display
        pp_rect = pygame.Rect(self.width//2 - 100, 100, 200, 40)
        self.draw_glass(screen, pp_rect, (255, 200, 100), 100)
        pp_txt = self.item_font.render(f"🌌 {game.prestige_points} PP", True, (255, 200, 255))
        screen.blit(pp_txt, pp_txt.get_rect(center=pp_rect.center))

        # Connections
        for node in self.tree_nodes:
            if node.reqs:
                for req_id in node.reqs:
                    req_node = next((n for n in self.tree_nodes if n.id == req_id), None)
                    if req_node:
                        col = (100, 255, 100) if req_node.bought else (50, 50, 100)
                        pygame.draw.line(screen, col, node.pos, req_node.pos, 3)

        # Draw Nodes
        for node in self.tree_nodes:
            node_rect = pygame.Rect(0, 0, 60, 60)
            node_rect.center = node.pos
            node.rect = node_rect
            
            can_buy = game.prestige_points >= node.cost and not node.bought
            if node.reqs:
                can_buy = can_buy and all(next((n.bought for n in self.tree_nodes if n.id == r), False) for r in node.reqs)
            
            col = (255, 200, 100) if node.bought else (self.theme.main_col if can_buy else (80, 80, 80))
            self.draw_glass(screen, node_rect, col, alpha=200 if node.bought else 150, glow=can_buy or node.bought)
            
            txt = self.item_font.render(node.name[0], True, (255, 255, 255))
            screen.blit(txt, txt.get_rect(center=node.pos))
            
            if node_rect.collidepoint(pygame.mouse.get_pos()):
                info_rect = pygame.Rect(node.pos[0] + 40, node.pos[1] - 30, 200, 90)
                self.draw_glass(screen, info_rect, (20, 20, 30), 240)
                n_t = self.item_font.render(node.name, True, (255, 255, 255))
                d_t = self.desc_font.render(node.description, True, (200, 200, 200))
                c_t = self.small_font.render(f"Cost: {node.cost} PP", True, (255, 255, 100))
                screen.blit(n_t, (info_rect.x + 10, info_rect.y + 10))
                screen.blit(d_t, (info_rect.x + 10, info_rect.y + 40))
                screen.blit(c_t, (info_rect.x + 10, info_rect.y + 65))

    def handle_tree_click(self, pos, current_pp):
        for node in self.tree_nodes:
            if hasattr(node, 'rect') and node.rect.collidepoint(pos):
                if not node.bought and current_pp >= node.cost:
                    # Check requirements
                    if not node.reqs or all(next(n.bought for n in self.tree_nodes if n.id == r) for r in node.reqs):
                        return node, node.cost
        return None, 0

    def draw_sanctuary_tab(self, screen, game):
        # Background
        screen.fill((10, 10, 25))
        # Draw some decorative "grass" or "platform"
        pygame.draw.ellipse(screen, (20, 30, 60), (50, 200, 480, 250))
        pygame.draw.ellipse(screen, (30, 45, 90), (60, 210, 460, 230), width=2)

        # Draw Sanctuary Title
        h_rect = pygame.Rect(50, 30, 500, 60)
        self.draw_glass(screen, h_rect, self.theme.main_col, 180, glow=True)
        title = self.title_font.render("SLIME SANCTUARY", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=h_rect.center))

        # Drawer sidebar for buildings
        side_rect = pygame.Rect(560, 0, 240, self.height - 100)
        self.draw_glass(screen, side_rect, (20, 25, 40), 200)
        
        y_off = 20
        for b in self.buildings:
            rect = pygame.Rect(side_rect.x + 10, y_off, side_rect.width - 20, 110)
            b.rect = rect
            
            can_afford = game.score >= b.get_cost() and game.crystals >= b.get_crystal_cost()
            bg_col = (40, 45, 70) if can_afford else (20, 20, 30)
            
            if rect.collidepoint(pygame.mouse.get_pos()):
                bg_col = (60, 65, 100) if can_afford else (30, 30, 45)
            
            self.draw_glass(screen, rect, bg_col, 180, border_radius=10, glow=can_afford)
            
            # Text
            name_t = self.item_font.render(f"{b.name} (Lv {b.level})", True, b.color)
            desc_t = self.desc_font.render(b.description, True, (200, 200, 200))
            cost_t = self.small_font.render(f"Cost: {b.get_cost():,} Gold", True, (255, 215, 0))
            cry_t = self.small_font.render(f"Cost: {b.get_crystal_cost():,} Crystals", True, (0, 255, 255))
            
            screen.blit(name_t, (rect.x + 10, rect.y + 10))
            screen.blit(desc_t, (rect.x + 10, rect.y + 35))
            screen.blit(cost_t, (rect.x + 10, rect.y + 65))
            screen.blit(cry_t, (rect.x + 10, rect.y + 85))
            
            y_off += 125

        # Draw Isometric Buildings in Central Area
        # Simple positions for now
        positions = [(180, 280), (400, 280), (180, 380), (400, 380)]
        for i, b in enumerate(self.buildings):
            if b.level > 0:
                pos = positions[i]
                # Draw a "base"
                pygame.draw.circle(screen, (40, 50, 100), pos, 40 + math.sin(time.time()*2)*2)
                # Draw building icon/shape
                size = 30 + b.level # Growth
                if b.id == "hut":
                    pygame.draw.rect(screen, b.color, (pos[0]-size//2, pos[1]-size, size, size), border_top_left_radius=size//2, border_top_right_radius=size//2)
                elif b.id == "altar":
                    pygame.draw.polygon(screen, b.color, [(pos[0], pos[1]-size), (pos[0]-size//2, pos[1]), (pos[0]+size//2, pos[1])])
                elif b.id == "academy":
                    pygame.draw.rect(screen, b.color, (pos[0]-size//2, pos[1]-size*1.5, size, size*1.5))
                elif b.id == "mint":
                    pygame.draw.circle(screen, b.color, (pos[0], pos[1]-size//2), size//2)

    def draw_sanctuary_tab(self, screen, game):
        # Background
        screen.fill((10, 10, 25))
        # Draw some decorative "grass" or "platform"
        pygame.draw.ellipse(screen, (20, 30, 60), (50, 200, 480, 250))
        pygame.draw.ellipse(screen, (30, 45, 90), (60, 210, 460, 230), width=2)

        # Draw Sanctuary Title
        h_rect = pygame.Rect(50, 30, 500, 60)
        self.draw_glass(screen, h_rect, self.theme.main_col, 180, glow=True)
        title = self.title_font.render("SLIME SANCTUARY", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=h_rect.center))

        # Drawer sidebar for buildings
        side_rect = pygame.Rect(560, 0, 240, self.height - 100)
        self.draw_glass(screen, side_rect, (20, 25, 40), 200)
        
        y_off = 20
        for b in self.buildings:
            rect = pygame.Rect(side_rect.x + 10, y_off, side_rect.width - 20, 110)
            b.rect = rect
            
            can_afford = game.score >= b.get_cost() and game.crystals >= b.get_crystal_cost()
            bg_col = (40, 45, 70) if can_afford else (20, 20, 30)
            
            if rect.collidepoint(pygame.mouse.get_pos()):
                bg_col = (60, 65, 100) if can_afford else (30, 30, 45)
            
            self.draw_glass(screen, rect, bg_col, 180, border_radius=10, glow=can_afford)
            
            # Text
            name_t = self.item_font.render(f"{b.name} (Lv {b.level})", True, b.color)
            desc_t = self.desc_font.render(b.description, True, (200, 200, 200))
            cost_t = self.small_font.render(f"Cost: {b.get_cost():,} Gold", True, (255, 215, 0))
            cry_t = self.small_font.render(f"Cost: {b.get_crystal_cost():,} Crystals", True, (0, 255, 255))
            
            screen.blit(name_t, (rect.x + 10, rect.y + 10))
            screen.blit(desc_t, (rect.x + 10, rect.y + 35))
            screen.blit(cost_t, (rect.x + 10, rect.y + 65))
            screen.blit(cry_t, (rect.x + 10, rect.y + 85))
            
            y_off += 125

        # Draw Isometric Buildings in Central Area
        # Simple positions for now
        positions = [(180, 280), (400, 280), (180, 380), (400, 380)]
        for i, b in enumerate(self.buildings):
            if b.level > 0:
                pos = positions[i]
                # Draw a "base"
                pygame.draw.circle(screen, (40, 50, 100), pos, 40 + math.sin(time.time()*2)*2)
                # Draw building icon/shape
                size = 30 + b.level # Growth
                if b.id == "hut":
                    pygame.draw.rect(screen, b.color, (pos[0]-size//2, pos[1]-size, size, size), border_top_left_radius=size//2, border_top_right_radius=size//2)
                elif b.id == "altar":
                    pygame.draw.polygon(screen, b.color, [(pos[0], pos[1]-size), (pos[0]-size//2, pos[1]), (pos[0]+size//2, pos[1])])
                elif b.id == "academy":
                    pygame.draw.rect(screen, b.color, (pos[0]-size//2, pos[1]-size*1.5, size, size*1.5))
                elif b.id == "mint":
                    pygame.draw.circle(screen, b.color, (pos[0], pos[1]-size//2), size//2)

    def handle_sanctuary_click(self, pos, current_gold, current_crystals):
        for b in self.buildings:
            if b.rect.collidepoint(pos):
                if current_gold >= b.get_cost() and current_crystals >= b.get_crystal_cost():
                    g_cost = b.get_cost()
                    c_cost = b.get_crystal_cost()
                    b.level += 1
                    return b, g_cost, c_cost
        return None, 0, 0

    def draw_premium_tab(self, screen, game):
        # Premium/Dark aesthetic
        screen.fill((10, 8, 18))
        
        # Top Header (Aether Currency Display)
        h_rect = pygame.Rect(self.width//2 - 250, 20, 500, 100)
        self.draw_glass(screen, h_rect, (200, 50, 200), 100, glow=True)
        title = self.title_font.render("AETHER SHOP", True, (255, 200, 255))
        screen.blit(title, title.get_rect(center=(self.width//2 - 60, 45)))
        
        # Aether Balance
        a_rect = pygame.Rect(self.width//2 + 100, 25, 140, 40)
        self.draw_glass(screen, a_rect, (30, 10, 30), 180, border_radius=8)
        a_txt = self.item_font.render(f"💠 {game.aether}", True, (255, 100, 255))
        screen.blit(a_txt, a_txt.get_rect(center=a_rect.center))
        
        # Draw Real Money items (Aether packs) on Left
        rm_rect = pygame.Rect(50, 100, 300, 400)
        self.draw_glass_panel(screen, rm_rect, (150, 50, 200), "AETHER CORES (Steam MTX)")
        
        # Draw Aether items on Right
        ig_rect = pygame.Rect(self.width - 350, 100, 300, 400)
        self.draw_glass_panel(screen, ig_rect, (255, 150, 100), "PREMIUM UPGRADES")
        
        y_left = 140
        y_right = 140
        
        for p_item in self.premium_items:
            # Determine which side
            is_rm = p_item.cost_aether == -1
            panel_x = rm_rect.x if is_rm else ig_rect.x
            panel_w = rm_rect.width
            y_base = y_left if is_rm else y_right
            
            rect = pygame.Rect(panel_x + 10, y_base, panel_w - 20, 80)
            p_item.rect = rect
            
            can_afford = True
            if not is_rm:
                can_afford = game.aether >= p_item.cost_aether and not p_item.purchased
            if p_item.purchased:
                can_afford = False
                
            hover = rect.collidepoint(pygame.mouse.get_pos())
            bg_col = (50, 30, 60) if is_rm else ((60, 50, 30) if can_afford else (40, 40, 40))
            if hover and can_afford:
                bg_col = (70, 50, 80) if is_rm else (80, 70, 40)
                
            self.draw_glass(screen, rect, bg_col, 180, 10, glow=(hover and can_afford))
            
            # Icon
            pygame.draw.circle(screen, p_item.color, (rect.x + 40, rect.centery), 25)
            icon = self.sub_font.render(p_item.icon_text, True, (255, 255, 255))
            screen.blit(icon, icon.get_rect(center=(rect.x + 40, rect.centery)))
            
            # Text
            n_txt = self.item_font.render(p_item.name, True, (255, 255, 255))
            d_txt = self.desc_font.render(p_item.description, True, (180, 180, 180))
            screen.blit(n_txt, (rect.x + 75, rect.y + 10))
            screen.blit(d_txt, (rect.x + 75, rect.y + 30))
            
            # Cost
            if p_item.purchased:
                c_txt = self.item_font.render("OWNED", True, (100, 255, 100))
            elif is_rm:
                c_txt = self.item_font.render(p_item.cost_real, True, (100, 255, 100))
            else:
                col = (255, 100, 255) if can_afford else (200, 100, 100)
                c_txt = self.item_font.render(f"Cost: {p_item.cost_aether} 💠", True, col)
            screen.blit(c_txt, (rect.x + 75, rect.y + 55))
            
            if is_rm: y_left += 90
            else: y_right += 90

    def handle_premium_click(self, pos, current_aether):
        for p in self.premium_items:
            if hasattr(p, 'rect') and p.rect.collidepoint(pos):
                if p.purchased: return None, 0
                if p.cost_aether == -1: # Real Money Mock
                    return p, 0
                elif current_aether >= p.cost_aether:
                    return p, p.cost_aether
        return None, 0
