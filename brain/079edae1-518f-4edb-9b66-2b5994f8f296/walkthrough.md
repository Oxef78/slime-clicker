# Slime Clicker Evolution Walkthrough

I have significantly enhanced the "Slime Clicker" project with new stages, deeper mechanics, and a progression system.

## New Evolution Stages
The evolution path has been extended with three powerful new stages:
1. **Inferno Slime**: A high-heat, energetic form with rising flare particles.
2. **Void Slime**: A reality-warping entity with rectangular glitch effects.
3. **Divine Slime**: The ultimate form, radiating pure light.

## Advanced Mechanics
- **Critical Clicks**: 5% base chance to deal 10x damage with a gold impact effect.
- **Combo System**: Consecutive clicks build a combo (displayed in the UI) which increases score per click. A timer bar shows how long you have to keep the combo alive.
- **Prestige (Ascension)**: Upon reaching the Divine stage, you can "Ascend" to reset your progress in exchange for a permanent score multiplier.

## Achievement System
- **Milestone Tracking**: Earn rewards for clicks, score, and evolutions.
- **Visual Popups**: Sleek notifications appear when an achievement is earned.
- **Hall of Fame**: A dedicated overlay (toggleable via the UI) where you can view all your earned badges.

## UI & Quality of Life
- **Hover Tooltips**: Detailed descriptions for shop items now appear on hover.
- **Settings**: A toggle button at the bottom left allows you to enable or disable screen shake.
- **Improved Particles**: Stage-specific particle effects for a more immersive feel.

## Technical Details
- Added `audio_manager.py` (skeletal) for sound integration.
- Updated `save_manager.py` to persist prestige and settings.
- Refined the `UI` class with glassmorphism and specialized rendering methods.

### How to play
Run `python main.py` to experience the updated game. Progress through the stages and use skills (Keys 1-3) to maximize your score!
