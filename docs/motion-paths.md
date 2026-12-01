# Motion paths & onion skinning

Every object with **2 or more Position keys** shows the path its **center** travels, drawn right over your GUI in the viewport while the editor is open.

![A motion path over a Frame in the viewport, next to the timeline](../assets/screens/motion-path.webp)
*A curved path with keys at frames 0, 15, 30, 45 and 60. The selected key (45) is highlighted in both the viewport and the timeline.*

## Reading a path

| Mark | Meaning |
| --- | --- |
| ◆ diamond (with frame number) | A key |
| ＋ circle | Halfway between two keys |
| ◎ ring | Where the object is at the playhead |
| · white ticks | One per frame: close together = slow, far apart = fast |

## Editing

- **Drag a ◆** to move that key's position. Click it (without dragging) to jump the playhead there.
- **Drag a ＋** to add a new key there and bend the path in one move.
- **Drag the ◎ ring** to move the object at the current frame. A key is added if there isn't one.
- Hold **Shift** to move along one axis only.
- Each drag is one undo step. Positions that use Scale only stay in Scale.

Handles grow when you hover them and can be grabbed from about 11 px away.

## Smooth (curved) paths

By default the object moves in straight lines between keys. Right-click the **Position** row (or the object row) › **Smooth Motion Path (curved)** to make it travel along a smooth curve through its keys. Add points with the ＋ handles to shape the curve. Exported animations play the curve exactly the same.

## Showing and hiding

- **PATH** in the bottom toolbar (or **VIEW › Motion Paths**) turns all paths on or off.
- The **〜** icon on an object row hides or shows just that object's path.

Paths need an unsplit **Position** track (not split into axes) inside a ScreenGui.

## Rotate ring

Click an object's name in the tree to pick it, and a **red circle** appears around it in the viewport. It's the rotation tool: one circle, because GUI only rotates in 2D.

- **Drag the circle** around the object to turn it. The red dot shows the current angle (top = 0°), and the angle is shown under the circle while you hover or drag.
- Hold **Shift** to snap to 15° steps. Keep going around for spins past 360°.
- **REC on:** keys **Rotation** at the playhead (the Rotation row is added if needed, with a frame-0 key at the old angle).
- **REC off:** turns the object's design, nothing is keyed. If Rotation already has keys, the key at the playhead is changed instead.
- Each drag is one undo step.

You can also type an angle on the **Rotation** row in the tree (degrees, clockwise).

## Size cubes

Picked objects also get small **white squares** on their corners and edges.

- **Drag a cube** to resize. Only **Size** changes (Position is never touched): the object grows around its AnchorPoint, and the side you drag follows the mouse. Works on rotated objects too.
- Hold **Ctrl** to keep the opposite side in place instead, like Studio's own resize handles. That also moves **Position**.
- **Corners** change width and height; **edges** change one of them. Hold **Shift** on a corner to keep the proportions.
- Keying works like the ring: **REC on** keys **Size** at the playhead (and Position too with Ctrl). **REC off** changes the design.
- Picking an object doesn't select it in the Explorer while the ring and cubes are on, so Studio's own move / resize box doesn't cover them. **I** and **Alt+I** still act on the picked objects.
- Sizes in Scale stay in Scale, sizes in Offset stay in Offset.
- Edge cubes hide on very small objects so the corners stay easy to grab. Cubes need an unsplit **Size** track.

**VIEW › Rotate & Size Handles** hides the ring and the cubes.

## Onion skinning

Faint **ghosts** of every animated object a few frames **before** (blue) and **after** (orange) the playhead, so you can see the motion and spacing without scrubbing, like in traditional animation.

![Onion skinning ghosts and a motion path in the viewport, with a nested Frame in the timeline](../assets/screens/onion-nested.webp)
*Onion ghosts before (blue) and after (orange) the playhead, along the motion path. The inner Frame is nested under its parent in the tree and moves inside the ghosts too.*

- Turn it on with **ONION** in the toolbar, **O**, or **VIEW › Onion Skinning**.
- Ghosts are shown 3 and 6 frames away and follow instantly as you scrub or move things. Animated children move inside their parent's ghost.
- They're copies drawn over the viewport (never added to your place), without scripts or particles, and they hide while playing.

[← Documentation index](README.md)
