# Changelog

## 2.1.0

- **[Burst on Click](docs/presets.md#burst-on-click):** right-click a button › **Burst on Click…**, pick a look (Confetti, Sparkle, Burst, Fire…) and how many particles. Every click in game bursts them, and nothing plays otherwise.
- **Button States** got a **Particles per click** setting (the `ClickBurst` attribute).
- **[Graph editor bezier handles](docs/graph-editor.md#bezier-curves), Blender style:** dragging a handle turns the one on the key's other side too, so curves stay smooth through keys (hold **Alt** to break). New **Handles: Auto Smooth** and **Handles: Flat** for selected keys, and a **HANDLES** button to show handles on every key.
- **[Interpolation menu](docs/animating.md#interpolation-t) (T), like Blender:** **Constant** (hold), **Linear**, **Bézier** (smooth, with handles you can drag in the graph editor) or **Easing…** for every Roblox easing style. The key right-click menu starts with the same choices.
- **[Rotate ring](docs/motion-paths.md#rotate-ring):** picked objects get a red circle in the viewport. Drag it to rotate (**Shift** = 15° steps). With REC on it keys Rotation at the playhead; with REC off it just turns the design.
- **[Size cubes](docs/motion-paths.md#size-cubes):** small squares on the corners and edges of picked objects. Drag to resize; the opposite side stays put, even on rotated objects. **Shift** on a corner keeps the proportions. VIEW › Rotate & Size Handles hides the ring and cubes.
- **[New KEYMAP page](docs/shortcuts.md#changing-shortcuts):** laid out like Settings, grouped (Playback, Keyframes, Selection, View) with a description per shortcut, search, and up to two keys per action. **[Keymap presets](docs/shortcuts.md#keymap-presets):** Blender, After Effects style and Studio-safe, plus **Save as preset** for your own.
- **[Start / End frame fields](docs/animating.md#preview-range-and-speed)** in the toolbar, like Blender: type, scroll or drag to set the playback range; an End past the last frame lengthens the animation.
- **[Follow another object](docs/animating.md#follow-another-object)** (like Blender's Child Of): from a key on, an object moves with another one; a later key stops (it stays where it was carried) or switches to another object. Saved and exported.
- **[Image swap](docs/effects.md#image-swap):** a new **Image** track changes an ImageLabel / ImageButton's picture at keys (type just the id).
- **[Toolbar fits small screens](docs/interface.md#bottom-toolbar):** on narrow windows the tools become icon-only, then the least-used ones move into a **⋯** menu.
- **Fixed:** Studio's own move / resize box covered the size cubes. Picking an object no longer selects it in the Explorer while the ring and cubes are on (I / Alt+I still key the picked objects).
- **Changed:** size cubes change only **Size**, never Position (the object grows around its AnchorPoint). Hold **Ctrl** to keep the opposite side in place.
- **Fixed:** **Ctrl+Z / Ctrl+Y** didn't undo while the KineticUI window had focus. They now always undo/redo.
- **Fixed:** deleting a GUI object and bringing it back with Ctrl+Z erased its animation. Its tracks are now kept aside and come back with it.

## 2.0.4

- **Remove properties easily:** every property row has a **×**. It removes the track and its keys, and the property goes back to its original value.
- **Remove modifiers:** the **×** on a UIStroke / UIGradient / UIScale / UICorner / particle row removes its tracks, or deletes the modifier itself too.

## 2.0.3

- **Fixed:** a GUI object sitting underneath the floating window could jump off-screen. Studio's own GUI dragger also received presses on KineticUI's window (for example while dragging keys). KineticUI now puts back anything Studio moves by accident during a press on its window, and auto-key pauses meanwhile so it's never keyed.

## 2.0.2

- **Alt + Click opens KineticUI's menus** (same as right-click). In the floating window, Studio also opens its own Explorer menu on right-click, so Alt + Click avoids that. Works on keys, rows, ruler, markers, the graph and the particle editors. A one-time tip explains it.

## 2.0.1

- **Nested objects in the tree:** GUI objects inside an animated object now show under it, like in the Explorer. Ones that aren't animated yet appear dim with **ADD**; right-click for **Add With Everything Inside**. Object rows also have **Add All Children**.
- **Onion skinning** follows instantly while you scrub or move objects (ghosts are kept and updated instead of re-copied), and includes animated children.

## 2.0.0

The big one.

- **[Presets](docs/presets.md):** one-click Fade In/Out, Pop, Slide, Drop, Pulse, Heartbeat, Shake, Bounce, Wiggle, Spin, Flash. **Save your own** from selected keys (P).
- **[Button states](docs/presets.md#button-states):** hover / press animations for buttons, wired up automatically by a small LocalScript.
- **[Onion skinning](docs/motion-paths.md#onion-skinning):** ghosts before and after the playhead (O).
- **[Hold (constant) keys](docs/effects.md#hold-constant-keys):** values jump at the key instead of gliding (H).
- **[Number counter](docs/effects.md#number-counter)** and **[text swap](docs/effects.md#text-swap)** tracks.
- **[Sprite-sheet animation](docs/effects.md#sprite-sheet-animation)** for ImageLabels and ImageButtons.
- **[Gradient animation](docs/effects.md#gradient-animation):** keyframe UIGradient colors and transparency.
- **Copy / Paste Animation** between objects (also relative, in place), **Insert Saved Animation** at the playhead.
- **Sounds on markers**, in the editor and in game. **`PlaySequence`** chains animations.
- **[Remappable shortcuts](docs/shortcuts.md#changing-shortcuts)** in Home › KEYMAP.
- **What's New** window after each update.
- **Docs:** search box, better layout on phones.

## 1.3.2

- **HELP menu:** links straight to every page of the [online documentation](https://meshoksnega.github.io/KineticUI-Docs/) and to the Discord.
- **Home › ABOUT** shows the documentation and Discord links.

## 1.3.1

- **Fixed:** right-clicking empty space on the Home screen opened the timeline's key menu behind it.
- **Update checker:** KineticUI tells you when a new version is out (Home › ABOUT shows the status, with **CHECK NOW**).
- **Save prompt:** going Home with unsaved changes asks **Save / Don't Save / Cancel**.
- **Unique names:** a new animation with a taken name becomes `Name1`, `Name2`, … instead of overwriting.
- **Backups:** written 3 seconds after you stop editing, and when Studio closes.
- **Preferences** survive restarts and updates: snap, auto-key, loop, motion paths, tree width and zoom are now remembered too.
- **Font:** Builder Sans by default (crisp at small sizes), with a font picker in Settings.
- **Graph editor:** zoom time and values separately (Ctrl+Wheel, Shift+Wheel, Ctrl+Middle-drag, T±/V± buttons).
- **Fixed:** timeline row lines stopping short after zooming or changing the length.

## 1.3.0

- **Motion paths** in the viewport: drag keys, add points, drag the playhead ring, smooth (curved) paths.
- **Typewriter** text effect (letters or words).
- **Key tools:** reverse, mirror (bounce back), repeat (loop), stagger by object, stretch with the selection box.
- **Multi-object editing:** pick several objects and edit them together.
- **Export as TweenService code.**
- **UI particles:** curve and gradient editors, drag-to-scrub fields, texture picks, several emitters, FIRE preset.
- Existing UIStroke / UICorner / UIGradient / UIScale / particle emitters show in the tree.

## 1.2

- Graph editor with custom bezier curves.
- Settings window, themes, theme extensions and theme packs.
- Preview range, preview speed, pose tools.
- Runtime options: Reverse, PingPong, Delay, Relative, PlayBatch.
- Per-axis sub-tracks, markers, recovery backups, property picker.

