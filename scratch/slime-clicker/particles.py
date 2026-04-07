import pygame
import random
import math
import time

class Particle:
    def __init__(self, x, y, color, speed_mult=1.0, life_base=1.0):
        self.x = x
        self.y = y
        self.color = color
        self.vx = random.uniform(-6, 6) * speed_mult
        self.vy = random.uniform(-12, -2) * speed_mult
        self.lifetime = life_base
        self.size = float(random.randint(5, 12))
        self.is_splat = random.random() > 0.7 # Some particles are bigger splats
        
    def update(self, dt):
        self.x += self.vx
        self.y += self.vy
        self.vy += 30 * dt # Gravity
        self.vx *= 0.98 # Air friction
        self.lifetime -= dt
        # Size decreases but splats stay larger longer
        self.size = max(0.0, self.size - (8.0 if not self.is_splat else 4.0) * dt)
        
    def draw(self, screen):
        alpha = int(self.lifetime * 255)
        if alpha > 0:
            sz = int(self.size)
            s = pygame.Surface((sz*3, sz*3), pygame.SRCALPHA)
            if self.is_splat:
                # Elongated drop shape
                rect = pygame.Rect(0, 0, self.size, self.size*2)
                pygame.draw.ellipse(s, (*self.color, alpha), rect)
            else:
                pygame.draw.circle(s, (*self.color, alpha), (self.size, self.size), self.size)
            screen.blit(s, (self.x - self.size, self.y - self.size))

class Shockwave:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.radius = 10
        self.max_radius = 150
        self.lifetime = 0.5
        self.thickness = 5

    def update(self, dt):
        self.radius += (self.max_radius - self.radius) * 10 * dt
        self.lifetime -= dt
        self.thickness = max(1, int(5 * (self.lifetime / 0.5)))

    def draw(self, screen):
        alpha = int((self.lifetime / 0.5) * 150)
        if alpha <= 0: return
        r = int(self.radius)
        if r < 1: r = 1
        s = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.color, alpha), (r, r), r, self.thickness)
        screen.blit(s, (self.x - r, self.y - r))

class ParticleSystem:
    def __init__(self):
        self.particles = []
        self.max_particles = 400
        self.shockwaves = []
        self.floating_texts = []
        
    def emit(self, x, y, color, count=15, speed_mult=1.0, life_base=1.0):
        if len(self.particles) > self.max_particles: return
        for _ in range(count):
            self.particles.append(Particle(x, y, color, speed_mult, life_base))

    def emit_shockwave(self, x, y, color):
        self.shockwaves.append(Shockwave(x, y, color))

    def emit_critical(self, x, y, color, count=10):
        for _ in range(count):
            self.particles.append(CriticalParticle(x, y, color))

    def emit_flare(self, x, y, color, count=5):
        for _ in range(count):
            self.particles.append(FlareParticle(x, y, color))

    def emit_text(self, x, y, text, color):
        self.floating_texts.append(FloatingText(x, y, text, color))

    def emit_void(self, x, y, color, count=5):
        if len(self.particles) > self.max_particles: return
        for _ in range(count):
            self.particles.append(VoidParticle(x, y, color))
            
    def emit_ambient(self, stage, width, height, color):
        if len(self.particles) > self.max_particles: return
        # Emit stage-specific ambient effects
        if stage == 0: # Pure: Bubbles
            if random.random() < 0.05:
                self.particles.append(AmbientParticle(random.randint(0, width), height + 10, color, 'bubble'))
        elif stage == 1: # Radiant: Pulse motes
            if random.random() < 0.08:
                self.particles.append(AmbientParticle(random.randint(0, width), random.randint(0, height), color, 'mote'))
        elif stage == 2: # Sage: Nature leaves/wisps
            if random.random() < 0.1:
                self.particles.append(AmbientParticle(random.randint(0, width), -10, color, 'leaf'))
        elif stage == 3: # Astral: Spectral wisps
            if random.random() < 0.12:
                self.particles.append(AmbientParticle(random.randint(0, width), random.randint(0, height), color, 'wisp'))
        elif stage == 4: # Inferno: Embers
            self.particles.append(AmbientParticle(random.randint(0, width), height + 20, color, 'ember'))
        elif stage == 5: # Void: Glitch shards
            self.particles.append(AmbientParticle(random.randint(0, width), random.randint(0, height), color, 'shard'))
        elif stage >= 6: # Divine: Golden motes & Rays
            self.particles.append(AmbientParticle(random.randint(0, width), random.randint(0, height), color, 'mote'))
            if random.random() < 0.02:
                self.particles.append(DivineRay(random.randint(0, width), height, color))
            
    def update(self, dt):
        # Iterate over a copy of the list to avoid modification issues
        for p in list(self.particles):
            p.update(dt)
            if p.lifetime <= 0:
                self.particles.remove(p)
        for s in list(self.shockwaves):
            s.update(dt)
            if s.lifetime <= 0:
                self.shockwaves.remove(s)
        for ft in list(self.floating_texts):
            ft.update(dt)
            if ft.lifetime <= 0:
                self.floating_texts.remove(ft)
                
    def draw(self, screen, font):
        for s in self.shockwaves:
            s.draw(screen)
        for p in self.particles:
            p.draw(screen)
        for ft in self.floating_texts:
            ft.draw(screen, font)

class FloatingText:
    def __init__(self, x, y, text, color):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.lifetime = 1.0
        self.vel_y = -60

    def update(self, dt):
        self.y += self.vel_y * dt
        self.lifetime -= dt

    def draw(self, screen, font):
        alpha = int(self.lifetime * 255)
        if alpha <= 0: return
        surf = font.render(self.text, True, self.color)
        surf.set_alpha(alpha)
        screen.blit(surf, (self.x - surf.get_width()//2, self.y))

class CriticalParticle(Particle):
    def __init__(self, x, y, color):
        super().__init__(x, y, color, speed_mult=2.5)
        self.size = float(random.randint(15, 25))
        self.angle = random.uniform(0, math.pi * 2)
        self.rot_speed = random.uniform(-5, 5)

    def update(self, dt):
        super().update(dt)
        self.angle += self.rot_speed * dt
        self.size *= 0.95

    def draw(self, screen):
        alpha = int(self.lifetime * 255)
        if alpha > 0:
            # Draw a star shape
            pts = []
            sz = int(self.size)
            for i in range(10):
                r = sz if i % 2 == 0 else sz // 2
                a = self.angle + i * (math.pi * 2 / 10)
                pts.append((self.x + math.cos(a) * r, self.y + math.sin(a) * r))
            pygame.draw.polygon(screen, (*self.color, alpha), pts)
            pygame.draw.polygon(screen, (255, 255, 255, alpha), pts, width=2)

class FlareParticle(Particle):
    def __init__(self, x, y, color):
        super().__init__(x, y, color, speed_mult=1.5)
        self.size = float(random.randint(3, 8))
        self.vy = random.uniform(-20, -10) # Rapidly rise
        self.vx *= 0.2

    def draw(self, screen):
        alpha = int(self.lifetime * 200)
        if alpha > 0:
            # Diamond shape
            pts = [(self.x, self.y - self.size), (self.x + self.size//2, self.y), 
                   (self.x, self.y + self.size), (self.x - self.size//2, self.y)]
            pygame.draw.polygon(screen, (*self.color, alpha), pts)

class VoidParticle(Particle):
    def __init__(self, x, y, color):
        super().__init__(x, y, color, speed_mult=0.5)
        self.size = float(random.randint(10, 20))
        self.target_x = x + random.uniform(-50, 50)
        self.target_y = y + random.uniform(-50, 50)

    def update(self, dt):
        self.x += (self.target_x - self.x) * 2 * dt
        self.y += (self.target_y - self.y) * 2 * dt
        self.lifetime -= dt
        self.size *= 0.98

    def draw(self, screen):
        alpha = int(self.lifetime * 255)
        if alpha > 0:
            # Rectangular glitch
            r = pygame.Rect(self.x, self.y, self.size, self.size//4)
            pygame.draw.rect(screen, (*self.color, alpha), r)

class AmbientParticle(Particle):
    def __init__(self, x, y, color, type='ember'):
        super().__init__(x, y, color, speed_mult=0.1)
        self.type = type
        self.lifetime = random.uniform(2.0, 4.0)
        self.size = float(random.randint(2, 6))
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, -3) if type == 'ember' else random.uniform(-0.5, 0.5)
        self.angle = random.uniform(0, 360)

    def update(self, dt):
        self.x += self.vx
        self.y += self.vy
        self.lifetime -= dt
        if self.type == 'ember':
            self.vx += math.sin(time.time() * 2) * 0.1
        self.angle += 50 * dt

    def draw(self, screen):
        alpha = int(min(1.0, self.lifetime) * 200)
        if alpha <= 0: return
        
        draw_size = int(self.size)
        if self.type == 'ember':
            s = pygame.Surface((draw_size*2, draw_size*2), pygame.SRCALPHA)
            pygame.draw.circle(s, (*self.color, alpha), (draw_size, draw_size), draw_size)
            screen.blit(s, (self.x, self.y))
        elif self.type == 'bubble':
            pygame.draw.circle(screen, (*self.color, alpha), (int(self.x), int(self.y)), draw_size, 1)
        elif self.type == 'leaf':
            pygame.draw.ellipse(screen, (*self.color, alpha), (self.x, self.y, draw_size*2, draw_size))
        elif self.type == 'wisp':
            pygame.draw.circle(screen, (*self.color, alpha // 2), (int(self.x), int(self.y)), draw_size * 2)
            pygame.draw.circle(screen, (255, 255, 255, alpha), (int(self.x), int(self.y)), draw_size)
        elif self.type == 'shard':
            # Rotating rectangle
            s = pygame.Surface((draw_size*3, draw_size*3), pygame.SRCALPHA)
            rect = pygame.Rect(0, 0, draw_size*2, draw_size//2)
            pygame.draw.rect(s, (*self.color, alpha), rect)
            rotated = pygame.transform.rotate(s, self.angle)
            screen.blit(rotated, (self.x, self.y))
        else: # Mote
            s = pygame.Surface((10, 10), pygame.SRCALPHA)
            pygame.draw.circle(s, (255, 255, 255, alpha // 2), (5, 5), 5)
            screen.blit(s, (self.x, self.y))

class DivineRay(Particle):
    def __init__(self, x, ground_y, color):
        super().__init__(x, ground_y, color, speed_mult=0.0)
        self.x = x
        self.y = ground_y
        self.width = float(random.randint(20, 60))
        self.lifetime = 2.0
        self.max_lifetime = 2.0

    def update(self, dt):
        self.lifetime -= dt

    def draw(self, screen):
        alpha = int((self.lifetime / self.max_lifetime) * 60)
        if alpha <= 0: return
        
        # Draw a tall vertical gradient ray
        ray_h = 600
        s = pygame.Surface((self.width, ray_h), pygame.SRCALPHA)
        for i in range(ray_h):
            row_alpha = int(alpha * (1.0 - i/ray_h))
            pygame.draw.line(s, (*self.color, row_alpha), (0, i), (self.width, i))
        screen.blit(s, (self.x - self.width//2, 0))
