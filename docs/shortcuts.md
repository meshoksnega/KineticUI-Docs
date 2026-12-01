# Shortcuts

Blender-style. In the floating (viewport) window, shortcuts work while the mouse is over the window.

## Changing shortcuts

Every key below can be changed in **Home › KEYMAP**:

![The KEYMAP tab](../assets/screens/keymap.png)
*Home › KEYMAP: click any key to change it. Mouse controls are listed at the bottom.*

1. Click the key next to an action (it says **PRESS A KEY…**).
2. Press the new key, with Ctrl / Shift / Alt if you like. **Esc** cancels.
3. Changed keys show in orange with a **RESET** button; **RESET ALL** brings back the defaults.

If the key you press was used by another action, it moves to the new one (Output tells you which). Your keymap is saved on your computer and kept across updates.

## Playback and navigation

| Keys | Action |
| --- | --- |
| Space | Play / pause |
| ← / → | Previous / next frame |
| Shift + ← / → | Jump to start / end |
| ↑ / ↓ | Next / previous keyframe |
| Home | View all (graph editor: frame all) |
| Tab | Timeline ↔ graph editor |
| P | Presets |
| O | Onion skinning on/off |
| `[` / `]` | Preview range start / end at the playhead |
| Alt + P | Clear the preview range |

## Keys

| Keys | Action |
| --- | --- |
| I | Insert keyframe for every property (selected objects, or all) |
| Alt + I | Delete keys at the playhead |
| G | Grab: move selected keys with the mouse |
| S | Scale key times around the playhead |
| Shift + D | Duplicate selected keys, then grab |
| X | Delete selected keys (Delete/Backspace also work in dock mode) |
| Shift + S | Snap selected keys to frames |
| T | Interpolation menu: Constant / Linear / Bézier / Easing… (double-click a key = easing editor) |
| Ctrl + E | Easing direction (In / Out / InOut) |
| H | Hold (constant) on/off for the selected keys |
| Ctrl + R | Reverse selected keys |
| Ctrl + M | Mirror selected keys (bounce back) |
| Ctrl + C / Ctrl + V | Copy / paste at the playhead (paste: EDIT menu in viewport mode) |
| M | Add a marker at the playhead |

## Selection

| Keys | Action |
| --- | --- |
| A | Select all keys |
| Alt + A | Deselect all |
| Ctrl + I | Invert selection |
| B | Box select (the next drag, even starting on a key) |

## While G / S / Shift+D is running

**Click / Enter** confirm · **Right-click / Esc** cancel · hold **Ctrl** to toggle snapping.

## Undo

**Ctrl + Z** is Studio's undo (it undoes timeline edits too). **Ctrl + Shift + Z** or **Ctrl + Y** redoes. Both also work while the KineticUI window has focus.

## Mouse

> **Alt + Click = right-click.** In the floating (viewport) window, Studio also opens its own Explorer menu when you right-click (plugins can't block it). **Alt + Click** opens KineticUI's menu without it, everywhere a right-click works. In the particle curve/gradient editors it deletes a point, like right-click.

| Where | Action |
| --- | --- |
| Key | Click selects; Shift/Ctrl-click toggles; drag moves; right-click opens options |
| Empty timeline | Drag box-selects; right-click opens the KEY menu |
| Ruler | Click/drag moves the playhead; right-click for markers, range, end |
| Timeline | Wheel zooms; Ctrl + Wheel scrolls sideways; Shift + Wheel scrolls up/down; middle-drag pans |
| Graph editor | See [Graph editor › Navigation](graph-editor.md#navigation) |
| Object name | Click picks it; Ctrl/Shift-click picks several |
| Red ring (viewport) | Drag to rotate the picked object; Shift = 15° steps |
| Size cubes (viewport) | Drag to resize the picked object; Shift on a corner keeps proportions |

[← Documentation index](README.md)
