import pygame
import math
import random
import time

class SoulCompanion:
    def __init__(self, owner, index, color, spirit_type):
        self.owner = owner
        self.index = index
        self.color = color
        self.spirit_type = spirit_type # 'physical', 'liquid', 'crystal', 'arena'
        
        # Orbit properties
        self.angle = (index / 4.0) * math.pi * 2
        self.dist = random.uniform(80, 120)
        self.speed = random.uniform(1.5, 2.5)
        self.pos = pygame.Vector2(0, 0)
        
        # Visuals
        self.size = random.uniform(8, 14)
        self.trail = []
        self.max_trail = 12
        
    def update(self, dt, center):
        self.angle += self.speed * dt
        self.dist = self.owner.radius * 1.5 + math.sin(time.time() * 2 + self.index) * 10
        
        target_pos = center + pygame.Vector2(math.cos(self.angle) * self.dist, math.sin(self.angle) * self.dist)
        self.pos += (target_pos - self.pos) * 5 * dt
        
        # Trail
        self.trail.insert(0, (self.pos.x, self.pos.y))
        if len(self.trail) > self.max_trail:
            self.trail.pop()
            
    def draw(self, screen):
        # Draw Trail
        for i, p in enumerate(self.trail):
            alpha = int(200 * (1.0 - i/self.max_trail))
            sz = int(self.size * (1.0 - i/self.max_trail))
            if sz < 1: sz = 1
            pygame.draw.circle(screen, (*self.color, alpha), (int(p[0]), int(p[1])), sz)
            
        # Draw Core
        pygame.draw.circle(screen, (255, 255, 255, 200), (int(self.pos.x), int(self.pos.y)), int(self.size * 0.6))
        pygame.draw.circle(screen, self.color, (int(self.pos.x), int(self.pos.y)), int(self.size), 2)

class Slime:
    def __init__(self, x, y, radius):
        self.base_x = x
        self.base_y = y
        self.radius = radius
        
        # Evolution Stages
        self.stage = 0
        self.stages = [
            { # Stage 0: Pure (Rimuru Blue)
                'body': (140, 220, 255), 'core': (80, 160, 220), 'glow': (200, 240, 255),
                'p_range': 32, 'wobble_v': 2.5, 'pressure': 1.0, 'name': "Pure Slime"
            },
            { # Stage 1: Radiant (Teal)
                'body': (100, 255, 200), 'core': (40, 180, 150), 'glow': (150, 255, 230),
                'p_range': 40, 'wobble_v': 3.5, 'pressure': 1.2, 'name': "Radiant Slime"
            },
            { # Stage 2: Sage (Gold/Emerald)
                'body': (150, 255, 100), 'core': (200, 180, 50), 'glow': (230, 255, 150),
                'p_range': 48, 'wobble_v': 5.0, 'pressure': 1.5, 'name': "Sage Slime"
            },
            { # Stage 3: Astral (Spectral)
                'body': (255, 255, 255), 'core': (180, 130, 255), 'glow': (220, 200, 255),
                'p_range': 64, 'wobble_v': 1.5, 'pressure': 0.8, 'name': "Astral Slime"
            },
            { # Stage 4: Inferno (Magma)
                'body': (255, 80, 20), 'core': (150, 0, 0), 'glow': (255, 200, 50),
                'p_range': 80, 'wobble_v': 8.0, 'pressure': 2.0, 'name': "Inferno Slime"
            },
            { # Stage 5: Void (Reality Warping)
                'body': (20, 0, 40), 'core': (100, 0, 255), 'glow': (150, 50, 255),
                'p_range': 100, 'wobble_v': 0.5, 'pressure': 0.2, 'name': "Void Slime"
            },
            { # Stage 6: Divine (Transcendent)
                'body': (255, 250, 230), 'core': (255, 215, 0), 'glow': (255, 255, 255),
                'p_range': 120, 'wobble_v': 1.2, 'pressure': 1.0, 'name': "Divine Slime"
            }
        ]
        
        self.stage = 0
        self.pressure = 1.0
        self.wobble_v = 2.5
        self.body_color = (140, 220, 255)
        self.core_color = (80, 160, 220)
        self.glow_color = (200, 240, 255)
        self.num_particles = 32
        
        self.update_stage_attrs()
        
        # Physics Engine
        self.num_particles = int(self.stages[self.stage]['p_range']) # type: ignore
        self.particles = []
        self.old_particles = []
        self.init_particles()
            
        self.friction = 0.98
        self.gravity = 0.15
        
        # Internal Matter
        self.bubbles = []
        for _ in range(12):
            self.bubbles.append({
                'pos': pygame.Vector2(random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5)),
                'size': random.uniform(2, 5),
                'speed': random.uniform(0.5, 2.0),
                'offset': random.uniform(0, 10)
            })
            
        # Expressive Eyes
        self.blink_timer = random.uniform(2, 5)
        self.is_blinking = False
        self.blink_duration = 0.1
        self.pupil_dilation = 1.0
        
        # Rendering
        self.surf_size = int(radius * 3)
        self.temp_surf = pygame.Surface((self.surf_size, self.surf_size), pygame.SRCALPHA)
        self.wobble_timer = 0
        self.active_mutations = [] # List of strings from current active mutations
        self.companions = []
        
    def init_particles(self):
        self.particles = []
        self.old_particles = []
        for i in range(self.num_particles):
            angle = (i / self.num_particles) * math.pi * 2
            px = self.base_x + math.cos(angle) * self.radius
            py = self.base_y + math.sin(angle) * self.radius
            self.particles.append(pygame.Vector2(px, py))
            self.old_particles.append(pygame.Vector2(px, py))

    def update_stage_attrs(self):
        s_idx = min(self.stage, len(self.stages)-1)
        # Use explicit casting to satisfy Pyre's ambiguity check
        self.body_color = self.stages[s_idx]['body'] # type: ignore
        self.core_color = self.stages[s_idx]['core'] # type: ignore
        self.glow_color = self.stages[s_idx]['glow'] # type: ignore
        self.pressure = float(self.stages[s_idx]['pressure']) # type: ignore
        self.wobble_v = float(self.stages[s_idx]['wobble_v']) # type: ignore
        self.num_particles = int(self.stages[s_idx]['p_range']) # type: ignore

    def evolve(self):
        old_num = self.num_particles
        self.stage += 1
        self.update_stage_attrs()
        
        if self.num_particles != old_num:
            self.init_particles()
        return self.stages[min(self.stage, len(self.stages)-1)]['name']

    def handle_click(self, pos):
        center = self.get_center()
        dist = center.distance_to(pygame.Vector2(pos))
        if dist < self.radius * 1.3:
            self.pupil_dilation = 1.8 # Surprised!
            for p in self.particles:
                dir = (p - pygame.Vector2(pos)).normalize()
                force = 25 if self.stage < 3 else 40
                p += dir * force
            return True
        return False
        
    def get_center(self):
        if not self.particles:
            return pygame.Vector2(self.base_x, self.base_y)
        avg = pygame.Vector2(0, 0)
        for p in self.particles:
            avg += p
        return avg / len(self.particles)

    def update(self, dt):
        self.wobble_timer += dt * self.wobble_v
        center = self.get_center()
        
        # Update Companions
        for c in self.companions:
            c.update(dt, center)
        
        # Eye Logic
        self.blink_timer -= dt
        if self.blink_timer <= 0:
            self.is_blinking = True
            if self.blink_timer <= -self.blink_duration:
                self.is_blinking = False
                self.blink_timer = random.uniform(2, 6)
        
        self.pupil_dilation += (1.0 - self.pupil_dilation) * 5 * dt
        
        # Verlet Physics
        for i, p in enumerate(self.particles):
            vel = (p - self.old_particles[i]) * self.friction
            self.old_particles[i] = pygame.Vector2(p)
            p += vel
            p.y += self.gravity
            self.particles[i] = p
            
        # Constraints
        n = len(self.particles)
        if n < 3: return # Safety
        target_dist = (2 * math.pi * self.radius) / n
        center = self.get_center()
        
        for _ in range(4):
            for i in range(n):
                i_next = (i + 1) % n
                p1 = self.particles[i]
                p2 = self.particles[i_next]
                diff = p1 - p2
                dist = diff.length()
                if dist == 0: continue
                error = (target_dist - dist) / dist
                self.particles[i] += diff * error * 0.5
                self.particles[i_next] -= diff * error * 0.5
                
            # Pressure
            current_area = 0
            for i in range(n):
                i_next = int((i + 1) % n)
                p1 = self.particles[i] - center
                p2 = self.particles[i_next] - center
                current_area += (p1.x * p2.y - p2.x * p1.y)
            current_area = abs(current_area) * 0.5
            target_area = math.pi * (self.radius ** 2)
            p_force = (target_area - current_area) * 0.00012 * self.pressure
            for p in self.particles:
                p += (p - center).normalize() * p_force

            # Return leashing
            pull = (pygame.Vector2(self.base_x, self.base_y) - center) * 0.05
            for p in self.particles: p += pull

    def draw(self, screen, is_cosmic=False):
        center = self.get_center()
        self.temp_surf.fill((0, 0, 0, 0))
        
        glow_c = (150, 50, 255) if is_cosmic else self.glow_color
        body_c = (20, 10, 40) if is_cosmic else self.body_color
        core_c = (255, 255, 255) if is_cosmic else self.core_color
        
        local_points = []
        for p in self.particles:
            local_points.append((p.x - center.x + self.surf_size//2, p.y - center.y + self.surf_size//2))
            
        # 1. Glow Base
        pygame.draw.polygon(self.temp_surf, (*glow_c, 70), local_points)
        for lp in local_points:
            pygame.draw.circle(self.temp_surf, (*glow_c, 50), (int(lp[0]), int(lp[1])), 30)

        # 2. Main Body
        pygame.draw.polygon(self.temp_surf, (*body_c, 210), local_points)
        for lp in local_points:
            pygame.draw.circle(self.temp_surf, (*body_c, 200), (int(lp[0]), int(lp[1])), 18)
            
            # Cosmic Stars inside
            if is_cosmic and random.random() < 0.1:
                pygame.draw.circle(self.temp_surf, (255, 250, 200, 200), (int(lp[0] + random.uniform(-10, 10)), int(lp[1] + random.uniform(-10, 10))), random.randint(1, 3))


        # 3. INTERNAL MATTER (Bubbles)
        for b in self.bubbles:
            # Bubbles drift upwards and wobble
            drift_y = math.sin(time.time() * b['speed'] + b['offset']) * 10
            bx = self.surf_size//2 + b['pos'].x * self.radius * 0.8
            by = self.surf_size//2 + b['pos'].y * self.radius * 0.8 + drift_y
            pygame.draw.circle(self.temp_surf, (255, 255, 255, 40), (int(bx), int(by)), int(b['size']))

        # 4. Expressive Eyes
        eye_y_off = -self.radius * 0.18
        eye_x_off = self.radius * 0.28
        eye_base_r = self.radius * 0.12
        
        # Blinking effect reduces height
        eye_h = 1.0 if not self.is_blinking else 0.1
        
        for side in [-1, 1]:
            ex = self.surf_size//2 + side * eye_x_off
            ey = self.surf_size//2 + eye_y_off
            
            # Eye Sclera (White)
            rect = pygame.Rect(ex - eye_base_r, ey - eye_base_r*eye_h, eye_base_r*2, eye_base_r*2*eye_h)
            pygame.draw.ellipse(self.temp_surf, (255, 255, 255, 230), rect)
            
            if not self.is_blinking:
                # Pupil
                pupil_r = eye_base_r * 0.5 * self.pupil_dilation
                pygame.draw.circle(self.temp_surf, (*core_c, 255), (int(ex), int(ey)), int(pupil_r))
                # Shine
                pygame.draw.circle(self.temp_surf, (255, 255, 255, 200), (int(ex - 4), int(ey - 4)), 3)

        # Final Render Blur/Threshold
        blur = pygame.transform.smoothscale(self.temp_surf, (self.surf_size // 2, self.surf_size // 2))
        final = pygame.transform.smoothscale(blur, (self.surf_size, self.surf_size))
        
        if self.stage == 6:
            self.draw_godrays(screen)
            
        # 5. Visual Mutation Perks
        for mut_type in self.active_mutations:
            if mut_type == "explosive":
                # Occasional spark particles inside slime
                if random.random() < 0.1:
                    bx = center.x + random.uniform(-self.radius, self.radius) * 0.5
                    by = center.y + random.uniform(-self.radius, self.radius) * 0.5
                    pygame.draw.circle(screen, (255, 150, 50), (int(bx), int(by)), 2)
            elif mut_type == "golden_chance":
                # Golden aura
                pygame.draw.circle(screen, (255, 215, 0, 40), (int(center.x), int(center.y)), int(self.radius * 1.4), width=3)
            elif mut_type == "crit_mult":
                # Crystalline highlights
                for i in range(3):
                    ang = time.time() * 2 + i * 2.1
                    px = center.x + math.cos(ang) * self.radius * 0.9
                    py = center.y + math.sin(ang) * self.radius * 0.9
                    pygame.draw.circle(screen, (255, 255, 255, 180), (int(px), int(py)), 3)

        screen.blit(final, (center.x - self.surf_size//2, center.y - self.surf_size//2))
        
        # 6. Draw Companions
        for c in self.companions:
            c.draw(screen)

    def draw_godrays(self, screen):
        center = self.get_center()
        num_rays = 8
        for i in range(num_rays):
            angle = (i / num_rays) * math.pi * 2 + time.time() * 0.2
            length = self.radius * 3.5
            
            # Simple triangle ray
            p1 = center
            p2 = center + pygame.Vector2(math.cos(angle - 0.15), math.sin(angle - 0.15)) * length
            p3 = center + pygame.Vector2(math.cos(angle + 0.15), math.sin(angle + 0.15)) * length
            
            # Draw on a temp surface for transparency
            ray_surf = pygame.Surface((int(self.radius * 8), int(self.radius * 8)), pygame.SRCALPHA)
            local_center = pygame.Vector2(self.radius * 4, self.radius * 4)
            local_pts = [
                local_center,
                local_center + (p2 - p1),
                local_center + (p3 - p1)
            ]
            alpha = int(30 + math.sin(time.time() * 2 + i) * 20)
            pygame.draw.polygon(ray_surf, (255, 255, 200, alpha), local_pts)
            screen.blit(ray_surf, (center.x - self.radius * 4, center.y - self.radius * 4))

    @property
    def color(self):
        return self.body_color
