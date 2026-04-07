# Implementation Plan - Slime Clicker Evolution

This plan outlines the steps to enhance the "Slime Clicker" game with new evolution stages, improved gameplay mechanics, and visual polish.

## User Review Required

> [!IMPORTANT]
> - New stages will require significantly more clicks (growing exponentially).
> - Critical clicks will be added to balance the increased difficulty.

## Proposed Changes

### Core Logic (Evolution & Stages)

#### [MODIFY] [slime.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/slime.py)
- Add new stages to `self.stages`:
    - **Inferno Slime**: Heat-based theme (Red/Orange).
    - **Void Slime**: Cosmic theme (Purple/Black).
- Update `evolve()` to handle more than 4 stages.
- Add a "critical hit" animation state or visual cue.

#### [MODIFY] [main.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/main.py)
- Implement `Critical Click` logic: 5% base chance for 5x score.
- Update `trigger_ascension` to scale even higher.
- Add "Combo" tracker: consecutive clicks increase score multiplier.

### UI & UX

#### [MODIFY] [ui.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/ui.py)
- Add hover effects for shop items (change background color more prominently).
- Display Critical Click status if possible.
- Add a "Combo" display near the slime.

#### [MODIFY] [particles.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/particles.py)
- Add a new `CriticalParticle` with a different shape or star effect.

### Sound System (Infrastructure)

#### [NEW] [audio_manager.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/audio_manager.py)
- Create a skeletal audio manager that prints "Playing sound: [name]" for now, providing a clean API for future audio integration.

### Achievement System [NEW]

We will add a rewarding achievement system to track player progress and provide visual feedback for milestones.

#### [MODIFY] [ui.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/ui.py)
- Create `Achievement` class to store metadata.
- Add `draw_achievement_popup` method for temporary notifications.
- Implement an achievements display toggle.

#### [MODIFY] [main.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/main.py)
- Add tracking for total clicks, highest combo, and evolutions.
- Implement logic to check for achievement completions.
- Update save/load to include achievement status.

### Skill Mastery & Themes [NEW]

#### [MODIFY] [ui.py](file:///C:/Users/dell/./.gemini/antigravity/scratch/slime-clicker/ui.py)
- Update `Skill` class to include levels and upgrade costs.
- Add shop items for Critical Chance and Multiplier.
- Implement theme-specific background rendering.

#### [MODIFY] [main.py](file:///C:/Users/dell/./.gemini/antigravity/scratch/slime-clicker/main.py)
- Implement shop logic for skill upgrades.
- Pass stage-specific colors to layer rendering.

## Verification Plan

### Automated Tests
- `python main.py` to test skill upgrades and theme transitions.
