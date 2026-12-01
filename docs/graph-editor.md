# Graph editor

Open it with the **GRAPH** tab, **Tab**, or **VIEW › Graph Editor**.

![The graph editor with Position curves](../assets/screens/graph-editor.png)
*Position split into X/Y scale and offset curves, normalized. Selected keys are blue; the grey dots are bezier handles.*

## Curves

Every animated property is drawn as a value-over-time curve. Compound values get one curve per axis or channel:

| Property | Curves |
| --- | --- |
| Position, Size | X scale, X offset, Y scale, Y offset |
| AnchorPoint and other Vector2 | X, Y |
| Corner Radius (UDim) | scale, offset |
| Colors | R, G, B |

Select keys to see only their curves; clear the selection to see everything. A legend shows which color is which curve.

## Editing keys

- **Drag a key** to change its frame (snapped) and value. Hold **Shift** to change only the value.
- **Double-click a key** for the preset easing editor.

## Bezier curves

Every key has bezier **handles**, like in Blender. They show around selected keys, or on **every** key with the **HANDLES** button. **Orange** handles mean a custom curve, **grey** a preset easing (dragging one turns it into a custom curve, starting from the same shape, so nothing jumps).

- **Drag a handle** to shape the curve. The handle on the key's **other side turns with it**, so the curve passes smoothly through the key with no corner.
- Hold **Alt** while dragging to move just that side (a sharp corner, e.g. a bounce hitting the floor).
- Handles can overshoot for anticipation and overshoot effects.

Right-click (or Alt + Click) a key for:

- **Handles: Auto Smooth**: handles set automatically for a smooth curve through the selected keys. Peaks and valleys get level handles, so the motion never overshoots (Blender's *Auto Clamped*).
- **Handles: Flat**: level handles, so the motion eases into and out of the key.
- **Show Handles on All Keys**
- **Bezier presets:** Smooth, Ease Out, Ease In, Snappy, Overshoot, Linear
- **Convert to Bezier (keep shape)**
- **Back to Preset Easing**

Each key's handles shape the motion of the whole property (for Position, X and Y share the timing), so with split axes ([per-axis tracks](animating.md#per-axis-tracks)) you can shape X and Y separately.

Custom curves work everywhere: playback, undo, saves, backups and exports.

## Navigation

Time and values zoom separately, like Blender:

| Input | Does |
| --- | --- |
| Wheel | Zoom time and values around the mouse |
| Ctrl + Wheel | Zoom time only (stretch/squash horizontally) |
| Shift + Wheel | Zoom values only (stretch/squash vertically) |
| Middle-drag | Pan |
| Ctrl + Middle-drag | Stretch freely: left/right = time, up/down = values |
| **T- T+ V- V+** | The same zooms as buttons; **FIT V** resets the vertical zoom |
| **FRAME ALL** / Home | Fit everything |

**NORMALIZE** fits every curve to the same height, so very different numbers (Offset 300 and Scale 0.5) stay readable.

[← Documentation index](README.md)
