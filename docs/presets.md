# Presets & button states

## Presets

One-click animations for any object. Open them with **PRESETS** in the toolbar, **P**, **VIEW › Presets…**, or right-click an object row › **Presets…**.

![The Presets window](../assets/screens/presets.png)
*The Presets window: built-in Entrance, Exit and Attention presets, and your own below them.*

A preset is added **at the playhead** to every [picked object](animating.md#editing-several-objects-at-once), or to the object you right-clicked. It's built from each object's **current** values, so it works wherever the object sits: *Slide In Left* slides from 200 px to the left back to where the object is now.

| Group | Presets |
| --- | --- |
| Entrance | Fade In, Pop In, Slide In Left / Right / Up, Drop In |
| Exit | Fade Out, Pop Out, Slide Out Left / Down |
| Attention | Pulse, Heartbeat, Shake, Bounce, Wiggle, Spin, Flash |

- **Fade** animates whichever transparencies the object shows (background, text, image) and leaves an invisible background alone.
- **Pop**, **Pulse** and **Heartbeat** scale through a **UIScale**, which is added for you, so layouts don't move.
- Applying a preset is one undo step. The keys are normal keys: move, retime or ease them like any other.

### Your own presets

1. Animate something you like, then **select its keys**.
2. In the Presets window, click **SAVE SELECTED KEYS AS PRESET…** (or **KEY › Save Selected Keys as Preset…**) and give it a name.
3. It appears under **YOUR PRESETS**. Right-click it there to delete it.

Positions, sizes and numbers are stored **relative** (as changes from the first key), so your preset also works on other objects. Colors, on/off values and text are stored as they are. Your presets are saved on your computer and are available in every place.

## Button states

Hover and press animations for **TextButton / ImageButton**, wired up for you with no scripting.

Right-click a button's row › **Button States…** and set:

| Setting | Default | Meaning |
| --- | --- | --- |
| Hover size | 1.06 | Size while the mouse is over the button |
| Pressed size | 0.94 | Size while it's held down |
| Hover brighten | 0.12 | How much lighter the background gets on hover (0 = off) |
| Hover tilt | 0 | Rotation in degrees on hover |
| Speed | 0.12 | Seconds per change |

KineticUI puts a small **LocalScript named `KineticUI_ButtonStates`** inside the button. It runs automatically in game (StarterGui → PlayerGui). Its settings are **attributes on that script**, so you can tweak them later in the Properties panel. It scales through a UIScale and also reacts to gamepad selection.

- Several picked buttons get button states at once.
- **Remove Button States** (same menu) deletes the script.

> The first time, Studio may ask you to allow **Script Injection** for KineticUI (Plugins › Manage Plugins). Plugins need it to create scripts.

[← Documentation index](README.md)
