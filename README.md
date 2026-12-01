<p align="center">
  <img src="assets/icon.png" width="128" alt="KineticUI icon">
</p>

<h1 align="center">KineticUI</h1>

<p align="center">
  <b>A keyframe animator for Roblox GUI.</b><br>
  Animate Frames, buttons, text and images on a timeline in Roblox Studio, then play them in your game with one line of code.
</p>

<p align="center">
  <a href="https://create.roblox.com/store/asset/124356921410313">Get it on the Creator Store</a> ·
  <a href="docs/getting-started.md">Getting started</a> ·
  <a href="docs/README.md">Documentation</a> ·
  <a href="https://discord.gg/haRrghsgxS">Discord</a>
</p>

---

## Features

- **Timeline (dope sheet)** with keys, summary rows, markers and no length limit
- **Auto-key:** move or edit your GUI in the viewport and keys appear at the playhead
- **Graph editor** with custom bezier curves and Blender-style navigation
- **Motion paths** drawn over your GUI. Drag points right in the viewport
- **Blender-style shortcuts:** G, S, I, T, Shift+D, box select and more
- **Key tools:** reverse, mirror (bounce back), repeat (loop), stagger, stretch
- **Presets** (Fade, Pop, Slide, Shake, Bounce…) and **your own presets**
- **Button states:** hover / press animations wired up automatically
- **Onion skinning**, **hold keys**, **remappable shortcuts**
- **Text & images:** typewriter, number counter, text swap, sprite sheets, gradient animation
- **Reuse:** copy/paste whole animations between objects, insert saved animations, marker sounds
- **Modifiers:** UIStroke, UIGradient, UICorner, UIScale, and **UI Particles** (ParticleEmitter2D, Studio beta)
- **Edit several objects at once**
- **Export** as a ModuleScript with a tiny runtime (loop, speed, reverse, ping-pong, relative, stagger lists), or as **plain TweenService code**
- **Themes**, fonts, theme packs, autosave and recovery backups, update notifications

## Quick start

1. Install KineticUI from the [Creator Store](https://create.roblox.com/store/asset/124356921410313) and click its toolbar button in Studio.
2. Select a GUI object (a Frame inside a ScreenGui) in the Explorer and press **NEW ANIMATION**.
3. Move the playhead, then move or resize the Frame in the viewport. Keys appear automatically.
4. **FILE › Export to ReplicatedStorage**, then in a LocalScript:

```lua
local Anim = require(game.ReplicatedStorage.NewAnimation)
local gui = game.Players.LocalPlayer.PlayerGui:WaitForChild("ScreenGui")
Anim.Play(gui)
```

Full walkthrough: **[Getting started](docs/getting-started.md)**.

## Documentation

| Page | What's inside |
| --- | --- |
| [Getting started](docs/getting-started.md) | Install, your first animation, playing it in game |
| [The interface](docs/interface.md) | Home screen, timeline, tree, toolbar, window modes |
| [Animating](docs/animating.md) | Keys, auto-key, properties, modifiers, markers, key tools, typewriter |
| [Graph editor](docs/graph-editor.md) | Curves, bezier handles, zooming |
| [Motion paths & onion skinning](docs/motion-paths.md) | Seeing and editing movement in the viewport |
| [Presets & button states](docs/presets.md) | One-click animations, your own presets, hover/press buttons |
| [Text, sprites & gradients](docs/effects.md) | Hold keys, typewriter, number counter, text swap, sprite sheets, gradients |
| [UI particles](docs/particles.md) | ParticleEmitter2D settings, presets, burst tracks |
| [Exporting & runtime API](docs/exporting.md) | `Play`, options, controllers, TweenService export |
| [Shortcuts](docs/shortcuts.md) | Every key and mouse action |
| [Themes & fonts](docs/themes.md) | Built-in themes, your own themes, theme packs |
| [Settings, saves & backups](docs/settings.md) | Where things are stored, recovery, updates |
| [Troubleshooting](docs/troubleshooting.md) | Common problems and fixes |

## Help and updates

Questions, bug reports and new versions: **[KineticUI Discord](https://discord.gg/haRrghsgxS)**.
KineticUI tells you inside Studio when a new version is out. See [Updates](docs/settings.md#updates).

See [CHANGELOG.md](CHANGELOG.md) for what changed in each version.

---

<sub>**Editing these docs:** the website (GitHub Pages) is generated from the `.md` files. Edit `docs/*.md` or `CHANGELOG.md`, run `python tools/build.py`, then commit the `.md` and `.html` files together.</sub>
