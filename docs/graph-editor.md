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

Segments next to a selected key show **two handles**. Drag one to give that segment a **custom cubic-bezier curve**. It starts from the current easing's shape, so nothing jumps. **Orange** handles mean a custom curve, **grey** a preset.

Right-click a key for:

- **Bezier presets:** Smooth, Ease Out, Ease In, Snappy, Overshoot, Linear
- **Convert to Bezier (keep shape)**
- **Back to Preset Easing**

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
