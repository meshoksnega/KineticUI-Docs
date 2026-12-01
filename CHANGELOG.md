# Changelog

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

