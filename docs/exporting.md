# Exporting & runtime API

KineticUI has two exports:

| | **Module export** | **TweenService export** |
| --- | --- | --- |
| Menu | FILE › Export to ReplicatedStorage | FILE › Export as TweenService Code |
| Creates | `ReplicatedStorage.<Name>` | `ReplicatedStorage.<Name>_Tweens` |
| Contents | Animation data + a tiny player (no dependencies) | Plain `TweenService:Create` calls you can read and edit |
| Exact playback | Yes, including custom curves and smooth paths | Close: curves become the nearest easing |
| Loop, speed, reverse, ping-pong, relative, batch, sequences | Yes | No |
| Gradient animation | Smooth | Switches at each key |

Exporting again replaces the module. Muted objects and tracks are left out.

## Module export

```lua
local Anim = require(game.ReplicatedStorage.MyAnimation)
local gui = game.Players.LocalPlayer:WaitForChild("PlayerGui"):WaitForChild("MainMenu")

local controller = Anim.Play(gui)
controller.Completed:Wait()
```

### Which GUI to pass

Objects are found by **name, relative to the ScreenGui / SurfaceGui / BillboardGui** that holds them (the root is printed in the module's header). Pass that GUI's runtime copy, which is usually the clone inside **PlayerGui**, not the one in StarterGui. Avoid two siblings with the same name.

### `Anim.Play(gui, options?)` → controller

| Option | Type | Default | Does |
| --- | --- | --- | --- |
| `Looped` | boolean | false | Repeat forever |
| `Speed` | number | 1 | 2 = twice as fast, 0.5 = half speed |
| `StartTime` | number | 0 | Start this many seconds in |
| `Reverse` | boolean | false | Play from the end to the start |
| `PingPong` | boolean | false | Forward, then backward (forever with `Looped`) |
| `Delay` | number | 0 | Seconds to wait before starting |
| `Relative` | boolean | false | Values become **offsets from the GUI's current values** |

```lua
Anim.Play(gui, { Looped = true, Speed = 1.5 })
Anim.Play(gui, { Reverse = true })
Anim.Play(gui, { PingPong = true, Looped = true })
Anim.Play(button, { Relative = true }) -- one "pop" animation works on any button
```

**Relative:** Position, Size, Rotation, transparency and other numbers are added to where the object is now, so one animation can be reused anywhere. Colors and on/off values stay absolute.

### Controller

| Member | Description |
| --- | --- |
| `controller:Stop()` | Stop playing |
| `controller:Pause()` / `controller:Resume()` | Pause and continue |
| `controller:IsPlaying()` | `true` while playing |
| `controller:GetTime()` | Current time in seconds |
| `controller.Completed` | Fires when it finishes (not while looping) |
| `controller.MarkerReached` | Fires `(name)` at every [marker](animating.md#markers), in both directions |

```lua
controller.MarkerReached:Connect(function(name)
	if name == "Impact" then
		script.Hit:Play()
	end
end)
```

### `Anim.PlayBatch(guis, options?)` → { controller }

Plays the same animation on several GUIs with the same layout, one after another:

```lua
Anim.PlayBatch({ card1, card2, card3 }, { Stagger = 0.06 }) -- 0.06 s apart
```

`Stagger` defaults to 0.05; every other `Play` option works too.

### `Anim.PlaySequence(gui, others, options?)`

Plays this animation, then the others in order, on the same GUI. Pass other exported modules (or their `.Data`):

```lua
local Intro = require(ReplicatedStorage.MenuIntro)
local Idle = require(ReplicatedStorage.MenuIdle)

local seq = Intro.PlaySequence(gui, { Idle }, { LoopLast = true }) -- intro once, then idle forever
-- seq.Completed:Wait()   seq.Stop()   seq.Current() -> the playing controller
```

Every `Play` option works; `LoopLast = true` keeps the last animation looping.

### `Anim.Apply(gui, t)`

Poses the GUI at `t` seconds without playing, for example to set the first frame before showing the GUI.

### Also included

- `Anim.Data`: the raw animation data
- `Anim.Player`: the player itself (`Anim.Player.Play(gui, Anim.Data, options)`)
- Particle bursts (`Emit`) fire during playback, including in reverse, ping-pong and loops.
- **Marker sounds** play when a marker is passed (a Sound is created in SoundService and cleaned up).
- Hold keys, text swaps, number counters, sprite sheets and gradient animation all play exactly as in the editor.

## TweenService export

```lua
local Anim = require(game.ReplicatedStorage.MyAnimation_Tweens)
local handle = Anim.Play(gui, function(marker)
	print("marker", marker)
end)
handle.Completed:Wait() -- or handle.Cancel()
```

- Every segment between two keys is one tween, started at the right moment.
- Custom bezier curves become the closest TweenService easing. Curved motion paths become short linear tweens along the curve. The module's header says when that happened.
- Per-axis tracks, particle bursts and markers work.
- [Follow](animating.md#follow-another-object) isn't included (it needs the runtime); the header notes it.

Use the module export when you need loop, speed, reverse, ping-pong, relative or batch playback, or Follow.

[← Documentation index](README.md)
