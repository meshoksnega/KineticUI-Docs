# UI particles (ParticleEmitter2D)

> **Studio beta.** Enable **File › Beta Features › UI Particles** and restart Studio. While it's in beta, Roblox doesn't allow publishing games that use `ParticleEmitter2D`. The rest of KineticUI works without it.

## Opening the particle settings

- Click **⚙** on a **PE** row in the tree (emitters already under an object show up there), or
- right-click an object row › **Particle Emitter… (beta)**. An emitter is added if there isn't one.

Several emitters on one object (for example sparks + smoke): **EMITTER n/m** switches between them and **+ EMITTER** adds another.

## Editing

| Section | Properties |
| --- | --- |
| Emission | Enabled, Rate, Lifetime (min–max), Emission Mode, Offset / Spread (X, Y), Emission Angle, Spread Angle |
| Motion | Speed (min–max), Acceleration (X, Y), Drag, Rotation / Rot Speed (min–max), Locked To Parent, Time Scale |
| Appearance | Texture, Size / Transparency / Squash curves, Color gradient, Blend, Brightness, Light Influence, ZIndex |
| Flipbook | Layout, Grid X/Y, Mode, Framerate, Blend Frames, Start Random |

- **Drag a field's label** left/right to change its value (Shift = fine steps), or type in the box.
- **Curves** (Size, Transparency, Squash): press near a point to drag it, or anywhere else to add a point and drag it. Right-click near a point to delete it (up to 20 points).
- **Color gradient:** press near a stop to drag it, or on empty space to add one. Right-click near a stop to delete it. Set the selected stop's color with a hex code or a swatch.
- **Texture:** quick picks (Sparkle, Fire, Sparks, Smoke, Glow, Ring, Square) or any asset id.
- **EMIT** (with a count) and **CLEAR** test the emitter.
- **Presets:** SPARKLE · CONFETTI · SMOKE · BURST · SNOW · FIRE.

Every change, including a whole drag, is one undo step.

## Animating particles

- The property picker's **PARTICLES** group can animate Enabled, Rate, Brightness, Blend, Time Scale, Drag, Emission Angle, Spread Angle, Acceleration, Emission Offset and Emission Spread.

  ![Particles Enabled keyed ON at the start](../assets/screens/particles-on.webp)
  *Frame 0: **Particles Enabled** is ON, so the emitter on the button sparkles.*

  ![Particles Enabled keyed OFF later](../assets/screens/particles-off.webp)
  *Frame 38: the next key turns it OFF while the button fades out. Live particles finish their life and no new ones spawn.*

- **Emit Burst track:** add it from the picker or with **+ BURST TRACK** in the panel. Each key fires `Emit(n)` when playback passes it, in the editor and in your game. Click the value to set how many particles. **I** (key all) never adds bursts.
- **Stop** clears live particles.

Tip: the **BURST** preset sets Rate to 0, so the emitter only fires from burst keys.

[← Documentation index](README.md)
