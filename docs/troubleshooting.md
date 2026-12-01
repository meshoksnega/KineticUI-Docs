# Troubleshooting

### "Select GUI objects in Explorer", but nothing happens when I press NEW ANIMATION
Select a **GuiObject** (Frame, TextLabel, ImageButton…), not the ScreenGui itself. Or use **NEW BLANK ANIMATION** and add objects later with the **+** next to the name box.

### Keys don't appear when I move my GUI
Check that **REC** (bottom right) is on, that the object is in the animation (it has a row in the tree), and that the window isn't on the Home screen.

### My GUI looks different after previewing
It shouldn't. **Stop (■)**, going **Home** or closing the window restores every original value. If something stayed changed, press Stop, then report it on the Discord.

### The exported animation doesn't play in game
- Pass the GUI's copy **inside PlayerGui**, not the one in StarterGui:
  `Players.LocalPlayer.PlayerGui:WaitForChild("ScreenGui")`
- Run it from a **LocalScript**.
- Output warns `'<name>' not found under …` when an object was renamed or moved after exporting. Export again.
- Siblings with the same name are ambiguous. Give them unique names.

### Delete / Backspace deletes my Frame instead of keys
In the floating (viewport) window Studio also receives your keys, so Delete belongs to Studio there. Use **X** to delete keys, or switch to **Studio dock** mode in Settings.

### A GUI object jumped far away / disappeared
If it sat **underneath the floating window**, Studio's own GUI dragger may have moved it while you dragged something in KineticUI (before 2.0.3). Press **Ctrl+Z** to undo Studio's move, or fix its Position in the Properties panel. Since 2.0.3 KineticUI puts such accidental moves back automatically. Moving the KineticUI window so it doesn't cover your GUI also avoids it.

### Right-click opens Studio's menu (Cut, Copy, Group as Model…)
In the floating (viewport) window Studio receives the right-click too and shows its Explorer menu; plugins can't stop that. Use **Alt + Click** instead: it opens KineticUI's menu (keys, rows, ruler, markers, graph) without Studio's. Or switch to **Studio dock** mode in Settings, where right-click works normally.

### S, A or D moves the camera
Same reason: in the viewport window Studio sees those keys too. Keep the mouse over the KineticUI window, or use dock mode.

### UI particles: "can't create ParticleEmitter2D"
UI Particles is a Studio beta: **File › Beta Features › UI Particles**, then restart Studio.

### Motion path isn't showing
- The object needs **2+ keys** on an unsplit **Position** track.
- Check **PATH** in the toolbar and the **〜** icon on the object row.
- Paths only show while the editor is open (not on the Home screen).

### The motion path is offset from my GUI
Paths follow the object's center and match the ScreenGui's inset settings. Layouts that move objects themselves (UIListLayout, UIGridLayout) override Position, so their paths can't line up.

### The KineticUI button doesn't appear
After clicking **Get** on the [Creator Store page](https://create.roblox.com/store/asset/124356921410313), restart Studio and look in the **Plugins** tab. Check **Plugins › Manage Plugins** that KineticUI is installed and enabled.

### Two KineticUI buttons in the toolbar
An old copy is installed next to the Creator Store version. Open **Plugins › Plugins Folder** and delete any `KineticUI` file there, then restart Studio.

### "Couldn't check for updates"
Roblox may be slow or briefly unreachable. Press **CHECK NOW** in **Home › ABOUT** later. Checking never affects your work.

### I lost my work!
Open **Home › RECOVERY**. Backups are written a few seconds after every change and when Studio closes.

### Still stuck?
Ask on the **[Discord](https://discord.gg/haRrghsgxS)**. Include a screenshot and any red text from the Output window.

[← Documentation index](README.md)
