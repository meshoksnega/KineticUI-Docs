# Getting started

## Install

**Creator Store (recommended):** open the [KineticUI page](https://create.roblox.com/store/asset/124356921410313), click **Get**, then in Studio open the **Plugins** tab. A **KineticUI** button appears in the toolbar. Creator Store plugins update automatically.

**From a file:** download `KineticUI.rbxmx` from the [Discord](https://discord.gg/haRrghsgxS) and put it in your local Plugins folder:

```
%LOCALAPPDATA%\Roblox\Plugins
```

(In Studio: **Plugins › Plugins Folder** opens it.) Restart Studio. When you update, replace the file and **keep the same file name**, so your preferences carry over.

> Use one or the other. Having both installed gives you two KineticUI buttons.

## Your first animation

1. **Make something to animate.** In **StarterGui**, add a **ScreenGui** and put a **Frame** in it.
2. **Open KineticUI** with its toolbar button. The **Home** screen opens.
3. **Select the Frame** in the Explorer. Home says *1 GUI OBJECT SELECTED*.
4. Type a name (for example `PopIn`), keep **2.00** seconds and **30 FPS**, then press **NEW ANIMATION**.
5. The timeline opens with the Frame and its properties (Position, Size, Rotation, transparency, color…).

   ![A new animation in the timeline](../assets/screens/timeline.png)
6. **Key the start:** with the playhead at frame 0, press **I** (insert keyframe). Every property gets a key.
7. **Key the end:** click the ruler at frame 15 to move the playhead. With **REC** on (auto-key, the default), move or resize the Frame in the viewport. Keys appear automatically.
8. Press **Space** to play. Press **T** with keys selected to change the easing (for example *Back Out* for a bouncy pop).
9. **Save:** the ⤓ button or **FILE › Save**. Saves live in your place, in `ServerStorage › KineticUI Saves`.

Previewing never changes your GUI for good. Stop, going Home or closing the window puts every value back.

## Play it in your game

1. **FILE › Export to ReplicatedStorage**. This creates a ModuleScript named after your animation.
2. Add a **LocalScript** (for example in StarterPlayerScripts):

```lua
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Anim = require(ReplicatedStorage.PopIn)
local gui = Players.LocalPlayer:WaitForChild("PlayerGui"):WaitForChild("ScreenGui")

local controller = Anim.Play(gui)
controller.Completed:Wait()
print("done!")
```

Pass the **ScreenGui** (or SurfaceGui / BillboardGui) that holds the animated objects, specifically its copy inside **PlayerGui**. The export finds objects by name below it.

More options (looping, speed, reverse, playing on many buttons…) are covered in **[Exporting & runtime API](exporting.md)**.

## Next steps

- [The interface](interface.md): what every panel and button does
- [Animating](animating.md): property tracks, modifiers, markers and key tools
- [Shortcuts](shortcuts.md): the Blender-style keymap

[← Documentation index](README.md)
