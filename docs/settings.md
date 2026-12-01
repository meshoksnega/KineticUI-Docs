# Settings, saves & backups

## Settings

Open with **⚙** (timeline or Home top bar) or **SETTINGS › All Settings…**. Settings open in their **own window**, so your animation stays exactly as it is.

![The Settings window](../assets/screens/settings.png)
*The Settings window (theme gallery above, scrolled out of view). Every change applies instantly.*

| Section | Settings |
| --- | --- |
| Theme | Theme, accent color, your themes, theme packs |
| Window | Viewport overlay or Studio dock, floating tooltips, font |
| Keys & easing | Default easing style and direction, snap, auto-key, graph normalize |
| New animations | Default FPS and length |
| Backups | Recovery autosave interval (off, 30 s, 1 m, 2 m, 5 m) |
| Updates | Check for updates, skipped version |
| Reset | Restore every default |

## What gets remembered

Stored **per user on your computer** (Studio plugin settings), not in the place, so they survive restarting Studio and updating KineticUI:

- everything in Settings
- snap, auto-key and loop toggles
- motion paths on/off
- tree width and timeline zoom
- window mode, position and size
- your shortcuts (Home › KEYMAP) and your presets
- recovery backups

If you install from a file, keep the file name `KineticUI.rbxmx` when updating. Studio stores a file plugin's settings under its file name. (Switching between the file and the Creator Store version starts with default settings once.)

## Saves

**Save** (⤓ or **FILE › Save**) stores the animation **in the place**:

```
ServerStorage › KineticUI Saves › <Name>
```

Saves travel with the place (Team Create, publishing, copies). Open them from **Home › ANIMATIONS**. The window title shows **•** while there are unsaved changes, and going Home asks before you lose them.

## Recovery backups

KineticUI backs up the open animation automatically:

- **3 seconds after you stop editing**
- at least every autosave interval while you keep editing
- when the window closes, when Studio closes and when the plugin unloads
- when you choose **Don't Save** on the way Home

Backups are stored on your computer, not in the place, and don't add undo steps. Restore them from **Home › RECOVERY**. Restoring first backs up whatever is open, so nothing is lost.

## Updates

About 5 seconds after Studio starts, KineticUI checks whether a newer version is out.

- If there is one, the editor shows **Update available** with what's new and the Discord link (click the link, then **Ctrl+C**).
  - **LATER** reminds you next time.
  - **SKIP THIS VERSION** stays quiet until the next one. Undo it in **Settings › UPDATES › REMIND ME**.
- **Home › ABOUT** shows the status and has **CHECK NOW**.
- Turn checks off in **Settings › UPDATES**.
- Creator Store installs update themselves. File installs: replace `KineticUI.rbxmx` (same name) and restart Studio.

The first time you open the editor after an update, a **What's New** window lists the changes (once per version). Output also prints `[KineticUI] Updated … Your settings, saves and recovery backups were kept.`

[← Documentation index](README.md)
