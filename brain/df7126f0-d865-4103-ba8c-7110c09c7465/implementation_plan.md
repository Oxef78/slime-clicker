# Mutation Lab & Slime Arena Expansion Plan

The goal is to expand Slime Clicker with a high-stakes combat layer (**Slime Arena**) and finalize the visual/mechanical ecosystem of the **Mutation Lab** and **Crystal Grotto**.

## User Review Required

> [!IMPORTANT]
> The **Slime Arena** will transition the game from pure clicking to a "time-attack" boss system. Clicks will deal direct damage, and CPS will deal damage over time.

## Proposed Changes

- [x] Phase 1-4: Core Systems & Grotto
- [x] Phase 5: Slime Arena (Combat)
- [x] Phase 6: Ascension Tree (Prestige)
- [x] Phase 7: Final Polish & Adaptive UI
- [x] Phase 8: World Evolution & Soul Companions
- [/] Phase 9: The Slime Sanctuary (Village Layer)

---

### Phase 5: Slime Arena (`ui.py`, `main.py`)
Summary: A new combat-focused tab where the player fights increasingly difficult "Boss Slimes".

#### [MODIFY] [ui.py](file:///c:/Users/dell/.gemini/antigravity/scratch/slime-clicker/ui.py)
- **Arena Tab UI**:
    - **Boss HP Bar**: A Large, glowing HP bar at the top with a shake effect when hit.
    - **Combat Timer**: A circular countdown ring.
    - **Boss Visuals**: Draw a larger, darker "Enemy Slime" with unique eyes and auras.
    - **Combat Feed**: Simple text logs of damage dealt.

#### [MODIFY] [main.py](file:///c:/Users/dell/.gemini/antigravity/scratch/slime-clicker/main.py)
- **Boss Lifecycle**:
    - Track `boss_hp`, `boss_max_hp`, and `battle_timer`.
    - `update_arena()`: Handle idle DPS damage and timer expiration.
    - `spawn_boss(level)`: Scales damage and HP exponentially.
- **Combat Logic**:
    - Clicks in the Arena tab deal `damage` instead of giving `score` directly (or both).
    - Rewards are granted upon boss defeat.

---

### Phase 6: Ascension Tree (`ui.py`, `main.py`)
Summary: A permanent upgrade tree unlocked by spending "Prestige Points" (PP) earned upon ascension.

#### [MODIFY] [ui.py](file:///c:/Users/dell/.gemini/antigravity/scratch/slime-clicker/ui.py)
- **Evolutionary UI Framework**:
    - Implement a `current_theme` system that changes colors, glass border-radius, and glow types.
    - **Adaptive UI**: UI elements (panels, buttons) change their "material" (e.g., stone for Earth type, glowing plasma for Cosmic).
- **Celestial Map**: A grid or nodes connected by lines with cosmic parallax backgrounds.

---

---

### Phase 8: World Evolution & Soul Companions
Summary: Introduction of persistent "Soul Spirits" and environmental depth.

#### [NEW] Soul Companions (`slime.py`, `ui.py`)
- **Soul Spirirts**: Tiny, semi-transparent slimes that orb the player.
- **Companion Types**:
    - **Physical Spirit**: +10% Click Power.
    - **Liquid Spirit**: +20% Crystal Find Rate.
    - **Crystal Spirit**: -5% Lab Mutation Costs.
    - **Arena Spirit**: +5s Arena Timer.
- **Visuals**: Trails of light and stage-appropriate "mini-slimes".

#### [MODIFY] World Evolution (`main.py`, `ui.py`)
- **Dynamic Environments**: 
    - Lab changes from a "Basement" to a "High-Tech Nexus" as stage increases.
    - Grotto background evolves based on total Crystals mined.
- **Visual Juice**: Chromatic aberration on Critical hits and screen-shudder on Boss deaths.

### Phase 9: The Slime Sanctuary (`ui.py`, `main.py`)
Summary: A city-building layer that provides massive global bonuses.

#### [MODIFY] [ui.py](file:///c:/Users/dell/.gemini/antigravity/scratch/slime-clicker/ui.py)
- **Sanctuary Tab UI**:
    - **Isometric Grid (Simplified)**: A visual area where building "Icons" are displayed.
    - **Building Cards**: Sidebar with buy/upgrade options.
    - **Buildings**:
        - **Slime Hut**: Increases base CPS.
        - **Alchemy Altar**: Increases Critical Chance.
        - **Academy**: Increases XP Gain rate.
        - **Gold Mint**: Increases total Gold Multiplier.

#### [MODIFY] [main.py](file:///c:/Users/dell/.gemini/antigravity/scratch/slime-clicker/main.py)
- **Village State**:
    - Track building levels in save data.
    - Apply building bonuses to `get_total_cps`, `get_total_click_power`, and XP gain logic.
- **Resource Management**:
    - Balance costs using both Gold and Crystals.

---

### Phase 10: Monetization & Meta-Progression (Steam Freemium)
Summary: Implement a premium currency ("Aether") and a Cash Shop to create long-term engagement and monetization opportunities for a Steam release.

#### [NEW] Premium Features (`main.py`, `ui.py`)
- **Aether Database**: Add a premium currency that is extremely rare to find in-game but can be purchased.
- **Progression "Walls"**: Tune the scaling of Arena Boss HP and Sanctuary costs to naturally slow down progression around Stage 5-6, creating the "frustration" needed to make the shop appealing.
- **The Cash Shop Tab**:
    - **Skins (DA Advantages)**: Unlock unique particle trails, slime colors, or entirely new sprite sets.
    - **Time Warps (Boosters)**: Instantly skip 24 hours of idle production.
    - **Auto-Miner Pro**: A premium feature that keeps the crystal grotto mining even while the game is closed.

#### Steamworks Integration Blueprint
To prepare for Steam, the game will use a wrapper like `steamworks.py`. The code will have placeholders to trigger the Steam Overlay for microtransactions (`TriggerItemPurchase()`).

---

### Phase 11: "The Ultimate Bijou" (Game Feel & Golden Events)
Summary: Elevate the sensory feedback and micro-interactions of the game to maximum "juice" levels.

#### [NEW] Golden Glint Random Event (`main.py`, `ui.py`)
- **Mechanic**: A glowing entity occasionally flies across the screen. Clicking it rewards the player with instant Gold or rare Aether.
- **Visuals**: A highly visible, sparkling object with a unique sound cue.

#### [MODIFY] Extreme Polish (`main.py`, `particles.py`, `ui.py`)
- **Mouse Trails**: Continuous particle emission following the cursor.
- **Cosmic Skin**: Implement the actual visual changes for the `skin_cosmic` Premium item (orbiting stars, nebula gradient on the slime).
- **Statistics Panel**: A dedicated section to track lifetime clicks, bosses defeated, and total play time.

---

### Phase 13: Full HD Migration & Options Menu
Summary: Migrate the base logical resolution from 800x600 to 1920x1080 for a brilliant native Full HD experience, and introduce a dedicated Options overlay.

#### [MODIFY] Resolution Scaling (`main.py`, `ui.py`)
- **Base Resolution Change**: Set `self.WIDTH, self.HEIGHT = 1920, 1080` in `main.py`.
- **Dynamic UI Hooks**: Replace hardcoded pixel values in `ui.py` (e.g., `x=570`) with relative scaling to prevent overlaps on any size.

#### [NEW] Options Menu (`ui.py`, `main.py`)
- **Options Gear Button**: Added to the top-right corner.
- **Toggles**: Fullscreen, Screen Shake, and a centralized Quit button.

---

## Verification Plan

### Automated Tests
- Verify building bonus stacking.
- Test save/load persistence for building levels and Aether.

### Manual Verification
- UI responsiveness in the Sanctuary and Shop tabs.
- Resource deduction on building/shop purchase.
