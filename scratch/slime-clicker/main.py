import pygame
import sys
import time
import random
import math
from slime import Slime
from ui import UI, Skill, ShopItem
from particles import ParticleSystem, FloatingText
from save_manager import SaveManager
from audio_manager import AudioManager

class GoldenEvent:
    def __init__(self, w, h):
        self.active = False
        self.x, self.y = 0.0, 0.0
        self.vx, self.vy = 0.0, 0.0
        self.w, self.h = w, h
        self.rect = pygame.Rect(0, 0, 40, 40)
        self.lifetime = 0.0
    
    def spawn(self):
        self.active = True
        self.lifetime = 10.0 # 10 seconds to click
        dir = random.choice(["left", "right"])
        self.y = random.randint(100, self.h - 100)
        if dir == "left":
            self.x = -50
            self.vx = random.uniform(80, 150)
        else:
            self.x = self.w + 50
            self.vx = random.uniform(-150, -80)
        
        self.vy = random.uniform(-30, 30)
        
    def update(self, dt):
        if self.active:
            self.x += self.vx * dt
            self.y += self.vy * dt
            # Wavy motion
            self.y += math.sin(time.time() * 5) * 2
            self.rect.center = (int(self.x), int(self.y))
            self.lifetime -= dt
            if self.lifetime <= 0 or self.x < -100 or self.x > self.w + 100:
                self.active = False
                
    def click(self):
        if self.active:
            self.active = False
            return True
        return False

class Game:
    def __init__(self):
        pygame.init()
        # Internal logic resolution – always 1920×1080
        self.WIDTH, self.HEIGHT = 1920, 1080
        self.FPS = 60
        # Windowed display resolution (can be changed by player)
        self.display_w, self.display_h = 1280, 720
        self.is_fullscreen = True
        if self.is_fullscreen:
            self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT), pygame.FULLSCREEN)
        else:
            self.screen = pygame.display.set_mode((self.display_w, self.display_h))
        # Off-screen surface – all rendering goes here, then scaled to window
        self.render_surf = pygame.Surface((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Slime Clicker: THE ULTIMATE EVOLUTION")
        self.clock = pygame.time.Clock()
        self.save_manager = SaveManager()
        self.audio = AudioManager()
        self.audio.play_music("bgm_main")
        
        # Game State
        self.score = 0
        self.total_clicks = 0
        self.click_power = 1
        self.click_mult = 1
        self.cps = 0
        self.combo = 0
        self.combo_timer = 0.0
        self.crit_chance = 0.05
        self.crit_mult = 5.0
        self.prestige_mult = 1.0
        self.shake_enabled = True
        self.active_mult = 1.0
        self.cps_mult = 1.0
        self.gold_mult = 1.0
        self.bg_color = [4, 4, 8]
        self.score_pulse = 0.0
        self.chromatic_aberration = 0.0
        
        # XP System
        self.xp = 0
        self.xp_target = 100
        self.crystals = 0
        self.aether = 0
        self.last_save_time = time.time()
        self.start_time = time.time()
        self.max_combo = 0
        self.current_tab = "game"
        
        # Assets
        self.slime = Slime((self.WIDTH // 2 - 200), self.HEIGHT // 2, 220)
        self.ui = UI(self.WIDTH, self.HEIGHT)
        self.ps = ParticleSystem()
        
        # Default State (before Load)
        self.crystal_timer = 0.0
        self.arena_level = 1
        self.boss_max_hp = 1000
        self.boss_hp = 1000
        self.arena_timer = 30.0
        self.in_combat = False
        self.prestige_points = 0
        self.arena_reward_mult = 1.0
        self.shake_amount = 0.0
        self.shake_time = 0.0
        self.flash_alpha = 0.0
        self.golden_event = GoldenEvent(self.WIDTH, self.HEIGHT)
        
        # Load Data
        save_data = self.save_manager.load()
        if save_data:
            self.score = save_data.get('score', 0)
            self.total_clicks = save_data.get('total_clicks', 0)
            self.click_power = save_data.get('click_power', 1)
            self.cps = save_data.get('cps', 0)
            self.xp = save_data.get('xp', 0)
            self.xp_target = save_data.get('xp_target', 100)
            self.prestige_mult = save_data.get('prestige_mult', 1.0)
            self.shake_enabled = save_data.get('shake_enabled', True)
            self.crit_chance = save_data.get('crit_chance', 0.05)
            self.crit_mult = save_data.get('crit_mult', 5.0)
            self.crystals = save_data.get('crystals', 0)
            
            self.max_combo = save_data.get('max_combo', 0)
            self.start_time = save_data.get('start_time', time.time())
            
            # Reconstruct stage based on xp_target scaling (simplified)
            test_xp = 100
            while test_xp < self.xp_target:
                self.slime.evolve()
                test_xp = int(test_xp * 2.5)
            
            # Load Achievements
            saved_ach = save_data.get('achievements', {})
            for k, earned in saved_ach.items():
                if k in self.ui.achievements:
                    self.ui.achievements[k].earned = earned
            
            # Load Skill Levels
            saved_skills = save_data.get('skills', {})
            for i, s in enumerate(self.ui.skills):
                if s.name in saved_skills:
                    s_data = saved_skills[s.name]
                    s.level = s_data.get('level', 1)
                    s.upgrade_cost = s_data.get('upgrade_cost', 500)
                    s.power = s_data.get('power', s.base_power)

            # Load Shop Ownership
            saved_items = save_data.get('shop_items', {})
            for item in self.ui.items:
                if item.name in saved_items:
                    item.owned = saved_items[item.name].get('owned', 0)
                    item.cost = saved_items[item.name].get('cost', item.base_cost)
            
            # Load Mutations
            saved_mutations = save_data.get('mutations', {})
            for mut in self.ui.mutations:
                if mut.name in saved_mutations:
                    mut.owned = saved_mutations[mut.name].get('owned', False)
                    mut.active = saved_mutations[mut.name].get('active', False)
            
            # Load Arena
            self.arena_level = save_data.get('arena_level', 1)
            self.boss_max_hp = save_data.get('boss_max_hp', 1000)
            self.boss_hp = save_data.get('boss_hp', self.boss_max_hp)
            
            # Load Tree
            self.prestige_points = save_data.get('prestige_points', 0)
            saved_tree = save_data.get('ascension_tree', {})
            for node in self.ui.tree_nodes:
                if node.id in saved_tree:
                    node.bought = saved_tree[node.id].get('bought', False)

            # Load Village Buildings
            saved_buildings = save_data.get('village_buildings', {})
            for b in self.ui.buildings:
                if b.id in saved_buildings:
                    b.level = saved_buildings[b.id].get('level', 0)
                    
            # Load Premium Meta
            self.aether = save_data.get('aether', 0)
            self.last_save_time = save_data.get('last_save_time', time.time())
            saved_premium_purchases = save_data.get('premium_purchases', {})
            for p in self.ui.premium_items:
                if p.id in saved_premium_purchases:
                    p.purchased = saved_premium_purchases[p.id]
                    
            # ---------------------------------------------------------
            # PREMIUM: OFF-LINE AUTO-MINER PRO
            # Calculate offline time and grant crystals if owned
            # ---------------------------------------------------------
            offline_seconds = time.time() - self.last_save_time
            if offline_seconds > 60:
                is_auto_miner = any(p.id == "auto_miner" and p.purchased for p in self.ui.premium_items)
                if is_auto_miner:
                    # e.g. 1 crystal every 5 minutes off-line
                    offline_crystals = int(offline_seconds / 300)
                    if offline_crystals > 0:
                        self.crystals += offline_crystals
                        print(f"Auto-Miner ran while offline: +{offline_crystals} Crystals!")
        
        # Layers
        self.bg_layers = self._init_layers(3, 15, 12, False)
        self.fg_layers = self._init_layers(1, 5, 200, True)
        self.vignette = self._create_vignette()
    def _init_layers(self, count, density, speed_base, is_fg):
        layers = []
        for i in range(count):
            layer = []
            for _ in range(density):
                layer.append({
                    'pos': [random.randint(0, self.WIDTH), random.randint(0, self.HEIGHT)],
                    'size': (i + 1) * (3 if not is_fg else 20),
                    'speed': (i + 0.5) * speed_base * (0.5 if not is_fg else 1.5),
                    'color': (40 + i*15, 60 + i*20, 50 + i*15) if not is_fg else (20, 30, 25)
                })
            layers.append(layer)
        return layers

    def _create_vignette(self):
        v = pygame.Surface((self.WIDTH, self.HEIGHT), pygame.SRCALPHA)
        for i in range(80):
            alpha = int(i * 3)
            rect = pygame.Rect(0, 0, self.WIDTH, self.HEIGHT).inflate(-i*12, -i*10)
            pygame.draw.rect(v, (0, 0, 0, alpha), rect, width=8)
        return v

    def trigger_ascension(self):
        self.flash_alpha = 255.0
        self.shake_amount = 50
        self.shake_time = 0.8
        name = self.slime.evolve()
        self.audio.play_sound("evolution")
        self.ps.emit((self.WIDTH // 2 - 200), self.HEIGHT // 2, self.slime.color, count=200, speed_mult=3.0)
        self.ps.emit_text((self.WIDTH // 2 - 200), self.HEIGHT // 2 - 100, f"EVOLVED: {name}!", (255, 215, 50))
        
        self.xp = 0
        # The Progression Wall (Freemium Hook)
        if self.slime.stage >= 5:
            self.xp_target = int(self.xp_target * 4.5)
        else:
            self.xp_target = int(self.xp_target * 2.5)

    def ascend(self):
        self.audio.play_sound("ascension_prestige")
        
        # Calculate PP: 1 PP for every 10x gold (log scale)
        earned_pp = 0
        if self.score > 20000: # Threshold for PP
            earned_pp = int(math.log10(self.score / 20000) * 10) + 1
            self.prestige_points += earned_pp
            self.ps.emit_text((self.WIDTH // 2 - 200), 200, f"+{earned_pp} PRESTIGE POINTS!", (200, 100, 255))
            
        self.prestige_mult += 1.0
        self.score = 0
        self.cps = 0
        self.click_power = 1
        self.click_mult = 1
        self.xp = 0
        self.xp_target = 100
        self.combo = 0
        self.total_clicks = 0
        self.crystals = 0 # Reset crystals? Up to design, but usually prestige resets some liquid assets
        
        self.slime.stage = 0
        self.slime.update_stage_attrs()
        self.slime.init_particles()
        
        # Skills & Shop Resets
        for s in self.ui.skills:
            s.level = 1
            s.upgrade_cost = getattr(s, 'base_upgrade_cost', 500)
            s.power = s.base_power
            
        for item in self.ui.items:
            item.owned = 0
            item.cost = item.base_cost
            
        self.ui.trigger_achievement("ascended")
        self.save_game()
        self.flash_alpha = 255

    def spawn_boss(self):
        self.arena_level += 1
        
        # The Arena Wall
        base_hp = 1000 * (1.5 ** (self.arena_level-1))
        if self.arena_level >= 5:
            base_hp *= (2.0 ** (self.arena_level - 4))
        
        self.boss_max_hp = int(base_hp)
        self.boss_hp = self.boss_max_hp
        
        # Soul Companion: Arena (+5s timer)
        bonus_time = 5.0 if any(c.spirit_type == 'arena' for c in self.slime.companions) else 0.0
        self.arena_timer = 30.0 + bonus_time
        # Change boss visual
        cols = [(150, 0, 0), (100, 0, 200), (0, 150, 0), (0, 0, 150)]
        self.ui.enemy_visual.color = random.choice(cols)
        
    def update_arena(self, dt):
        if self.ui.current_tab == "arena":
            self.arena_timer -= dt
            # Idle DPS
            arena_mult = 1.0 + self.get_tree_bonus("arena_dmg")
            self.boss_hp -= self.get_total_cps() * arena_mult * dt
            
            if self.boss_hp <= 0:
                self.audio.play_sound("evolution")
                reward = int(1000 * (1.4 ** self.arena_level))
                self.score += reward
                self.crystals += self.arena_level
                self.ps.emit_text((self.WIDTH // 2 - 200), 200, f"VICTORY! +{reward} GOLD", (255, 215, 0))
                if self.arena_level >= 5:
                    self.ui.trigger_achievement("gladiator")
                self.spawn_boss()
                
            if self.arena_timer <= 0:
                self.ps.emit_text((self.WIDTH // 2 - 200), 200, "FAILED! Timer out.", (255, 50, 50))
                bonus_time = 5.0 if any(c.spirit_type == 'arena' for c in self.slime.companions) else 0.0
                self.arena_timer = 30.0 + bonus_time
                self.boss_hp = self.boss_max_hp # Reset boss

    def activate_skill(self, index):
        skill = self.ui.skills[index]
        if skill.state == 'ready':
            skill.state = 'active'
            skill.timer = skill.duration
            self.ps.emit((self.WIDTH // 2 - 200), self.HEIGHT // 2, skill.color, count=60)
            self.shake_amount = 25
            self.shake_time = 0.4
        
    def get_tree_bonus(self, effect_type):
        bonus = 0.0
        for node in self.ui.tree_nodes:
            if node.bought and node.effect_type == effect_type:
                bonus += node.value
        return bonus

    def get_village_bonus(self, effect_type):
        bonus = 0.0
        for b in self.ui.buildings:
            if b.effect_type == effect_type:
                bonus += b.get_total_bonus()
        return bonus

    def get_total_click_power(self):
        base = self.click_power * self.click_mult * self.active_mult * self.prestige_mult
        tree_bonus = 1.0 + self.get_tree_bonus("click_p")
        village_bonus = 1.0 + self.get_village_bonus("click_p") # Just in case we add it later
        crit_c_village = self.get_village_bonus("crit_c")
        self.crit_chance = 0.05 + self.get_tree_bonus("crit_c") + crit_c_village
        
        # Soul Companion: Physical
        companion_bonus = 1.1 if any(c.spirit_type == 'physical' for c in self.slime.companions) else 1.0
        return base * tree_bonus * companion_bonus * village_bonus

    def get_total_cps(self):
        # Village: Slime Hut adds to BASE cps
        base_bonus = self.get_village_bonus("cps_base")
        base = (self.cps + base_bonus) * self.cps_mult * self.prestige_mult
        tree_bonus = 1.0 + self.get_tree_bonus("cps_p")
        return base * tree_bonus

    def _scale_pos(self, pos):
        """Convert display-window coords → internal 1920×1080 coords."""
        sw, sh = self.screen.get_size()
        sx = pos[0] * self.WIDTH  / sw
        sy = pos[1] * self.HEIGHT / sh
        return (int(sx), int(sy))

    def run(self):
        running = True
        last_save = time.time()
        
        while running:
            dt = self.clock.tick(self.FPS) / 1000.0
            
            # Dynamic Theme Update
            self.ui.update_theme(self)
            self.ps.emit_ambient(self.slime.stage, self.WIDTH, self.HEIGHT, self.slime.color)
            
            # Mouse Trails – scale raw screen pos to internal 1920×1080 space
            m_pos = self._scale_pos(pygame.mouse.get_pos())
            if self.ui.current_tab in ["game", "lab", "tree"]:
                if random.random() < 0.4:
                    self.ps.emit(m_pos[0], m_pos[1], (255, 255, 255), count=1, speed_mult=0.0, life_base=0.4)
                    
            # Golden Event
            if not self.golden_event.active and random.random() < 0.0005: # Rare spawn
                self.golden_event.spawn()
                self.audio.play_sound("ascension_prestige") 
                self.ps.emit_text(self.WIDTH//2, 100, "A GOLDEN ENTITY APPEARED!", (255, 215, 0))
                
            self.golden_event.update(dt)
            if self.golden_event.active:
                if random.random() < 0.5:
                    self.ps.emit(self.golden_event.x, self.golden_event.y, (255, 215, 0), count=1, life_base=0.8)
                    
            if time.time() - last_save > 30:
                self.save_game(); last_save = time.time()

            # Active Skill Effects
            self.active_mult = 1.0
            self.cps_mult = 1.0
            self.gold_mult = 1.0
            
            for s in self.ui.skills:
                if s.state == 'active':
                    if s.name == "Overdrive": self.active_mult *= s.power
                    if s.name == "Pulse": self.cps_mult *= s.power
                    if s.name == "Midas": self.gold_mult *= s.power

            # 1. Input
            for event in pygame.event.get():
                if event.type == pygame.QUIT: running = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        # ESC always toggles the Options menu
                        self.ui.options_open = not self.ui.options_open
                    if event.key == pygame.K_1: self.activate_skill(0)
                    if event.key == pygame.K_2: self.activate_skill(1)
                    if event.key == pygame.K_3: self.activate_skill(2)

                if event.type == pygame.MOUSEMOTION:
                    if self.ui.options_open:
                        if pygame.mouse.get_pressed()[0]:
                            self.ui.handle_options_drag(self._scale_pos(event.pos))

                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                        self.ui.handle_options_release()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        pos = self._scale_pos(event.pos)  # ← always use scaled coords
                        # Gear button (always visible)
                        if self.ui.gear_btn_rect.collidepoint(pos):
                            self.ui.options_open = not self.ui.options_open
                            self.audio.play_sound("click")
                            continue

                        # Options overlay eats ALL clicks when open
                        if self.ui.options_open:
                            action = self.ui.handle_options_click(pos, self, None)
                            self.audio.play_sound("click")
                            if action == 'quit':
                                running = False
                            continue
                        # 0. Handle Golden Event Click (using scaled pos)
                        if self.golden_event.active and self.golden_event.rect.collidepoint(pos):
                            if self.golden_event.click():
                                self.ps.emit(self.golden_event.x, self.golden_event.y, (255, 215, 0), count=60, speed_mult=2.0)
                                self.audio.play_sound("evolution")
                                if random.random() < 0.15:
                                    self.aether += 20
                                    self.ps.emit_text(self.golden_event.x, self.golden_event.y, "LUCKY! +20 AETHER", (255, 100, 255))
                                else:
                                    gold_r = max(100, self.get_total_cps() * 300)
                                    self.score += gold_r
                                    self.ps.emit_text(self.golden_event.x, self.golden_event.y, f"GOLD BOON! +{gold_r:,.0f}", (255, 215, 0))
                                continue

                        # 1. Handle Tabs
                        tab_clicked = False
                        for tid, rect in self.ui.tab_rects.items():
                            if rect.collidepoint(pos):
                                self.ui.current_tab = tid
                                self.audio.play_sound("click")
                                tab_clicked = True
                                break
                        if tab_clicked: continue

                        # 2. Handle UI Buttons
                        if self.ui.shake_toggle_rect.collidepoint(pos):
                            self.shake_enabled = not self.shake_enabled
                            self.audio.play_sound("click")
                        elif self.ui.ach_toggle_rect.collidepoint(pos):
                            self.ui.show_achievements = not self.ui.show_achievements
                            self.audio.play_sound("click")
                        elif self.ui.full_toggle_rect.collidepoint(pos):
                            self.is_fullscreen = not self.is_fullscreen
                            if self.is_fullscreen:
                                self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT), pygame.FULLSCREEN)
                            else:
                                self.screen = pygame.display.set_mode((self.display_w, self.display_h))
                            self.audio.play_sound("click")
                        elif self.ui.ascend_rect and self.ui.ascend_rect.collidepoint(pos):
                            self.ascend()
                        elif self.ui.show_achievements:
                            self.ui.show_achievements = False
                        elif self.ui.current_tab == "lab":
                            action, cost = self.ui.handle_lab_click(pos, self.crystals, self.slime.companions)
                            if action == "buy":
                                self.crystals -= cost
                                self.audio.play_sound("upgrade")
                                self.ps.emit(pos[0], pos[1], (150, 50, 255), count=60)
                            elif action == "toggle":
                                self.audio.play_sound("click")
                        elif self.ui.current_tab == "sanctuary":
                            b, g_cost, c_cost = self.ui.handle_sanctuary_click(pos, self.score, self.crystals)
                            if b:
                                self.score -= g_cost
                                self.crystals -= c_cost
                                self.audio.play_sound("evolution")
                                self.ps.emit(pos[0], pos[1], b.color, count=100)
                        elif self.ui.current_tab == "grotto":
                            if self.ui.handle_grotto_click(pos):
                                dmg = self.get_total_click_power()
                                self.score += dmg
                                self.audio.play_sound("click")
                                self.ps.emit(pos[0], pos[1], (0, 255, 255), count=15)
                                g_chance = 0.1 + self.get_tree_bonus("grotto_chance")
                                if random.random() < g_chance:
                                    self.crystals += 1
                                    self.ps.emit_text(pos[0], pos[1], "+1 💎", (0, 255, 255))
                                    self.audio.play_sound("upgrade")
                        elif self.ui.current_tab == "arena":
                            if self.ui.arena_boss_rect.collidepoint(pos):
                                dmg = self.click_power * self.click_mult
                                self.boss_hp -= dmg
                                self.ui.enemy_visual.hit_flash = 0.1
                                self.shake_amount = 10
                                self.shake_time = 0.1
                                self.audio.play_sound("click")
                                self.ps.emit(pos[0], pos[1], (255, 50, 50), count=10)
                                self.ps.emit_text(pos[0], pos[1], f"-{int(dmg)}", (255, 100, 100))
                        elif self.ui.current_tab == "tree":
                            node, cost = self.ui.handle_tree_click(pos, self.prestige_points)
                            if node:
                                self.prestige_points -= cost
                                node.bought = True
                                self.audio.play_sound("evolution")
                                self.ps.emit(pos[0], pos[1], (200, 100, 255), count=100)
                                self.ps.emit_text(pos[0], pos[1], f"PERK UNLOCKED: {node.name}", (255, 255, 255))
                                self.save_game()
                        elif self.ui.current_tab == "premium":
                            p_item, cost_a = self.ui.handle_premium_click(pos, self.aether)
                            if p_item:
                                if p_item.cost_aether == -1:
                                    self.aether += p_item.value
                                    self.audio.play_sound("evolution")
                                    self.ps.emit(pos[0], pos[1], p_item.color, count=80, speed_mult=1.5)
                                    self.ps.emit_text(pos[0], pos[1], f"+{p_item.value} AETHER", (255, 150, 255))
                                else:
                                    self.aether -= cost_a
                                    if p_item.type == "time_warp":
                                        cps = self.get_total_cps()
                                        gold_gained = cps * 86400 # 24h
                                        self.score += gold_gained
                                        self.audio.play_sound("evolution")
                                        self.ps.emit_text(self.WIDTH//2, self.HEIGHT//2, f"TIME WARPED! +{gold_gained:,.0f} GOLD", (255, 255, 0))
                                    else:
                                        p_item.purchased = True
                                        self.audio.play_sound("upgrade")
                                        self.ps.emit_text(self.WIDTH//2, self.HEIGHT//2, f"{p_item.name} SECURED!", p_item.color)
                                    
                                self.save_game()
                        else:
                            # 3. Try Shop
                            item, cost = self.ui.handle_shop_click(pos, self.score)
                            if item:
                                self.score -= cost
                                self.audio.play_sound("upgrade")
                                self.ps.emit(pos[0], pos[1], (255, 215, 0), count=40)
                                if item.type == 'click': self.click_power += item.value
                                elif item.type == 'auto': self.cps += item.value
                                elif item.type == 'click_mult': self.click_mult *= item.value
                                elif item.type == 'crit_chance': self.crit_chance += item.value
                                elif item.type == 'crit_mult': self.crit_mult += item.value
                            else:
                                # 2. Try Skill Upgrade
                                skill, cost = self.ui.handle_skill_click(pos, self.score)
                                if skill:
                                    self.score -= cost
                                    self.audio.play_sound("upgrade")
                                    self.ps.emit(pos[0], pos[1], skill.color, count=50)
                                    self.ps.emit_text(pos[0], pos[1], "SKILL UP!", skill.color)
                                # 3. Try Slime Click
                                elif self.slime.handle_click(pos):
                                    self.audio.play_sound("click")
                                    self.ps.emit_shockwave(event.pos[0], event.pos[1], self.slime.color)
                                    
                                    self.combo += 1
                                    if self.combo > self.max_combo: self.max_combo = self.combo
                                    self.combo_timer = 1.5 
                                    
                                    # Mutation: Elastic Body (Combo Decay)
                                    for mut in self.ui.mutations:
                                        if mut.active and mut.type == "combo_decay":
                                            self.combo_timer *= (2.0 - mut.value) # value=0.7 -> timer*1.3

                                    is_crit = random.random() < self.crit_chance
                                    bonus_mult = self.crit_mult
                                    
                                    # Mutation: Crystalline Skin (Crit Mult)
                                    cur_bonus: float = float(self.crit_mult)
                                    for mut_c in self.ui.mutations:
                                        if mut_c.active and mut_c.type == "crit_mult":
                                            cur_bonus = float(cur_bonus + float(mut_c.value))

                                    bonus_mult: float = float(cur_bonus if is_crit else 1.0)
                                    
                                    # Mutation: Golden Slime
                                    gold_bonus: float = 1.0
                                    for mut_g in self.ui.mutations:
                                        if mut_g.active and mut_g.type == "golden_chance":
                                            if random.random() < mut_g.value:
                                                gold_bonus = 10.0
                                                self.ps.emit_text(pos[0], pos[1], "GOLDEN!", (255, 215, 0))

                                    combo_mult = 1.0 + (self.combo // 10) * 0.1
                                    
                                    # Mutation: Void Core
                                    stage_bonus = 1.0
                                    if self.slime.stage >= 5: # Void stages
                                        for mut in self.ui.mutations:
                                            if mut.active and mut.type == "stage_dmg":
                                                stage_bonus = mut.value

                                    # Village: Gold Mint bonus
                                    village_gold_mult = 1.0 + self.get_village_bonus("gold_m")
                                    
                                    val = int(self.click_power * self.click_mult * self.active_mult * self.gold_mult * combo_mult * bonus_mult * gold_bonus * stage_bonus * self.prestige_mult * village_gold_mult)
                                    self.score += val
                                    
                                    # Mutation: Explosive Clicks
                                    for mut in self.ui.mutations:
                                        if mut.active and mut.type == "explosive":
                                            self.ps.emit(pos[0], pos[1], self.slime.color, count=15, speed_mult=2.0)
                                            self.score += int(val * 0.1)

                                    # Temporary Crystal Gathering (placeholder)
                                    if random.random() < 0.05:
                                        self.crystals += 1
                                        self.ps.emit_text(pos[0], pos[1] - 40, "+1 💎", (0, 255, 255))
                                    self.score_pulse = 1.0
                                    self.total_clicks += 1
                                    
                                    # Village: Academy +XP Gain
                                    xp_bonus = 1.0 + self.get_village_bonus("xp_gain")
                                    self.xp += 1.0 * xp_bonus
                                    
                                    if self.xp >= self.xp_target:
                                        self.trigger_ascension()
                                    
                                    if is_crit:
                                        self.flash_alpha = 100.0
                                        self.chromatic_aberration = 10.0
                                        self.ps.emit_critical(pos[0], pos[1], (255, 215, 0))
                                        self.ps.emit_text(pos[0], pos[1], f"CRIT! +{int(val)}", (255, 215, 0))
                                        if self.shake_enabled:
                                            self.shake_amount = 35
                                            self.shake_time = 0.4
                                    else:
                                        if self.slime.stage == 4:
                                            self.ps.emit_flare(pos[0], pos[1], (255, 150, 50))
                                        elif self.slime.stage >= 5:
                                            self.ps.emit_void(pos[0], pos[1], (180, 50, 255))
                                        
                                        self.ps.emit(pos[0], pos[1], self.slime.color, count=20)
                                        self.ps.emit_text(pos[0], pos[1], f"+{int(val)}", self.slime.color)
                                        if self.shake_enabled:
                                            self.shake_amount = 18
                                            self.shake_time = 0.2

            # Achievement Checks
            if self.total_clicks >= 100: self.ui.trigger_achievement("first_clicks")
            if self.slime.stage >= 2: self.ui.trigger_achievement("master_slime")
            if self.score >= 10000: self.ui.trigger_achievement("wealthy")
            if self.combo >= 50: self.ui.trigger_achievement("combo_king")
            
            # 2. Update
            self.score += self.get_total_cps() * dt
            self.slime.update(dt)
            self.ps.update(dt)
            
            if self.combo_timer > 0:
                self.combo_timer -= dt
                if self.combo_timer <= 0:
                    self.combo = 0
                
            for layers_list in [self.bg_layers, self.fg_layers]:
                for layer in layers_list:
                    for obj in layer:
                        p = obj['pos']
                        if isinstance(p, list):
                            p[1] -= obj['speed'] * dt
                            if p[1] < -120: p[1] = float(self.HEIGHT + 300)
                    
            if self.shake_time > 0: self.shake_time -= dt
            else: self.shake_amount = 0.0
            
            # Arena Logic
            self.update_arena(dt)
            if self.ui.enemy_visual.hit_flash > 0:
                self.ui.enemy_visual.hit_flash -= dt

            # Crystal Idle Mining
            mining_rate = 30.0 # seconds per crystal base
            if self.ui.current_tab == "grotto":
                mining_rate = 15.0 # faster when focused
            
            # Soul Companion: Liquid
            if any(c.spirit_type == 'liquid' for c in self.slime.companions):
                mining_rate *= 0.8
            
            self.crystal_timer += dt
            if self.crystal_timer >= mining_rate:
                self.crystals += 1
                self.crystal_timer = 0
                if self.ui.current_tab == "grotto":
                    self.ps.emit_text((self.WIDTH // 2 - 200), 400, "+1 💎 (IDLE)", (0, 255, 255))

            self.score_pulse = max(0.0, self.score_pulse - 8.0 * dt)
            self.flash_alpha = max(0.0, self.flash_alpha - 500.0 * dt)
            self.chromatic_aberration = max(0.0, self.chromatic_aberration - 20.0 * dt)
            
            # Sync Companions & Theme
            self.slime.active_mutations = [m.type for m in self.ui.mutations if m.active]
            self._sync_companions()

            # 3. Draw – everything goes to render_surf (1920x1080), scaled to display at flip
            rs = self.render_surf
            rs.fill(tuple(map(int, self.bg_color)))
            for layer_idx, layer in enumerate(self.bg_layers):
                for obj in layer:
                    p = obj.get('pos')
                    c = obj.get('color')
                    s_val = obj.get('size')
                    if isinstance(p, (list, tuple)) and isinstance(c, (list, tuple)) and isinstance(s_val, (int, float)):
                        px, py = int(p[0]), int(p[1])
                        pygame.draw.circle(rs, tuple(map(int, c)), (px, py), int(s_val))
            
            ox = random.randint(-int(self.shake_amount), int(self.shake_amount)) if self.shake_amount > 0 else 0
            oy = random.randint(-int(self.shake_amount), int(self.shake_amount)) if self.shake_amount > 0 else 0
            
            view = pygame.Surface((self.WIDTH, self.HEIGHT), pygame.SRCALPHA)
            is_cosmic = any(p.id == 'skin_cosmic' and p.purchased for p in self.ui.premium_items)
            self.slime.draw(view, is_cosmic=is_cosmic)
            self.ps.draw(view, self.ui.item_font)
            
            if self.chromatic_aberration > 1.0:
                self._draw_chromatic_aberration(view)
                
            rs.blit(view, (ox, oy))
            
            for layer_idx, layer in enumerate(self.fg_layers):
                for obj in layer:
                    p = obj.get('pos')
                    c = obj.get('color')
                    s_val = obj.get('size')
                    if isinstance(p, (list, tuple)) and isinstance(c, (list, tuple)) and isinstance(s_val, (int, float)):
                        px, py = int(p[0]), int(p[1])
                        sz = int(s_val)
                        surf = pygame.Surface((sz*2, sz*5), pygame.SRCALPHA)
                        pygame.draw.ellipse(surf, (int(c[0]), int(c[1]), int(c[2]), 60), (0, 0, sz, sz*4))
                        rs.blit(surf, (px, py))
            
            rs.blit(self.vignette, (0, 0))
            if self.flash_alpha > 0:
                f = pygame.Surface((self.WIDTH, self.HEIGHT)); f.fill((255,255,255)); f.set_alpha(int(self.flash_alpha))
                rs.blit(f, (0,0))
            
            self.ui.mouse_pos = self._scale_pos(pygame.mouse.get_pos())
            self.ui.draw(rs, self)

            # Scale render_surf → actual display window
            pygame.transform.smoothscale(rs, self.screen.get_size(), self.screen)
            pygame.display.flip()
            
        self.save_game(); pygame.quit(); sys.exit()


    def save_game(self):
        data = {
            'score': self.score,
            'total_clicks': self.total_clicks,
            'click_power': self.click_power,
            'cps': self.cps,
            'xp': self.xp,
            'xp_target': self.xp_target,
            'prestige_mult': self.prestige_mult,
            'shake_enabled': self.shake_enabled,
            'crit_chance': self.crit_chance,
            'crit_mult': self.crit_mult,
            'achievements': {k: v.earned for k, v in self.ui.achievements.items()},
            'skills': {s.name: {'level': s.level, 'upgrade_cost': s.upgrade_cost, 'power': s.power} for s in self.ui.skills},
            'shop_items': {item.name: {'owned': item.owned, 'cost': item.cost} for item in self.ui.items},
            'crystals': self.crystals,
            'mutations': {m.name: {'owned': m.owned, 'active': m.active} for m in self.ui.mutations},
            'arena_level': self.arena_level,
            'boss_max_hp': self.boss_max_hp,
            'boss_hp': self.boss_hp,
            'prestige_points': self.prestige_points,
            'ascension_tree': {n.id: {'bought': n.bought} for n in self.ui.tree_nodes},
            'village_buildings': {b.id: {'level': b.level} for b in self.ui.buildings},
            'aether': self.aether,
            'last_save_time': time.time(),
            'start_time': self.start_time,
            'max_combo': self.max_combo,
            'premium_purchases': {p.id: p.purchased for p in self.ui.premium_items}
        }
        self.save_manager.save(data)

    def _update_theme(self, dt):
        target_color = self.slime.color
        # Background color shift
        target_bg = [max(2, c // 12) for c in target_color]
        for i in range(3):
            self.bg_color[i] += (target_bg[i] - self.bg_color[i]) * dt

        # World Evolution Logic
        for layer_idx, layer in enumerate(self.bg_layers):
            for obj in layer:
                # Smooth color transition
                c_list = list(obj['color'])
                for i in range(3):
                    c_list[i] = int(c_list[i] + (target_color[i] * (0.15 + layer_idx * 0.1) - c_list[i]) * dt)
                obj['color'] = tuple(c_list)
                
                # Dynamic shape & environment behavior based on Slime Stage
                if self.slime.stage == 4: # Inferno - erratic movements (Magma)
                    obj['pos'][0] += math.sin(time.time() * 5 + obj['pos'][1]) * 2
                elif self.slime.stage == 5: # Void - slow warping (Abyssal)
                    obj['size'] = (layer_idx + 1) * 3 * (1.0 + math.sin(time.time() * 2) * 0.2)
                elif self.slime.stage >= 6: # Divine - rising particles (Celestial)
                    # Smooth rising movement
                    p_y = float(obj['pos'][1])
                    p_y -= 20.0 * dt
                    if p_y < -20: p_y = float(self.HEIGHT + 20)
                    obj['pos'][1] = p_y

    def _sync_companions(self):
        # Companion types: physical (Branch 1), liquid (Branch 2), crystal (Branch 3), arena (Branch 4)
        active_ids = [n.id for n in self.ui.tree_nodes if n.bought]
        
        needed = []
        if any(id.startswith("phys") for id in active_ids): needed.append(('physical', (255, 100, 100)))
        if any(id.startswith("liq") for id in active_ids): needed.append(('liquid', (100, 255, 255)))
        if any(id.startswith("crys") for id in active_ids): needed.append(('crystal', (150, 255, 150)))
        if any(id.startswith("aren") for id in active_ids): needed.append(('arena', (255, 215, 0)))
        
        # Add missing
        from slime import SoulCompanion
        current_types = [c.spirit_type for c in self.slime.companions]
        for s_type, s_col in needed:
            if s_type not in current_types:
                self.slime.companions.append(SoulCompanion(self.slime, len(self.slime.companions), s_col, s_type))

    def _draw_chromatic_aberration(self, surface):
        shift = int(self.chromatic_aberration)
        r_surf = surface.copy()
        b_surf = surface.copy()
        
        # Simple R/B shift (very basic but effective for game juice)
        self.screen.blit(r_surf, (shift, 0), special_flags=pygame.BLEND_ADD)
        self.screen.blit(b_surf, (-shift, 0), special_flags=pygame.BLEND_ADD)

if __name__ == "__main__":
    Game().run()
