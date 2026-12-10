# Tray icon identification guide

How to map a Clash of Clans deploy-tray screenshot to troop identity, using
the avatar icons in `assets/icons/` as the reference sheet.

## Procedure

1. Capture the battle screen (`adb exec-out screencap`).
2. Crop each deploy-tray card (bottom strip; card centers at normalized
   x ≈ 0.18 / 0.25 / 0.31 / 0.38, y ≈ 0.83 on a 2340x1080 landscape frame —
   rescale by actual resolution; the coc-raid skill's coordmaps carry exact
   values per device).
3. Compare each crop against `assets/icons/*.png` (vision model, or compare
   dominant hue + silhouette: the tray renders the same portrait art as the
   wiki avatars, scaled, with a count badge and a white glow when selected).
4. Confirm identity BEFORE planning: never infer a troop from face
   resemblance alone.

## Meat Shield preset (practice level, corrected by user 2026-12-09)

| Slot | Troop | Icon | Role |
|---|---|---|---|
| 1 | Giant x14 | ![Giant](../assets/icons/giant.png) | Tank — targets defenses only |
| 2 | Wizard x16 | ![Wizard](../assets/icons/wizard.png) | Splash DPS |
| 3 | Wall Breaker x8 | ![Wall Breaker](../assets/icons/wall_breaker.png) | Opens walls for the mass |
| 4 | Healing Spell x2 | ![Healing](../assets/icons/healing_spell.png) | Sustain — drop ON the giant+wizard mass |

Doctrine: giants tank for wizards; wall breakers open compartments; heal lands
on the giant+wizard mass together to maximize heal value.

## Misidentification log

- 2026-12-09: Giant/Wizard/Wall Breaker/Healing tray cards were misread as
  Barbarian/Bomber/Rage for 21 runs until the user's 3-star demo corrected
  them. The giant portrait (tan, muscular, no helmet) vs barbarian (blond
  mohawk) is the trap: both are "tan humanoid". Resolution rule: compare
  silhouette + held item (giant = empty hands/fist forward; barbarian = sword
  + shield; wall breaker = helmeted runner carrying a bomb bundle).
- Spell bottle colors: Healing = amber/green bottle with plus; Rage = purple
  bottle with lightning; Freeze = blue snowflake bottle.

## Coverage

Icons for 83 entities are stored under `assets/icons/`. Missing at
build time: none.
