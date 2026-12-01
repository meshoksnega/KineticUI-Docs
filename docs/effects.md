# Text, sprites & gradients

## Hold (constant) keys

Normally a value glides from key to key. A **hold** key keeps the previous value until it's reached, then **jumps**. Use it for text changes, sprite frames, on/off switches and "snappy" animation.

- Select keys, then press **H**, use **KEY › Hold (Constant) On**, or right-click a key › **Hold (Constant)**.
- **Hold Off (Smooth)** or picking an easing (**T**) makes them glide again.
- Holds play the same in exports.

## Typewriter

Right-click a TextLabel / TextButton / TextBox row › **Typewriter · Letters…** or **Typewriter · Words…**, then enter the speed. The text types itself in from the playhead (it animates **Visible Characters**). In Words mode each word pops in whole.

## Number counter

Count a number up or down inside a text, e.g. a score going from `0` to `1,500`.

1. Make sure the text contains a number (for example `Score: 0`).
2. Add the **Number Counter** track from the property picker (**+** on the object row › TEXT).
3. Key it like any number: `0` at the start, `1500` later.

The first number in the text is animated; everything around it stays. It keeps the original format: no decimals stays whole numbers, and `1,000` style commas are kept.

## Text swap

Change what a text says at a key, e.g. "READY" → "SET" → "GO!".

1. Add the **Text (swap at keys)** track from the picker's TEXT group.
2. Move the playhead, click the value in the tree, type the new text and press Enter.

Text doesn't glide; it switches exactly at each key.

## Image swap

Change the picture of an ImageLabel or ImageButton during the animation, e.g. a closed chest → open chest, or a face changing expression.

1. Add the **Image (swap picture at keys)** track from the picker's IMAGE group.
2. Move the playhead, click the value in the tree, paste the image id and press Enter. Just the number works (`123456` becomes `rbxassetid://123456`); an empty value means no image.
3. Repeat at every frame where the picture should change.

Like text, the picture switches exactly at each key. The tree shows it as `IMG 123456`. For many frames from one image, a [sprite sheet](#sprite-sheet-animation) is smoother (no loading).

> **In game:** an image that hasn't loaded yet shows blank for a moment. Preload the ids first with `ContentProvider:PreloadAsync`.

## Sprite-sheet animation

Play frames from a sprite sheet on an **ImageLabel / ImageButton**:

1. Set the image to your sprite sheet and set **ImageRectSize** to the size of **one frame** (for example `128, 128`).
2. Right-click the object row › **Sprite Sheet…**, then enter columns, rows, how many frames and frames per second.
3. KineticUI keys **ImageRectOffset** frame by frame from the playhead, with hold keys so it jumps cleanly between frames.

Frames are read left to right, top to bottom.

## Gradient animation

Animate a **UIGradient**'s colors and transparency, e.g. a shimmer or a color shift:

![A button with an animated UIGradient, nested inside a Frame](../assets/screens/gradient.webp)
*A TextButton (nested in a Frame) with a UIGradient row and its Gradient Colors track. Modifiers like UIGradient and UIScale get their own rows under the object.*

- **Gradient Colors** and **Gradient Transparency** are in the picker's MODIFIERS group (a UIGradient is added if missing).
- Key them by editing the UIGradient in the Properties panel with **REC** on.
- Between keys the whole gradient blends smoothly, even when the two keys have a different number of stops.
- **Gradient Offset** and **Gradient Rotation** are great for moving shines.

The TweenService export can't tween gradients; there they switch at each key. Use the module export for smooth gradient animation.

[← Documentation index](README.md)
