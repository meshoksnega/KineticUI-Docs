# Themes & fonts

Open **Settings** (⚙) › **THEME**. Each card is a live miniature of the editor.

![The theme gallery in Settings](../assets/screens/themes.png)
*Built-in themes, your own themes (extensions), and a theme pack (DLC) with its own section.*

## Built-in themes

| Theme | Look |
| --- | --- |
| Midnight | Slate panels, cyan accent (default) |
| Obsidian | Near-black OLED panels, neon cyan |
| Crimson | Warm maroon, rose-red accent |
| Nord | Cool arctic blue-grey |
| Synthwave | Midnight purple, hot pink and cyan |
| Matcha | Deep tea-green, lime accent |
| Paper | Light theme: warm paper, ink text, cobalt accent |

**Accent:** keep the theme's own accent (**THEME**) or pick Cyan, Violet, Mint, Orange, Rose or Gold.

## Fonts

**Settings › WINDOW › Font:** Builder Sans (default, sharpest at small sizes), Gotham, Montserrat, Source Sans or Roboto Mono. Changes apply instantly.

## Making your own theme

A theme is a **Configuration with Color3 attributes**. No code runs, so themes are safe to share.

1. In Settings, click **CREATE TEMPLATE**. It creates and selects:
   ```
   ServerStorage › KineticUI Extensions › Themes › MyTheme   (Configuration)
     Base        = "Midnight"     -- theme to inherit missing colors from
     Author      = ""
     Description = "My KineticUI theme"
     Background, Panel, Sidebar, Surface, Text, Accent, …   (Color3)
   ```
2. Edit the colors in the **Properties** panel. KineticUI updates live while that theme is selected.
3. Delete attributes you don't need; they come from `Base`.
4. Share it by copying the Configuration into another place, then press **RELOAD** in Settings.

<details>
<summary>All color names</summary>

`Background, Panel, Sidebar, Surface, SurfaceRaised, SurfaceHover, RowA, RowB, RowHover, RowSelected, Border, Button, ButtonHover, ButtonPressed, StatusBar, Tooltip, Text, TextDim, TextMuted, Keyframe, KeyframeSummary, TickMajor, TickMinor, Accent, AccentDim, AccentGlow, Marker, EndMarker, Danger, Recording, Success, PanelTint`

</details>

## Theme packs

A **theme pack** bundles several themes (name, author, version, description, accent). Installed packs get their own section in Settings with a **DLC** or **PACK** badge.

| Where the pack lives | Who sees it |
| --- | --- |
| Installed as its own plugin (DLC) | Only people who installed that plugin; never saved into the place |
| `ServerStorage › KineticUI Extensions › Packs` | Everyone who opens the place (team packs) |

Pack format (data only):

```
<Pack> (Folder)   attributes: PackName, Author, Version, Description, Accent (Color3), FormatVersion = 1
└── <Theme> (Configuration)   Base?, Description?, Author?, + Color3 attributes
```

A DLC plugin puts its pack folder into `CoreGui › KineticUI_Packs` when it loads. KineticUI picks packs up live. If the theme you chose comes from a pack that's no longer installed, Midnight is shown until the pack is back.

[← Documentation index](README.md)
