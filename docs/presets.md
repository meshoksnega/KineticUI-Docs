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
| Particles per click | 0 | Particles burst from the button's emitter on each click (0 = off); see [Burst on Click](#burst-on-click) |

KineticUI puts a small **LocalScript named `KineticUI_ButtonStates`** inside the button. It runs automatically in game (StarterGui → PlayerGui). Its settings are **attributes on that script**, so you can tweak them later in the Properties panel. It scales through a UIScale and also reacts to gamepad selection.

- Several picked buttons get button states at once.
- **Remove Button States** (same menu) deletes the script.

> The first time, Studio may ask you to allow **Script Injection** for KineticUI (Plugins › Manage Plugins). Plugins need it to create scripts.

## Burst on Click

Particles that play **only when a player presses the button**, e.g. confetti on a "Claim" button.

1. Right-click a **TextButton / ImageButton** row › **Burst on Click…**
2. Pick a look: **CONFETTI, SPARKLE, BURST, FIRE, SMOKE** or **SNOW**.
3. Set how many particles per click (40 is a good confetti burst).

KineticUI adds a **burst-only** ParticleEmitter2D to the button (its Rate is 0, so it never emits by itself) and sets the button's **Particles per click** ([button states](#button-states) `ClickBurst`). You see one test burst right away. Press **Play (F5)** and click the button to try it in game.

- Change the look in the particle panel (⚙ on the **PE** row). Keep **Rate at 0** so it stays burst-only.
- Change the amount, or set it to 0 to turn it off, in **Button States…** or the `ClickBurst` attribute.
- To burst at a moment in an animation instead (not on click), use an [Emit Burst track](particles.md#animating-particles).

> UI particles are a Studio beta (File › Beta Features › UI Particles), and games using them can't be published until it leaves beta.

[← Documentation index](README.md)
