# Implementation Plan - Slime Clicker: Aura of the Year (v11.0)

This cycle focuses on "Feedback Juice" and celebratory visuals to make every milestone feel significant.

## Proposed Changes

### [Visual Juice]

#### [MODIFY] [slime.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/slime.py)
- **Skill Auras**: Add an `update_aura(color)` method. When active, draw a pulsing radial gradient behind the slime.
- **Pulse Transition**: Add a smooth scaling effect when XP is gained.

#### [MODIFY] [particles.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/particles.py)
- **Click Ripples**: Add a `Ripple` particle that expands and fades on clicks, distorting the background (simulated with alpha circles).

### [Progression Feedback]

#### [MODIFY] [main.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/main.py)
- **Milestone Tracker**: Track stats like `total_score`, `total_evolutions`. 
- **Popup Trigger**: When a milestone is hit, trigger a floating "Milestone Unlocked!" banner.

#### [MODIFY] [ui.py](file:///C:/Users/dell/.gemini/antigravity/scratch/slime-clicker/ui.py)
- **Achievement Notification**: A small, sliding toast notification in the corner for milestones.

## Verification Plan

### Manual Verification
- Activate a skill and confirm the aura pulses with the slime.
- Click rapidly and check for the ripple effects.
- Reach 1000 score or 1st evolution to trigger the milestone toast.
- Verify game performance stays at 60 FPS.
