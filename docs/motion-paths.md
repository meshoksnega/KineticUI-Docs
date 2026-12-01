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

## Onion skinning

Faint **ghosts** of every animated object a few frames **before** (blue) and **after** (orange) the playhead, so you can see the motion and spacing without scrubbing, like in traditional animation.

![Onion skinning ghosts and a motion path in the viewport, with a nested Frame in the timeline](../assets/screens/onion-nested.webp)
*Onion ghosts before (blue) and after (orange) the playhead, along the motion path. The inner Frame is nested under its parent in the tree and moves inside the ghosts too.*

- Turn it on with **ONION** in the toolbar, **O**, or **VIEW › Onion Skinning**.
- Ghosts are shown 3 and 6 frames away and follow instantly as you scrub or move things. Animated children move inside their parent's ghost.
- They're copies drawn over the viewport (never added to your place), without scripts or particles, and they hide while playing.

[← Documentation index](README.md)
