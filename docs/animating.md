# Animating

## Keys

- **Auto-key (REC on):** change a tracked object in the viewport or the Properties panel and a key is added at the playhead. Only the property that changed is keyed. With per-axis tracks, only the axis that changed.
- **I** keys every property of the objects selected in the Explorer (or of all objects if none are selected) at the playhead.
- **◇** on a property row keys just that property. **Alt+I** deletes the keys at the playhead.
- **Type a value:** click a property's value in the tree, type, press Enter. With REC on (or if the property is already animated) it's keyed at the playhead; otherwise it changes the object's base look.
- **Select:** click a key; Shift/Ctrl-click to add; drag on empty space to box-select; **A** selects all, **Alt+A** none, **Ctrl+I** inverts.
- **Move:** drag keys, or press **G** and move the mouse (click / Enter confirms, right-click / Esc cancels, hold Ctrl to toggle snapping).
- **Duplicate:** **Shift+D**. **Copy/paste at the playhead:** **Ctrl+C / Ctrl+V**. **Delete:** **X**.
- **Snap:** keys snap to frames while snapping is on (SETTINGS menu). **Shift+S** snaps the selected keys.

## Interpolation (T)

The interpolation on a key controls the motion **arriving** at that key. Select keys and press **T** (like Blender), or right-click a key:

| Choice | What it does |
| --- | --- |
| **Constant** | Hold: the value jumps at the key instead of gliding (same as **H**) |
| **Linear** | Straight, even speed |
| **Bézier** | Smooth through the key, with handles you can drag in the [graph editor](graph-editor.md#bezier-curves) |
| **Easing…** | Every Roblox easing style and direction (Back, Bounce, Elastic…) |

## Easing

- **Easing…** in the T menu (or double-click a key) opens the easing editor: every Roblox easing style and direction, with a live curve.

  ![The keyframe easing editor](../assets/screens/easing.png)
  *Pick a style on the left and In / Out / InOut on top; the curve shows the motion arriving at the key.*

- **Ctrl+E** sets just the direction (In / Out / InOut).
- **H** makes the selected keys **hold** (constant): the value jumps at the key instead of gliding. See [hold keys](effects.md#hold-constant-keys).
- For custom curves, use the [graph editor](graph-editor.md).

## Properties

New objects get the common tracks (Position, Size, Rotation, transparency, colors…). The **+** on an object row opens a searchable **property picker** with more:

| Group | Properties |
| --- | --- |
| Layout | Position, Size, AnchorPoint, Rotation, Visible, **Follow** ([move with another object](#follow-another-object)) |
| Appearance | Background color and transparency, group color and transparency (CanvasGroup) |
| Text | Text color, transparency, size, stroke, **Visible Characters** (typewriter), **Text** (swap), **Number Counter** |
| Image | Image color, transparency, rect offset and size (sprite sheets), **Image** (swap the picture) |
| Scrolling | CanvasPosition |
| Modifiers | UIStroke (color, thickness, transparency), UIGradient (offset, rotation, **colors**, **transparency**), UIScale, UICorner radius |
| Particles | See [UI particles](particles.md) |

Picking a modifier property on an object without that modifier adds the modifier for you (undoable). Modifiers that already exist show as their own rows in the tree.

**Removing:** click the **×** at the end of a property row to remove that track; the property goes back to its original value. On a modifier row (for example UIStroke) the **×** removes all its tracks, or deletes the UIStroke itself too. Ctrl+Z undoes either.

**Right-click a property row** to insert a key, mute the track, select its keys, split or merge axes, or remove the track.

### Per-axis tracks

Split a compound property so each axis has its own keys and timing: right-click the row › **Split into Axes** (or the split button).

| Property | Splits into |
| --- | --- |
| Position, Size | X Scale · X Offset · Y Scale · Y Offset |
| AnchorPoint, CanvasPosition, ImageRectOffset, Gradient Offset | X · Y |
| Corner Radius | Scale · Offset |

**Merge Axes** joins them back without changing the motion.

## Markers

Named moments in the animation that fire an event in your game.

- **M** adds a marker at the playhead (or right-click the ruler).
- Drag to move it, double-click to rename it, right-click to delete it.
- **Sounds:** right-click a marker › **Sound…** and paste a sound asset id. It plays when playback passes the marker, both while you preview and in game. **Remove Sound** takes it off.
- In game: `controller.MarkerReached:Connect(function(name) … end)` (see [Exporting](exporting.md)).

## Key tools

In the **KEY** menu or by right-clicking selected keys:

| Tool | What it does |
| --- | --- |
| **Reverse** (Ctrl+R) | Plays the selected keys backwards; easings flip so it still looks right |
| **Mirror / Bounce back** (Ctrl+M) | Adds a reversed copy after the selection: A → B becomes A → B → A |
| **Repeat (Loop)…** | Adds N more cycles after the selection. If the first and last keys match, the loop is seamless |
| **Stagger by Object…** | Each object's selected keys start N frames after the object above it (negative = reverse order) |
| **Stretch** | Drag the left/right edge of the selection box to make the selected keys faster or slower |
| **Scale** (S) | Scale the selected keys' times around the playhead |

## Text, sprites, gradients and hold keys

Typewriter, number counters, text swaps, sprite sheets, gradient animation and hold (constant) keys have their own page: **[Text, sprites & gradients](effects.md)**.

For one-click animations (Fade, Pop, Slide, Shake…) see **[Presets & button states](presets.md)**.

## Reusing animations

- **Copy Animation / Paste Animation:** right-click an object row › **Copy Animation**, then right-click other objects (or pick several) › **Paste Animation**. Every track and key is copied.
  - **Paste Animation (relative, in place)** moves the copied motion to where each object is now. For example, a bounce copied from one card works on cards placed elsewhere.
- **Insert Saved Animation…** (FILE menu) merges another saved animation into this one **at the playhead**, matching objects and markers. Use it to build sequences from pieces: an intro here, a loop after it.
- In game, `Anim.PlaySequence(gui, { OtherAnim })` plays animations one after another. See [Exporting](exporting.md#animplaysequencegui-others-options).

## Editing several objects at once

**Ctrl/Shift-click** object names in the tree to pick several (they're highlighted). Then these apply to **all picked objects**:

- typing a value in the tree
- keying a property with ◇
- adding a track from the property picker
- Typewriter, Smooth Motion Path, presets, sprite sheets, button states and Paste Animation

**I** and **Alt+I** act on the picked objects (plus anything selected in the Explorer). With **VIEW › Rotate & Size Handles** off, picking also selects them in the Explorer; with it on it doesn't, so Studio's move / resize box doesn't cover KineticUI's [rotate ring and size cubes](motion-paths.md#size-cubes).

## Follow another object

Make an object move **with** another one from a certain frame, like Blender's *Child Of*: a sword in a hand, a badge on a card that flies in, a cursor dragging an item.

1. Move the playhead to where it should start following.
2. Right-click the object's row › **Follow Object…** › **Follow *Hand* from Here**.
3. To let go, move the playhead and pick **Stop Following *Hand* Here**. The object stays where it was carried.

- A **Follow** row appears with a key at each switch; its value shows what it follows at the playhead (`→ HAND`). Click the value or ◇ to change it. Keys don't glide: following starts and stops exactly at the key.
- The object's own Position animation still works on top (it can wiggle while being carried), and its motion path rides along.
- Follow copies **movement** only (not rotation or size), and needs an unsplit Position track. Chains work (A follows B, which follows C); circles aren't allowed.
- It's saved, and the normal **EXPORT** plays it in game. The plain TweenService export can't (its header says so).

## Pose tools

Right-click an object row:

- **Copy Pose** / **Paste Pose at Playhead**: copy every value of one object and key it onto another.
- **Reset to Original at Playhead**: key the object's un-animated look.

## Preview range and speed

- **Start / End** in the bottom toolbar (like Blender's) show the frames playback runs between. Type a frame, scroll the wheel over a field (**Shift** = 10 frames), or drag the word *Start* / *End* left and right. An **End** past the last frame makes the animation longer. They turn blue while a preview range is set.
- **`[` / `]`** set the preview range at the playhead; **Alt+P** clears it. Play and loop stay inside it.
- The **1×** toolbar button sets the preview speed (0.1× to 2×).

Both are editor-only and don't affect exports.

## Undo

Every edit is a normal Studio undo step: **Ctrl+Z** undoes, **Ctrl+Shift+Z** or **Ctrl+Y** redoes. This works with the KineticUI window focused too.

If you delete an animated GUI object and bring it back with **Ctrl+Z**, its animation comes back with it.

[← Documentation index](README.md)
