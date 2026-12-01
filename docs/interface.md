# The interface

## Home screen

Opens first, and whenever you press **HOME**. Tabs: **HOME · RECOVERY · KEYMAP · ABOUT**. The ⚙ button opens Settings.

![The KineticUI Home screen](../assets/screens/home.png)
*The Home screen: your saved animations, their details, and a new animation.*

| ANIMATIONS | DETAILS | NEW |
| --- | --- | --- |
| Your saved animations in this place. Search, click to select, double-click to open. | Length, FPS, frames, objects, keys, last change. **OPEN** / **DELETE** (click twice to confirm). | Name, length and FPS. **NEW ANIMATION** adds the GUI objects selected in the Explorer; **NEW BLANK ANIMATION** starts empty. |

- If the name is already taken, the new animation is called `Name1`, `Name2`, … Nothing gets overwritten.
- With unsaved changes, going Home asks **SAVE / DON'T SAVE / CANCEL**.
- **RECOVERY** lists automatic backups. See [Settings, saves & backups](settings.md#recovery-backups).
- **KEYMAP** lists every shortcut; click one to change it. See [Shortcuts](shortcuts.md#changing-shortcuts).
- **ABOUT** shows the version, update status (**CHECK NOW**) and the Discord link.

## Timeline window

![The KineticUI timeline window](../assets/screens/timeline.png)
*Top: tabs and menus. Left: the tree (objects and their properties). Right: the ruler and keys. Bottom: tools, playback and REC.*

### Tree (left)

- **+** next to the name box adds the GUI objects selected in the Explorer.
- **Object rows:** class badge, name, then:
  - **〜** shows or hides this object's [motion path](motion-paths.md)
  - **+** opens the property picker
  - **✓** mutes or unmutes the object (muted objects don't play or export)
  - **×** removes it from the animation (its look is restored)
- **Objects inside objects** show nested, like in the Explorer (see the second FRAME in [this screenshot](motion-paths.md#onion-skinning)). Children that aren't animated yet appear **dim** with an **ADD** button; right-click one for **Add With Everything Inside**, or right-click the parent › **Add All Children**.
- **Click a name** to pick the object; **Ctrl/Shift-click** picks several. Edits then apply to all picked objects. See [multi-object editing](animating.md#editing-several-objects-at-once).
- **Property rows:** live value (click it to type a new one), **◇/◆** keys this property at the playhead (◆ = keyed here), **✓** mutes the track, **×** removes the track (its keys go and the property returns to its original value).
- **Modifier rows** (UC, US, UG, SC, PE): UICorner, UIStroke, UIGradient, UIScale and ParticleEmitter2D children, with their tracks below them. Their **×** removes just the tracks, or deletes the modifier (e.g. the UIStroke) too.
- **Right-click** object and property rows for more options.
- Drag the line between the tree and the timeline to resize the tree. The width is remembered.

### Timeline (right)

- **Ruler:** click or drag to move the playhead. Right-click it for markers, the preview range and **Set End Here**.
- **Keys:** diamonds, joined by bars. Selected keys are highlighted. The object row shows a summary of all its keys.
- **Selection box:** with keys at two or more times selected, drag the box's left or right edge to stretch or squash them.
- **End handle** (purple, on the ruler): drag it to set the animation's length. There's no length limit; keying past the end extends it.
- **Preview range:** `[` and `]` brackets on the ruler. Playback stays inside them (editor only).

### Bottom toolbar

| Button | Does |
| --- | --- |
| BOX | Box-select keys (B) |
| MOVE | Grab selected keys (G) |
| SCALE | Scale key times around the playhead (S) |
| KEY | Insert a keyframe for every property (I) |
| EASE | Interpolation menu for the selected keys: Constant / Linear / Bézier / Easing… (T) |
| PATH | Motion paths on/off |
| ONION | [Onion skinning](motion-paths.md#onion-skinning) on/off (O) |
| PRESETS | [Preset library](presets.md) (P) |
| \|◀ ◆◀ ▶ ▶◆ ▶\| ■ ↻ | Start, previous key, play/pause, next key, end, stop, loop |
| 1× | Preview speed (0.1× … 2×, editor only) |
| Start / End | Frames playback runs between, like Blender's (type, scroll or drag the word) |
| time / length / FPS | Current time, animation length (type to change), frames per second |
| REC | Auto-key on/off |
| ⋯ | Only on small windows: the tools that don't fit |

The hint bar at the bottom right describes whatever you hover.

**Small screens:** when the window gets narrow, the tool buttons drop their captions (icons only). If it's still too narrow, the least-used items (preview speed, Start / End, BOX, PRESETS, PATH, ONION, stop…) move into the **⋯** menu at the end of the toolbar. Play, the time readout, the length and REC always stay. Hover any icon to see what it does.

### HELP menu

**HELP** links straight to each page of this documentation and to the Discord. Plugins can't open a browser, so the link appears in a box: it's already selected, so press **Ctrl+C** and paste it into your browser.

### Graph tab

**GRAPH** (or **Tab**) swaps the dope sheet for the [graph editor](graph-editor.md).

## Window modes

- **Viewport overlay** (default): a floating window drawn over the 3D view, with no Studio title bar. Drag the top bar to move it and the bottom-right corner to resize it. Position and size are remembered.
  - Shortcuts work while the mouse is over the window.
  - Studio still sees your key presses, so Delete/Backspace and Ctrl+V are not bound in this mode. Use **X** to delete keys and **EDIT › Paste**.
  - Studio also sees right-clicks and opens its own menu. Use **Alt + Click** instead of right-click for KineticUI's menus.
- **Studio dock:** a normal Studio panel you can dock anywhere.

Switch under **SETTINGS › Window** in the menu bar, or in the Settings window.

[← Documentation index](README.md)
