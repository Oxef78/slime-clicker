# Slime Clicker: Celestial Ascension Walkthrough

The evolution is complete! The Slime Clicker now features a deep permanent progression system and a premium adaptive UI that grows with your slime.

## Key Features

### 🌌 Celestial Ascension Tree
A massive new upgrade tree that persists across all runs.
- **Prestige Points (PP)**: Earned based on your score at the moment of Ascension.
- **4 Specialized Branches**: 
  - **Physical**: Buffs base click and CPS.
  - **Liquid**: Improves Grotto find rates and PP gain.
  - **Crystal**: Enhances Mutations and Lab efficiency.
  - **Arena**: Increases combat damage and survival time.
- **Cosmic Visuals**: Parallax stars and dynamic nebulas create a "Celestial Map" atmosphere.

### 🧪 Adaptive UI Theme System
The UI now feels like a living part of your slime's evolution, with 7 distinct phases:
- **Pure (Blue)**: Calm, transparent liquid glass.
- **Radiant (Teal)**: Bright, energetic pulsing panels.
- **Sage (Emerald)**: Crystalline structure with golden glints.
- **Astral (Spectral)**: Ghostly, semi-transparent cosmic void.
- **Inferno (Magma)**: Sharp, aggressive red heat-panels.
- **Void (Dark)**: Reality-warping glitches and deep purple hues.
- **Divine (Gold)**: Transcendent white-and-gold holy materials.

### 🕊️ Soul Companions (Phase 8 Masterclass)
The slime is no longer alone. Persistent **Spirit Companions** orbit you, providing powerful aura buffs:
- **Physical Spirit**: +10% base Click Power.
- **Liquid Spirit**: 20% faster Crystal mining in the Grotto.
- **Crystal Spirit**: 5% reduction in Lab mutation costs.
- **Arena Spirit**: +5 seconds to the Arena battle timer.

### 🌍 World Evolution
The backgrounds now react to your evolution:
- **Inferno Phase**: Background elements move erratically like boiling magma.
- **Void Phase**: Reality-warping size shifts in the environment.
- **Divine Phase**: Background particles rise toward the heavens as you transcend.

### 🎬 Combat Juice
- **Chromatic Aberration**: The screen literal rips at the seams on Critical Hits.
- **Improved Feedback**: Screen-shake and score pulses have been tuned for maximum impact.

### 🏡 The Slime Sanctuary (Village Layer)
A brand-new city-building tab that provides permanent, global passive bonuses.
- **Slime Hut**: Boosts Base CPS by providing housing for worker slimes. 
- **Alchemy Altar**: Catalyzes luck to increase global Critical Hit Chance.
- **Academy**: Knowledge is power, increasing global XP Gain.
- **Gold Mint**: Generates pure profit by increasing the Global Gold Multiplier.
- **Premium Isometric UI**: Buildings are visually represented in an isometric view and grow as they are leveled up using Gold and Crystals.

### Celestial Tree (Visual Overhaul)
The tree now features a stunning cosmic aesthetic with glowing nodes connected by starlight trails, set against a deep nebula background.

### Adaptive UI Materials
````carousel
```python
# Stage 0: Liquid Style
ThemeData(main_col=(100, 150, 255), style="liquid")
### 💎 Freemium Monetization: Cash Shop & Aether (Phase 10)
A fully operational mockup of a Steamworks Cash Shop has been integrated, paving the way for Steam microtransactions.
- **Aether (Premium Currency)**: A gorgeous new pink/purple UI element tracking premium funds.
- **Progression Scaling "The Wall"**: Implemented a mathematically designed difficulty spike starting at Stage/Arena Level 5 to organically boost the appeal of shop items without hard-locking free players.
- **Premium Upgrades**:
  - `24H Time Warp`: Instantly grants a full day of CPS as pure gold.
  - `Off-line Auto Miner`: Generates crystals passively while the game is fully closed.
  - `Cosmic Slime Skin`: A premium visual override item.
- **Steamworks Placeholder**: The purchase buttons for Aether Packs currently act as successful mock callbacks, ready to be swapped with `steamworks.py` `TriggerItemPurchase()` API calls.

### ✨ The Ultimate Bijou: Game Feel Polish (Phase 11)
To ensure the game feels like a true masterpiece, a layer of extreme polish and "juice" was carefully applied:
- **Dynamic Mouse Trails**: A subtle, beautiful particle trail follows the cursor intuitively on the main tabs.
- **The Golden Entity Event**: A rare, glowing golden orb will sometimes fly across the screen. Clicking it before it escapes grants either 5 minutes of Gold production or a rare drop of Premium Aether!
- **Cosmic Skin**: When purchased, the slime's body transforms into a beautiful deep-space nebula, with internal pulsing stars replacing standard bubbles.
- **Advanced Lifetime Stats**: A new UI panel displays total clicks, time played, maximum combo, and Arena bosses defeated.

### ⚙️ Fullscreen & UI Refactoring (Phase 12)
The game is now fully equipped to run in native fullscreen environments:
- **Responsive Fullscreen**: Integrated Pygame's `SCALED` rendering to force crisp `800x600` textures to dynamically scale and center to fit the player's monitor flawlessly (creating dynamic letterboxing if the aspect ratio differs).
- **"Escape" Escape Hatch**: Bound `ESC` key to instantly exit the program out of fullscreen form safely.
- **Top-Left Anchoring Migration**: Moved internal game setting toggles (Shake/Achievements) and Lifetime Stats metrics to `topleft / y=10-140` to avoid overlaps with the Main Navigation Hub.
- **Shop Upgrade Densification**: Recalibrated the padding and Y-height of shop elements like "Crystalline Focus", anchoring them far above the main tabs line to permanently fix clipping issues.

### 🖥️ Full HD Migration & Options Menu (Phase 13)
- **Native 1920×1080 Resolution**: The game now runs at true Full HD, making every element crisp and detailed on modern monitors.
- **All UI Coordinates Made Relative**: Shop panel, stats box, skill buttons, toggle rects — everything is now anchored to `self.width / self.height`, so nothing overlaps regardless of orientation.
- **Enlarged Fonts**: All fonts were proportionally scaled (title: 90px, items: 30px, desc: 24px) to remain readable at 1080p.
- **Fullscreen/Windowed Toggle Button**: A new inline button sits next to the Shake and Hall-of-Fame toggles. Click it in-game to instantly switch between fullscreen and windowed mode — no restart needed.
- **Stats Panel Relocated**: Moved to the dead-centre bottom area (between shop panel and left edge), using a two-column label/value layout that never overlaps skills or tabs.
- **ESC to Quit**: ESC exits fullscreen gracefully; game autosaves on exit.

## Technical Implementation Notes
- **ThemeData Class**: Implemented strict typing for all UI color and style parameters to ensure stability.
- **Deferred Rendering**: Used `tab_alpha` to synchronize fading across all UI modules.
- **Parallax Engine**: Implemented a lightweight star-field for the Tree tab with zero performance impact.
- **Sanctuary Persistence**: Village building levels are integrated seamlessly into the existing `save_manager.py` logic.
- **Real-Time Offline Delta Calculation**: Time tracking is injected into the save file to calculate off-line resource generation for the Auto-Miner Pro.

## Final Project Status
- [x] Slime Core & Growth
- [x] Mutation Lab & Arena
- [x] Grotto Mining
- [x] Ascension Tree
- [x] Premium DA & UI Polish
- [x] Slime Sanctuary (Village Layer)

The game is now fully featured and ready for deployment!
