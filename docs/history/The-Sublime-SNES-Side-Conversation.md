# The Sublime | SNES Modes 8-11

Side conversation | 18 December 2026 | Through the export request

---

## 01 | You

What would mode 8 have been?


---

## 01 | Codex

If Nintendo had designed a **Mode 8** for the SNES, my favorite interpretation would be **dual-plane Mode 7**.

Imagine two independently rotating, scaling, perspective-corrected backgrounds, each with its own transformation matrix.

| Feature | Mode 7 | Hypothetical Mode 8 |
|---|---|---|
| Affine backgrounds | 1 | 2 |
| Independent rotation | 1 plane | Both planes |
| Independent perspective | 1 plane | Both planes |
| Colors per plane | 256 | 128 or 16 |
| Sprites | 128 | 128 |
| Color math | Yes | Yes |
| Per-scanline transformations | Yes | Yes |

### What that would have unlocked

- **Fully textured floors and ceilings** in first-person dungeon crawlers.
- **Flying over moving clouds** with independently rotating terrain visible through gaps.
- **Three-dimensional racetracks** with elevated highways crossing over lower roads.
- **Reflective water** with a distorted, independently transformed reflection.
- **Rotating space stations** against independently rotating planets.
- **Portals** displaying an entirely different transformed world.
- **Stereoscopic rendering** using two slightly different viewpoints and anaglyph color math.

### My more ambitious interpretation — Mode 8 as a texture mapper

Instead of adding another background, Nintendo could have extended Mode 7 with a hardware perspective divider.

Mode 7 essentially performs:

\[
u=Ax+By+C,\qquad v=Dx+Ey+F
\]

Mode 8 could perform:

\[
u=\frac{Ax+By+C}{Gx+Hy+I},\qquad
v=\frac{Dx+Ey+F}{Gx+Hy+I}
\]

That would permit arbitrary perspective transformations in hardware, including perspective changing **across** a scanline.

You could texture-map a wall receding into the distance, rotate a playing card in three dimensions, or render a textured cube face without relying on the usual scanline tricks.

### What Nintendo actually did

The SNES background mode register only has three mode-selection bits, so there is no native Mode 8. But the **Game Boy Advance's Mode 2** eventually delivered something remarkably close to the first proposal — two independently transformable affine backgrounds.

That's probably the most historically plausible answer.

**My dream Mode 8 would combine dual affine planes, hardware perspective division, and per-pixel depth comparison.** At that point, you've got the beginnings of a genuine fixed-function 3D graphics processor inside a 16-bit console.

---

## 02 | You

How close could we get to faking Mode 8 on a stock SNES with some galaxy brained trickery?


---

## 02 | Codex update

I’ll check the SNES’s scanline and memory limits to see which tricks could actually run on stock hardware.

---

## 02 | Codex

**Shockingly close, provided we design the scenes around the limitations of the PPU.** I think we could make a stock SNES produce a demo that would have people arguing about whether there was an enhancement chip in the cartridge.

No Super FX. No SA-1. No DSP-1. Just the original 5A22, the two PPUs, and an unusually clever ROM.

I'd call it **Mode 8 (Software)**.

## 1. Dual Mode 7 through scanline interleaving

This is probably the most interesting trick.

The SNES can change its Mode 7 transformation matrix on every scanline using HDMA. [SNESdev documents the transformation hardware here.](https://snes.nesdev.org/wiki/Mode_7_transform)

What if we assigned alternating scanlines to two completely independent virtual backgrounds?

```text
Line 000  AAAAAAAAAAAAAAAAAAAAAAAA
Line 001  BBBBBBBBBBBBBBBBBBBBBBBB
Line 002  AAAAAAAAAAAAAAAAAAAAAAAA
Line 003  BBBBBBBBBBBBBBBBBBBBBBBB
Line 004  AAAAAAAAAAAAAAAAAAAAAAAA
Line 005  BBBBBBBBBBBBBBBBBBBBBBBB
```

Each plane gets its own rotation, scaling, translation and perspective calculations. Both textures occupy different regions of the same Mode 7 map.

On a consumer CRT, especially over composite video, the two would visually blend to some extent.

We could even reverse the assignments every frame to experiment with temporal integration, although that risks visible flicker.

**Result:** Two independently animated, apparently translucent Mode 7 planes at 256×112 effective resolution each.

Imagine two enormous counterrotating magical circles, or flying through multiple layers of clouds.

## 2. A genuine textured floor and ceiling

This one is considerably easier and could look spectacular.

```text
╔══════════════════════════════╗
║ \     \    |    /      /    ║
║   \    \   |   /     /      ║  Mode 7 ceiling
║     \   \  |  /    /        ║
╠══════════════════════════════╣
║       Distant scenery        ║  Sprites / mode switch
╠══════════════════════════════╣
║     /   /  |  \    \        ║
║   /    /   |   \     \      ║  Mode 7 floor
║ /     /    |    \      \    ║
╚══════════════════════════════╝
```

Because the ceiling and floor occupy different scanlines, they can use completely independent transformations without sacrificing resolution.

We could have:

- A rotating marble floor beneath a stationary vaulted ceiling.
- A spaceship flying between two independently moving megastructures.
- A subterranean highway with illuminated overhead signage.
- An infinite mirrored cathedral.
- A tunnel that twists as you travel through it.

Both surfaces could run at the full display frame rate with suitable precomputed tables.

## 3. The counterfeit second background using sprites

The SNES can display 128 sprites, with limits of 32 sprites and 34 eight-pixel-wide sprite slices per scanline. [Hardware limits here.](https://snes.nesdev.org/wiki/Sprites)

What happens if we stop thinking of sprites as characters and start thinking of them as **independently positioned pieces of another background**?

A 256×224 screen could theoretically be covered by just 56 sprites measuring 32×32 pixels, using 32 slices per scanline.

We could distribute those sprites across a mathematical surface, select pre-rendered orientations and scales, and move them independently of the actual Mode 7 background.

That gives us:

- A rotating asteroid belt above a rotating planet.
- A moving elevated railway over terrain.
- A second layer of drifting clouds.
- Floating islands with independent parallax.
- A fragmented 3D surface assembling itself in midair.

VRAM capacity and animation bandwidth would constrain the artwork, but repeated tiles and procedural arrangements would help enormously.

## 4. Fake hardware perspective correction

This is where things get particularly interesting.

The hypothetical Mode 8 perspective division I described earlier can actually be reproduced **exactly for an important subset of camera orientations**, subject to the SNES's fixed-point precision.

If the perspective denominator depends only on vertical screen position:

\[
u=\frac{Ax+By+C}{Hy+I}
\]

\[
v=\frac{Dx+Ey+F}{Hy+I}
\]

Then, for any particular scanline, the denominator is constant.

We can calculate it ahead of time, turn the resulting expression into an affine transformation, and feed it to Mode 7 through HDMA.

That's the mathematical basis of the familiar Mode 7 racetrack effect. But we could take the same principle considerably further.

- Curved planetary horizons.
- Undulating terrain.
- Textured cylinders.
- Rolling landscapes.
- Folding paper.
- Rotating horizontal prisms.
- Waterfalls flowing over curved surfaces.
- A world bending upward into the sky.

Arbitrary perspective across a single scanline remains the major obstacle.

## 5. Fake a depth buffer with EXTBG

Mode 7 has an underappreciated feature called **EXTBG**. It allows the high bit of a texture pixel to participate in priority selection, effectively giving us different depth classes within the same transformed image.

We could combine that with sprite priorities.

| Apparent depth | Content |
|---|---|
| Nearest | Cockpit and interface |
| Near | Foreground sprites |
| Elevated terrain | High-priority Mode 7 pixels |
| Middle | Player vehicle |
| Ground | Low-priority Mode 7 pixels |
| Farthest | Backdrop |

Imagine flying underneath bridges, disappearing beneath tree canopies, passing through enormous rotating machinery, or diving behind the rings of a planet.

EXTBG shares the underlying transformation with the ordinary Mode 7 layer, so it cannot independently rotate a second texture. Its strength is convincing occlusion.

## 6. A texture-mapped sphere

This is one I'd particularly like to attempt.

For each scanline through a sphere, calculate the width of its horizontal cross-section:

\[
w(y)=2\sqrt{r^2-y^2}
\]

Then use:

- Mode 7 horizontal scaling to fit the texture.
- HDMA window registers to cut the outline into a circle.
- Vertical texture coordinates derived from latitude.
- Color math and palette changes for shading.
- Sprites for atmospheric glow and orbiting objects.

The resulting planet would rotate continuously, with texture compression toward the poles.

The horizontal mapping would still be an approximation of spherical projection, but carefully designed artwork could disguise that.

Then put **a second independently rotating planet behind it using sprites**.

## 7. A working portal

Imagine a circular doorway floating in the middle of a landscape.

Inside the doorway is an entirely different, independently rotating environment.

We could use:

- HDMA window boundaries to define the portal.
- Mode 7 for the environment inside.
- A sprite-built exterior scene, or conventional backgrounds on scanlines outside the portal's vertical extent.
- Color addition around the edge.
- Animated distortion of the portal boundary.

As the player approaches, the portal expands until it consumes the entire screen, seamlessly transitioning into the next environment.

That would make an incredible scene transition.

## 8. The really unhinged trick — use ROM as a graphics accelerator

The stock SNES CPU is slow. Cartridge storage, by comparison, can be generous for a modern homebrew production.

We could precompute enormous quantities of geometry and HDMA data offline.

For example, four 16-bit matrix coefficients across 224 scanlines require 1,792 bytes per frame before HDMA table overhead.

| Animation | Approximate raw matrix storage |
|---|---:|
| 60 frames | 105 KiB |
| 120 frames | 210 KiB |
| 360 frames | 630 KiB |
| 600 frames | 1.03 MiB |

A 4 MiB cartridge could hold several elaborate transformation sequences alongside the actual graphics, with further savings from symmetry, shared tables and procedural modification.

The SNES would effectively be playing back **geometry instead of video**. The textures would still be rendered by the actual PPU, allowing interactive movement, palette changes and other effects.

## How close could we get?

| Hypothetical Mode 8 capability | Stock SNES approximation |
|---|---|
| Independent floor and ceiling | **Excellent** |
| Independent upper and lower worlds | **Excellent** |
| Perspective-correct horizontal planes | **Excellent** |
| Curved and folding surfaces | **Very good** |
| Two overlapping affine backgrounds | **Convincing with compromises** |
| Texture-mapped planets | **Very good approximation** |
| Per-pixel depth testing | **Limited priority simulation** |
| Arbitrary perspective-textured polygons | **Difficult** |
| Two full-resolution independent affine layers everywhere | **Beyond native PPU capability** |

## The showcase I'd want to see

I'd structure the experimental portion like an escalating 1990s demoscene production.

| Chapter | Effect |
|---|---|
| 01 — Gemini | Two counterrotating affine worlds |
| 02 — Cathedral | Independently textured floor and ceiling |
| 03 — Möbius | An endlessly twisting textured ribbon |
| 04 — Event Horizon | A gravitational lens swallowing a landscape |
| 05 — Orrery | Rotating planets and orbital rings |
| 06 — Looking Glass | A landscape with independently rippling reflections |
| 07 — Escher | A floor folding upward into the ceiling |
| 08 — Stargate | A portal into another rotating universe |
| 09 — Inception | An entire city curling over the viewer |
| 10 — Mode 8 | Multiple techniques combined into one continuous sequence |

The final scene would pull back from a rotating planet, descend through independent cloud layers, enter a twisting tunnel, emerge over reflective water, fly beneath an elevated structure, and disappear through a portal into another world.

Then display:

> **NO SUPER FX**  
> **NO SA-1**  
> **NO DSP**  
> **JUST MODE 7**

That's the kind of technical flex I'd aim for.

---

## 03 | You

Tell the main chat to incorporate all of this into the demo as a secret Mode 8 showcase, pushing the stock SNES as far as it can possibly go.


---

## 03 | Codex update

I’ll check for a direct route to the main chat so I can send the full secret Mode 8 brief.

---

## 03 | Codex

Sent the full brief to the main chat, including all ten scenes, the experimental rendering techniques, a secret unlock, and the combined finale.

**Mode 8 (Software)** is now part of the requested demo scope. Stock SNES hardware only. No enhancement chips. Push it to the absolute limit.

---

## 04 | You

What would Mode 9 have been, and how close could we get to faking that on a stock SNES?


---

## 04 | Codex update

I’ll check what stock SNES demos have already pulled off, then use that as a baseline for a hypothetical Mode 9.

---

## 04 | Codex

If Mode 8 is the evolution of Mode 7 into a dual-plane perspective engine, then **Mode 9 is where the SNES becomes a polygonal 3D console.**

Imagine Nintendo had looked at the arcade hardware of the early 1990s and decided to incorporate a primitive 3D rasterizer directly into the PPU.

Essentially, a bridge between the SNES and the Nintendo 64.

# Mode 9 — Polygon Mode

My hypothetical specification would be:

| Feature | Mode 7 | Mode 8 | Mode 9 |
|---|---|---|---|
| Rendering primitive | Plane | Independent planes | Triangles and quadrilaterals |
| Rotation | 2D | 2D with perspective | Full 3D |
| Texture mapping | Affine | Projective | Per polygon |
| Depth | Layer priority | Multiple depth classes | Depth testing |
| Lighting | Color math | Color math | Flat and Gouraud shading |
| Geometry | Tilemap | Multiple tilemaps | Vertex lists |
| Camera | Restricted | More flexible | Six degrees of freedom |

A period-plausible implementation might resemble the Sega Saturn's distorted sprites more than a modern GPU.

But here's where it gets interesting.

**We can actually fake a surprising amount of this on a completely stock SNES.**

---

# 1. Turn the window hardware into a polygon rasterizer

This is possibly the most exciting approach.

The SNES has two programmable hardware windows. Each has a left and right boundary that can be changed every scanline using HDMA. [There are working demonstrations of this technique.](https://k0b3n4irb.github.io/opensnes/examples_windows_window_multi_hdma.html)

Normally, developers use them for spotlights, transitions and interface effects.

But consider how a triangle is rasterized.

```text
Scanline       Left       Right

   00           128        128           █
   01           125        131          ███
   02           122        134         █████
   03           119        137        ███████
   04           116        140       █████████
   05           113        143      ███████████
   06           110        146     █████████████
```

A triangle is simply a sequence of horizontal spans.

**The SNES already has hardware capable of drawing those spans.**

We calculate the edges, feed their coordinates into HDMA, and let the PPU mask a colored background into a polygon.

Two windows give us two independently defined intervals per scanline, with additional possibilities through Boolean window combinations.

We could render:

- Rotating pyramids.
- Flat-shaded polygonal spacecraft.
- Geometric tunnels.
- Massive rotating crystals.
- Abstract polygon sculptures.

All without writing individual pixels into a conventional framebuffer.

The limitation is how many independently shaped and colored surfaces overlap each scanline.

# 2. Combine window polygons with Mode 7 texture mapping

Now take the previous trick and put a transformed Mode 7 texture behind the window.

The window defines the polygon's boundaries.

Mode 7 defines its texture coordinates.

**We've constructed a primitive hardware-assisted textured polygon renderer.**

We could demonstrate:

- A playing card rotating in three dimensions.
- A textured cube tumbling through space.
- A giant rotating billboard.
- A hinged book opening.
- A tiled pyramid.
- A textured flag folding in the wind.

The major constraint is that Mode 7 still supplies only one affine texture transformation per scanline. Multiple visible faces would require clever texture preparation, sprite assistance, scanline partitioning or software rendering.

But a single large textured quadrilateral is an extremely promising target.

# 3. Use a real software polygon renderer

We don't actually need to fake everything.

The stock SNES CPU can perform genuine 3D geometry calculations and polygon rasterization.

There is even an [existing open-source stock SNES software renderer](https://github.com/andyFMr/render3d_pvsneslib) demonstrating fixed-point geometry, filled polygons, wireframes and depth sorting without a Super FX chip.

We could implement:

- Three-dimensional vertex transformations.
- Backface culling.
- Perspective projection.
- Triangle filling.
- Painter's algorithm depth sorting.
- Directional lighting.
- Near-plane clipping.

The trick is choosing a framebuffer small enough to remain practical.

| Resolution | Colors | Framebuffer size |
|---|---:|---:|
| 64×64 | 4 | 1 KiB |
| 96×96 | 4 | 2.25 KiB |
| 128×96 | 4 | 3 KiB |
| 128×96 | 16 | 6 KiB |
| 128×112 | 16 | 7 KiB |
| 256×224 | 16 | 28 KiB |

The normal NTSC VBlank DMA budget is roughly 6 KiB per frame before other overhead, based on [SNES timing limits](https://snes.nesdev.org/wiki/Timing).

A 128×96 four-color renderer is therefore particularly attractive. CPU rendering time would probably become the bigger bottleneck.

We could use hardware scaling or prepared tile layouts to enlarge the apparent image.

# 4. The galaxy-brained approach — precompute polygons, not frames

Suppose we want a spectacular rotating 3D object.

Instead of storing hundreds of rendered images, store the projected vertices for each animation frame.

A model containing 64 vertices, with one byte each for projected X and Y, requires only 128 bytes per frame for its screen coordinates.

| Animation length | Projected vertex storage |
|---|---:|
| 60 frames | 7.5 KiB |
| 360 frames | 45 KiB |
| 1,000 frames | 125 KiB |
| 10,000 frames | 1.22 MiB |

Face visibility, drawing order and lighting would require additional data.

We could go further and precompute polygon edge spans, eliminating much of the runtime rasterization work.

The SNES would effectively have a cartridge full of precompiled 3D scenes, with the hardware performing the final display operations.

This is particularly powerful for demoscene productions with choreographed camera movements.

# 5. Build a voxel engine using offset-per-tile

Modes 2, 4 and 6 contain one of the SNES's most underexploited features: offset-per-tile scrolling.

What if we treated the screen as a series of narrow vertical terrain columns?

Each column could represent a different elevation, with its vertical position determined by a projected height field.

Combine that with:

- Distance-based palette selection.
- Atmospheric fog.
- Horizontally scrolling terrain strips.
- HDMA gradients.
- Sprite-based trees and structures.
- Precomputed terrain profiles.

We could approximate a voxel landscape.

The hardware's eight-pixel column granularity would be an important limitation, and a genuine unrestricted voxel engine would require substantial software assistance.

But imagine flying over an apparently three-dimensional mountain range on a stock SNES.

# 6. Fake Gouraud shading

A flat-shaded polygon is one thing. A smoothly illuminated rotating object is considerably more impressive.

We could combine window-based polygons with scanline color changes.

```text
          ░░
         ░░░░
        ░▒▒▒▒░
       ░▒▓▓▓▓▒░
      ░▒▓████▓▒░
     ░▒▓██████▓▒░
```

By changing fixed colors through HDMA, using gradient textures and applying color math, we could simulate:

- Smooth lighting.
- Specular highlights.
- Metallic surfaces.
- Translucent geometry.
- Glowing crystals.
- Moving light sources.
- Environmental reflections.

Full arbitrary Gouraud shading requires interpolation horizontally as well as vertically, but carefully chosen gradient textures could supply the missing component.

# 7. Construct a fake environment-mapped object

This is one I'd particularly love to see.

Imagine a chrome sphere floating in space, reflecting a moving landscape.

For every scanline:

1. Calculate the sphere's visible width.
2. Set its window boundaries.
3. Select the appropriate region of a panoramic texture.
4. Apply Mode 7 scaling and displacement.
5. Add a bright specular highlight.
6. Animate the reflected environment.

A convincing approximation of a reflective 3D object, entirely within the stock PPU's capabilities if the mapping is designed around its restrictions.

Then graduate from a sphere to liquid mercury, a rotating metallic logo, or a reflective torus.

# 8. A genuine 3D engine disguised as a tile engine

Another approach would be to build a library of tiny polygon fragments.

Every possible diagonal crossing an 8×8 tile can be represented by a finite family of patterns.

Instead of software-rendering every pixel, the CPU selects the appropriate tile representing the polygon's edge.

```text
████████  ████████  ████████
███████░  ██████░░  █████░░░
██████░░  ████░░░░  ██░░░░░░
█████░░░  ██░░░░░░  ░░░░░░░░
```

Interior tiles are trivial solid fills. Only the boundaries need detailed calculation.

With palette selection, flipping and a carefully constructed tile library, we could turn large flat-shaded polygons into tilemap updates.

A complete 32×28 tilemap requires just **1,792 bytes**.

That is dramatically less data than a full-resolution framebuffer. Tiles containing multiple intersecting edges would need special handling.

This might be one of the most promising routes toward large, relatively fast, flat-shaded objects.

---

# The secret Mode 9 showcase

I'd make Mode 9 a second secret hidden inside the secret Mode 8 showcase.

The presentation would progressively abandon the recognizable visual language of the SNES.

| Chapter | Demonstration |
|---|---|
| **01 — Genesis** | A wireframe cube materializes from a single point. |
| **02 — Solid State** | Wireframes become opaque, depth-sorted polygons. |
| **03 — Prism** | Rotating translucent crystals with simulated smooth shading. |
| **04 — Papercraft** | Textured polygons fold into three-dimensional objects. |
| **05 — Mercury** | A reflective liquid-metal sphere distorts its surroundings. |
| **06 — Monument** | A polygonal city rises from a Mode 7 landscape. |
| **07 — Voxel Earth** | A flight over mountainous terrain with atmospheric fog. |
| **08 — Assembly** | Hundreds of geometric fragments assemble into a spacecraft. |
| **09 — Free Flight** | An interactive low-polygon 3D flight demonstration. |
| **10 — The Impossible Machine** | A choreographed combination of all the rendering techniques. |

Then the camera pulls back to reveal that the entire demonstration is being displayed on a polygonal model of a television.

The television rotates.

The camera pulls back further.

There's a polygonal SNES connected to it.

And finally:

> **MODE 9**
>
> 3.58 MHz  
> 128 KB WRAM  
> 64 KB VRAM  
> 0 Enhancement Chips

## How close could we actually get?

| Capability | Stock SNES potential |
|---|---|
| Genuine 3D vertex transformations | Excellent |
| Wireframe geometry | Excellent |
| Simple flat-shaded solids | Very good |
| Large window-rendered polygons | Very good |
| Single textured quadrilaterals | Very good |
| Simulated environment mapping | Good |
| Simulated Gouraud shading | Good |
| Interactive low-poly environments | Feasible with compromises |
| Multiple arbitrary textured polygons | Difficult |
| General-purpose perspective-correct rendering | Very limited |
| Full-screen depth buffering | Impractical |
| PlayStation-class arbitrary 3D scenes | Out of reach |

These are engineering estimates, not benchmarked performance results.

**The fundamental difference between our fictional Mode 8 and Mode 9 is that Mode 8 would try to convince people the SNES had another background processor. Mode 9 would try to convince them it had another *generation* of graphics hardware.**

And I think the most interesting part would be discovering just how far we could take that illusion before the silicon finally said no.

---

## 05 | You

Tell the main chat to incorporate all of this into the demo as a secret Mode 9 showcase hidden inside Mode 8, pushing the stock SNES as far as it can possibly go.


---

## 05 | Codex update

I’ll send the main chat the full Mode 9 brief, including the nested unlock, all ten scenes, and the stock-hardware constraints.

---

## 05 | Codex

Sent the complete Mode 9 brief to the main chat, including all ten chapters, experimental rendering techniques, interactive 3D flight, and the polygonal television finale.

The requested hierarchy is now:

- **Modes 0–7** — Official SNES graphics modes.
- **Secret Mode 8** — Experimental dual-plane and perspective effects.
- **Secret Mode 9** — Hidden inside Mode 8, featuring polygonal 3D and software rendering.

All on stock SNES hardware, without enhancement chips.

---

## 06 | You

What would Mode 10 have been, and how close could we get to faking that on a stock SNES?


---

## 06 | Codex update

I’ll check the stock SNES’s timing and display limits against a more ambitious idea for Mode 10 — a 3D world you can carve into while it’s running.

---

## 06 | Codex

If Mode 8 is **multiple transformed planes**, and Mode 9 is **polygonal 3D**, then Mode 10 should take us somewhere fundamentally different.

# Mode 10 — Volumetric Mode

Instead of describing a world as a collection of surfaces, imagine describing it as a collection of **matter**.

Every point in space can contain stone, glass, metal, water, fire, smoke, or empty space. Objects have interiors. Mountains can be excavated. Structures can collapse. Light can travel through openings you create.

Essentially, a hardware-accelerated voxel engine on a 16-bit console.

And I think we could fake considerably more of this than you might expect.

## The hypothetical progression

| Mode | Fundamental primitive | What it represents |
|---|---|---|
| Mode 7 | Transformed plane | A surface |
| Mode 8 | Multiple projective planes | An environment |
| Mode 9 | Polygons | Three-dimensional objects |
| **Mode 10** | **Voxels** | **Three-dimensional matter** |

A hypothetical native Mode 10 might feature:

- Hardware voxel traversal.
- Perspective projection.
- Per-voxel material properties.
- Automatic hidden-surface removal.
- Distance fog.
- Directional lighting.
- Translucent volumes.
- Destructible terrain.
- Six degrees of freedom.

This would have been an extraordinarily ambitious graphics architecture for 1990.

# How we could fake it

## 1. Build a genuine voxel world in WRAM

The SNES has 128 KiB of general-purpose work RAM.

Consider the following world sizes.

| World dimensions | 1-bit occupancy | 4-bit materials | 8-bit materials |
|---|---:|---:|---:|
| 16³ | 512 B | 2 KiB | 4 KiB |
| 32³ | 4 KiB | 16 KiB | 32 KiB |
| 48³ | 13.5 KiB | 54 KiB | 108 KiB |
| 64³ | 32 KiB | 128 KiB | 256 KiB |

A **32×32×32 world containing 32,768 individually editable voxels and 16 material types** would consume just 16 KiB.

That's a perfectly reasonable amount of memory.

We could maintain an actual three-dimensional world in memory, complete with tunnels, caves, buildings, machinery and destructible objects.

The challenge is rendering it quickly enough.

## 2. The galaxy-brained trick — make the tilemap a framebuffer

Normally, displaying arbitrary graphics on the SNES requires updating tile graphics in VRAM.

What if we preloaded every possible combination of four low-resolution pixels into the tile graphics memory?

Take an 8×8 tile and divide it into four 4×4 quadrants.

```text
┌────┬────┐
│ AA │ BB │
│ AA │ BB │
├────┼────┤
│ CC │ DD │
│ CC │ DD │
└────┴────┘
```

Each quadrant can have one of four colors.

That produces:

\[
4^4=256
\]

Exactly 256 possible tiles.

Preload all of them.

Now every group of four low-resolution pixels can be displayed by changing a single tilemap entry.

A 32×28 tilemap becomes a **64×56 software framebuffer** that fills the entire screen.

The complete tilemap requires only 1,792 bytes, comfortably below the theoretical 6,123-byte NTSC VBlank DMA ceiling at 224 lines. [SNES timing reference](https://snes.nesdev.org/wiki/Timing)

We could even use the tilemap's palette selection to give different regions different material and lighting palettes.

The resolution would be chunky, but with deliberate art direction it could look like a living three-dimensional pixel-art sculpture.

## 3. A real raycaster with destructible environments

Instead of projecting every voxel onto the screen, cast rays from the camera into the world and find the first occupied cell.

For each ray:

1. Determine its direction.
2. Traverse the voxel grid.
3. Stop at the first solid material.
4. Determine which face was struck.
5. Calculate the apparent brightness.
6. Draw the corresponding color.

This would give us genuine:

- Perspective.
- Occlusion.
- Overhangs.
- Tunnels.
- Caverns.
- Destructible walls.
- Three-dimensional camera movement.

Even at 64×56, however, that's 3,584 rays per image. A naive implementation would overwhelm the CPU.

So we'd need to cheat aggressively.

### Acceleration techniques

- Precomputed ray directions.
- Fixed-point arithmetic.
- Empty-space skipping.
- Hierarchical occupancy maps.
- Rendering alternating groups of pixels.
- Reusing previous images during slow movement.
- Restricting the camera to selected orientations.
- Lowering resolution dynamically during movement.

I'd start with a smaller viewport and measure actual performance before committing to a frame-rate target.

## 4. The isometric voxel engine

This is probably the best route to a genuinely playable, destructible volumetric environment.

With a fixed isometric camera, every voxel coordinate has a predictable screen position.

\[
X=(x-y)s
\]

\[
Y=(x+y)t-zh
\]

No perspective division is necessary.

We could precompute the screen coordinates and drawing order, then represent visible surfaces with tile graphics.

Imagine:

- An entire miniature city.
- Individually destructible buildings.
- Underground rooms.
- Water flowing into excavated spaces.
- Bridges collapsing when supports are removed.
- A rotating world with four or eight discrete viewing angles.

When a voxel changes, we recompute only the affected screen region and visibility relationships.

**This could be a real editable voxel simulation running on an unmodified SNES.**

## 5. Render an object from slices of itself

Here's another approach I particularly like.

Take a three-dimensional object and divide it into horizontal cross-sections.

```text
                  ████
               ██████████
             ██████████████
            ████████████████
             ██████████████
               ██████████
                  ████
```

Each cross-section becomes a two-dimensional image.

By offsetting, scaling and compositing sufficiently thin slices, we can create an apparent solid volume.

We could use sprites, prepared tile patterns, software composition and scanline transformations to assemble the visible result.

Possible demonstrations include:

- A rotating human skull.
- A mechanical engine.
- A crystalline geode.
- A three-dimensional cartridge.
- A planet with internal geological layers.
- A miniature city viewed from above.

Then introduce an interactive cutting plane.

The user presses a shoulder button, and the object is progressively sliced open, revealing its interior.

That would be a particularly effective demonstration of the difference between Mode 9 and Mode 10.

## 6. Fake volumetric lighting

Imagine sunlight streaming through the windows of a ruined cathedral, illuminating suspended dust.

We could combine:

- HDMA-controlled window boundaries.
- Additive color math.
- Dithered transparency.
- Moving particle sprites.
- Depth-dependent palette changes.
- Animated gradients.

Now introduce a destructible wall.

When the player punches a hole through it, a new shaft of light appears, calculated from the opening's position.

We wouldn't need to simulate individual photons. We would calculate a convincing projected light volume and update it in response to actual world geometry.

Other applications:

- Underwater sunbeams.
- Searchlights penetrating fog.
- Glowing reactor cores.
- Lightning illuminating clouds from within.
- Lava shining through cracks in stone.

## 7. A volumetric cloud engine

Imagine flying **through** clouds instead of flying over a scrolling cloud texture.

We could represent clouds using a coarse three-dimensional density field.

The renderer could combine:

- Precomputed noise volumes.
- Camera-relative cloud slices.
- Multiple scales of sprite graphics.
- Color addition and subtraction.
- Distance-dependent opacity approximations.
- HDMA atmospheric gradients.

As the camera enters a cloud, the surrounding landscape disappears into white.

Lightning briefly illuminates the cloud's internal structure.

The camera emerges above it into a star-filled sky.

A real-time full-screen volumetric ray marcher would be unrealistic, but restricted density sampling combined with these visual tricks could sell the illusion.

## 8. Use the cartridge as a multidimensional lookup table

This might be the most outrageous approach.

Imagine storing a three-dimensional object from dozens of camera angles, but instead of storing ordinary pictures, we store:

- Depth maps.
- Surface normals.
- Material IDs.
- Silhouettes.
- Cross-sectional information.

A 64×64 image containing four bits of depth information requires 2 KiB.

| Camera orientations | Depth-map storage |
|---|---:|
| 64 | 128 KiB |
| 128 | 256 KiB |
| 256 | 512 KiB |
| 512 | 1 MiB |
| 1,024 | 2 MiB |

The SNES could select the nearest orientation and apply lighting, palette changes and limited deformation at runtime.

This could produce objects with apparent geometric complexity far beyond what the CPU could independently transform.

We'd effectively be implementing an early form of **image-based rendering**.

The limitation would be arbitrary deformation and camera movement between stored views.

## 9. Simulate matter itself

This is where I'd want to take Mode 10 beyond a graphics demonstration.

A small cellular simulation could assign different behaviors to materials.

| Material | Behavior |
|---|---|
| Stone | Remains stationary |
| Sand | Falls and accumulates |
| Water | Falls and spreads |
| Lava | Flows slowly and emits light |
| Wood | Burns |
| Fire | Spreads and consumes fuel |
| Smoke | Rises and dissipates |
| Ice | Melts near heat |
| Explosives | Remove surrounding voxels |
| Crystal | Grows according to neighboring cells |

We would update active regions rather than the entire world every frame.

Imagine excavating a tunnel into an underground reservoir, watching the water flood a cavern, extinguish a fire and carry sand into a lower chamber.

The simulation could operate at a lower frequency than the display.

This would be a genuine interactive world with persistent consequences.

---

# The secret Mode 10 showcase

I'd hide this inside Mode 9, continuing the increasingly absurd descent into nonexistent SNES hardware capabilities.

## Chapter 01 — Genesis

A single luminous voxel appears in darkness.

It divides into eight.

Then 64.

Then thousands, slowly assembling themselves into a rotating three-dimensional world.

## Chapter 02 — Anatomy

A detailed mechanical object rotates in space.

An animated cutting plane passes through it, revealing gears, chambers, internal shafts and nested structures.

The player controls the cutting plane.

## Chapter 03 — Geode

An apparently ordinary rock splits open.

Inside are hundreds of luminous crystalline structures, shimmering with simulated internal reflections.

The player can excavate the surrounding stone.

## Chapter 04 — Strata

The camera descends through the surface of a planet.

Grass gives way to soil, sedimentary rock, buried ruins, underground aquifers, volcanic chambers and a glowing core.

## Chapter 05 — The Living City

An isometric city grows procedurally from the ground.

Roads appear. Buildings rise. Towers illuminate. Vehicles move between structures.

The player can demolish individual sections and inspect the exposed interiors.

## Chapter 06 — Deluge

A dam holds back a reservoir.

The player removes a single block.

Water begins leaking through the hole, then floods the surrounding terrain as the opening expands.

## Chapter 07 — Atmosphere

The camera launches from the surface, travels through volumetric fog and thunderstorms, and emerges above the clouds.

A moving sun illuminates the atmosphere from behind.

## Chapter 08 — The Excavator

A genuinely interactive first-person voxel environment.

The player can:

- Walk.
- Turn.
- Excavate.
- Place blocks.
- Explore caves.
- Detonate explosives.
- Reveal hidden chambers.

Even a small world at modest resolution and frame rate would be a remarkable demonstration.

## Chapter 09 — Alchemy

A sandbox containing sand, water, fire, ice, lava and explosives.

The player experiments with materials in a persistent simulated environment.

## Chapter 10 — The Universe Within

This would be the grand finale.

The camera approaches a planet, descends through the atmosphere, enters a city, passes through a building, travels inside a machine, and zooms into its circuitry.

The camera continues into a microscopic representation of the silicon.

The silicon forms a landscape.

The landscape becomes a city.

The city becomes a planet.

The planet is revealed to be a single voxel within an even larger object.

An apparently infinite recursive universe, achieved through choreographed transitions between different rendering techniques and scales.

Then:

> **MODE 10**  
> 32,768 VOXELS  
> 65,536 COLORS IN THE MASTER PALETTE?  
> JUST KIDDING. 32,768.  
> 128 KB WRAM  
> 64 KB VRAM  
> ZERO ENHANCEMENT CHIPS

---

# How close could we actually get?

| Capability | Stock SNES potential |
|---|---|
| Genuine editable voxel storage | Excellent |
| Destructible isometric worlds | Very good |
| Interactive cross-sections | Excellent |
| Procedural terrain | Very good |
| Material simulations | Good at restricted scales |
| Rotating voxel objects | Good with precomputation |
| Volumetric lighting illusions | Very good |
| Atmospheric volume illusions | Good |
| First-person voxel traversal | Feasible at restricted resolution |
| Dynamic volumetric shadows | Very limited |
| Full-screen real-time voxel ray tracing | Impractical at useful detail |
| Arbitrary high-resolution volumetric rendering | Beyond the hardware |

These are design estimates. The CPU-intensive techniques would need actual implementation and benchmarking.

The approach I'd be most excited to pursue is combining a **real 32³ editable voxel world, an isometric renderer, a low-resolution first-person renderer, and cinematic precomputed volumetric rendering**, all sharing the same underlying world data.

You could excavate something in the isometric view, enter the first-person view, walk through the resulting opening, and examine the same structure in cross-section.

That continuity would make the demonstration much more impressive.

**Mode 7 lets you fly over a mountain.**

**Mode 8 lets you fly between mountains.**

**Mode 9 lets you fly around a mountain.**

**Mode 10 lets you dig through it.**

---

## 07 | You

Tell the main chat to incorporate all of this into the demo as a secret Mode 10 showcase hidden inside Mode 9, pushing the stock SNES as far as it can possibly go.


---

## 07 | Codex update

I’ll send the main chat the ten Mode 10 chapters, the unlock inside Mode 9, and the shared-world design so edits carry across views.

---

## 07 | Codex

Sent the complete Mode 10 brief to the main chat, including all ten chapters, destructible voxel terrain, material simulations, shared world data, and the recursive universe finale.

The requested secret progression is now:

- **Mode 8** — Experimental perspective graphics.
  - **Mode 9** — Polygonal 3D rendering.
    - **Mode 10** — Volumetric rendering and interactive matter simulation.

All within the same ROM, pushing stock SNES hardware as far as possible. Zero enhancement chips.

---

## 08 | You

What would Mode 11 have been, and how close could we get to faking that on a stock SNES?


---

## 08 | Codex update

I’ll check what the SNES can do with light, shadows, and reflections, then sketch a Mode 11 demo where you can test the illusion yourself.

---

## 08 | Codex

Mode 11 is where I'd stop asking how the SNES could represent geometry and start asking how it could simulate **the behavior of light itself.**

# Mode 11 — Photonic Mode

Imagine Nintendo somehow anticipated the graphics technology of the late 2010s and designed a primitive hardware ray-tracing and global illumination engine into the SNES.

The progression would be:

| Mode | Fundamental concept |
|---|---|
| Mode 7 | Transformed surfaces |
| Mode 8 | Multiple perspective environments |
| Mode 9 | Three-dimensional geometry |
| Mode 10 | Volumetric matter |
| **Mode 11** | **Light interacting with matter** |

A hypothetical native Mode 11 would support:

- Real-time ray tracing.
- Dynamic shadows.
- Specular reflections.
- Refraction.
- Colored light transmission.
- Global illumination.
- Ambient occlusion.
- Reflective and translucent materials.
- Volumetric lighting.
- Multiple light bounces.

Now, here's the exciting part.

**There are ways to get a stock SNES to produce effects resembling modern rendering techniques using hardware that was never explicitly designed for them.**

---

# 1. Turn the SNES palette into a programmable lighting shader

This would be my first experiment.

The SNES supports 256 palette entries selected from a 32,768-color master palette.

Ordinarily, those entries describe colors.

What if they described **surface normals** instead?

Every pixel in an image would contain an index identifying the direction that its surface faces.

```text
                  ↑
             ↖    ↑    ↗
          ←       ●       →
             ↙    ↓    ↘
                  ↓
```

We could quantize a hemisphere into, say, 128 different directions, reserving the remaining palette entries for other materials and sprites.

For each normal, calculate its brightness relative to a moving light:

\[
I=\max(0,\mathbf{N}\cdot\mathbf{L})
\]

Then update the palette.

The geometry never changes. The pixel indices never change. Yet every visible pixel responds to the position of the light.

Imagine a beautifully detailed relief sculpture containing thousands of apparent surface features.

The player moves a torch around it.

Every ridge, indentation and engraved letter responds simultaneously.

### The extraordinary part

A complete 256-entry palette occupies only **512 bytes**.

We could precompute lighting palettes for hundreds of light directions.

| Lighting directions | Complete palette storage |
|---|---:|
| 64 | 32 KiB |
| 128 | 64 KiB |
| 256 | 128 KiB |
| 512 | 256 KiB |
| 1,024 | 512 KiB |

The SNES could produce an illusion resembling per-pixel lighting while updating only a fraction of the display data every frame.

This is essentially **palette-based normal mapping**.

It would have limitations with different materials, positional lights and occlusion, but for directional lighting it could be spectacular.

# 2. Fake real-time ray-traced reflections

Imagine a perfectly polished chrome sphere floating in a room.

Move the camera, and the reflected environment moves across its surface.

We could precompute a reflection vector for each quantized surface normal:

\[
\mathbf{R}=\mathbf{I}-2(\mathbf{I}\cdot\mathbf{N})\mathbf{N}
\]

Each reflection vector samples an environment map.

Instead of calculating that for every screen pixel, calculate or look up the result for each normal index and update the palette.

The result could resemble:

- Polished chrome.
- Gold.
- Liquid mercury.
- Reflective armor.
- A mirrored sculpture.
- A metallic SNES logo.
- A glass marble reflecting the surrounding world.

The image would respond to changes in environmental orientation with almost no pixel-transfer cost.

The quality would depend on normal quantization and the complexity of the reflected environment.

# 3. Actual dynamic shadows using hardware windows

The SNES's two hardware windows can specify horizontal boundaries on every scanline.

The color-math hardware can add or subtract colors, halve results and restrict operations to particular screen regions. [SNESdev color-math documentation](https://snes.nesdev.org/wiki/Color_math)

Combine those capabilities and we have a primitive shadow renderer.

Imagine an object standing between a torch and a wall.

We calculate the projected silhouette of the object relative to the light source, then use HDMA to position the shadow.

```text
       LIGHT
         ✦
        / \
       /   \
      /  █  \
     /  ███  \
    /         \
   ░░░░░░░░░░░░░
```

Move the light closer, and the shadow grows.

Move it sideways, and the shadow stretches.

Move it behind the object, and the shadow changes direction.

The hardware could darken the entire projected region without the CPU modifying every covered pixel.

Complex overlapping shadows would require additional tricks, but a large dynamic shadow from a suitably shaped object is entirely plausible.

# 4. Fake global illumination with precomputed light transport

This is where I'd get particularly ambitious.

Imagine a room divided into 32×28 lighting cells.

That's 896 cells.

For each possible light position, we precompute the illumination reaching every cell, including shadows and reflected light from colored walls.

Each cell stores four bits of brightness.

One lighting configuration therefore occupies:

\[
896\times0.5=448\text{ bytes}
\]

| Possible light positions | Lighting data |
|---|---:|
| 64 | 28 KiB |
| 256 | 112 KiB |
| 896 | 392 KiB |
| 4,096 | 1.75 MiB |

The expensive light simulation happens during development.

At runtime, the SNES selects the appropriate lighting field and displays it through tile palettes, prepared gradient tiles and color math.

Imagine walking through a room with a red carpet and blue walls.

As your torch approaches the carpet, the surrounding surfaces acquire a subtle red glow.

As you move toward the wall, the reflected light becomes blue.

We could store colored contributions separately or quantize them into lighting presets.

**That is a legitimate approximation of precomputed global illumination.**

The principal limitation is that major changes to the environment invalidate the baked lighting.

# 5. A genuine interactive laser and mirror simulator

This is where we can move beyond illusion into actual optical calculations.

Suppose we have a two-dimensional room containing:

- Mirrors.
- Prisms.
- Colored glass.
- Opaque walls.
- Lenses.
- Beam splitters.
- Light sensors.

We fire a ray into the room, calculate its intersection with the nearest object, determine its new direction and repeat.

Unlike full-screen ray tracing, this might require tracing only a handful of rays.

The SNES could genuinely calculate:

- Multiple reflections.
- Transmission through colored materials.
- Approximate refraction.
- Beam splitting.
- Occlusion.
- Optical puzzles.

The beams could be drawn using software-generated tiles, sprites or window masks.

Imagine rotating a mirror and watching a laser bounce across ten different surfaces before striking a crystal that illuminates the entire chamber.

That could be a real interactive optical simulation.

# 6. Simulate glass and refraction

Put a glass sphere in front of a detailed background.

Inside the sphere, the image becomes distorted, magnified and partially inverted.

We could use:

- HDMA window boundaries.
- Per-scanline scroll adjustments.
- Mode 7 scaling.
- Precomputed distortion patterns.
- Color math for transparency.
- Sprites for specular highlights.

The limitations of one transformation per scanline mean the refraction would be approximate.

But we could produce convincing demonstrations of:

- A magnifying glass.
- A crystal ball.
- Raindrops distorting scenery.
- Underwater refraction.
- A massive transparent ice cube.
- A lens focusing sunlight.

Then let the player move the lens around the scene.

# 7. Dynamic caustics

Caustics are the concentrated patterns of light formed by reflection and refraction.

Think of those shimmering patterns on the bottom of a swimming pool.

These would be unusually well suited to the SNES.

We could generate animated caustic textures offline and combine them with:

- Independent scrolling layers.
- Additive color math.
- Palette cycling.
- Per-scanline offsets.
- Mode 7 transformations.
- Brightness modulation.

The result could appear to respond dynamically to the water surface.

A particularly ambitious scene would show a moving crystal projecting shifting concentrations of rainbow-colored light onto a marble floor.

# 8. Genuine low-resolution ray tracing

And yes, I would absolutely attempt the real thing.

Imagine a scene containing:

- Three spheres.
- A checkerboard floor.
- One light source.
- A reflective material.
- A sky gradient.

Render it using genuine ray-object intersection calculations on the stock 5A22.

| Resolution | Primary rays per image |
|---|---:|
| 16×16 | 256 |
| 32×24 | 768 |
| 48×32 | 1,536 |
| 64×56 | 3,584 |
| 128×112 | 14,336 |
| 256×224 | 57,344 |

Each secondary reflection and shadow ray increases the workload.

We could accelerate the calculations through:

- Fixed-point arithmetic.
- Reciprocal lookup tables.
- Square-root lookup tables.
- Precomputed camera rays.
- Restricted object sizes.
- Specialized sphere intersection routines.
- Progressive rendering.

I wouldn't expect fluid animation from a general-purpose software ray tracer on this CPU.

But imagine moving the camera using a low-fidelity preview, then releasing the controller and watching the SNES progressively resolve the scene into a genuinely ray-traced image.

**That would be an extraordinary technical demonstration even if each image took several seconds or longer.**

# 9. Progressive path tracing

Now let's get completely unreasonable.

Suppose we give the SNES unlimited time to render a stationary scene.

Instead of rendering every pixel accurately on the first pass, we distribute samples across multiple frames.

Each sample follows a light path through the scene.

The results accumulate in WRAM.

A 64×56 image with three 16-bit color accumulators per pixel requires:

\[
64\times56\times6=21,504\text{ bytes}
\]

That's about 21 KiB, leaving space for geometry, other buffers and program state.

We'd need to manage accumulator overflow, sample normalization and the severe cost of intersection calculations.

But a tiny, carefully restricted path tracer is conceptually possible.

The screen would begin as a noisy collection of pixels.

Over time, the image would converge.

Soft shadows would emerge.

Reflected colors would appear.

An illuminated object would cast light onto nearby surfaces.

It might take minutes, hours or substantially longer depending on the implementation.

But the stock SNES would be performing actual light-transport calculations.

# 10. The ultimate trick — hybrid rendering

The most convincing Mode 11 would combine everything.

| Rendering task | Technique |
|---|---|
| Surface lighting | Palette-based normal mapping |
| Metallic reflections | Environment lookup tables |
| Large shadows | HDMA windows |
| Indirect lighting | Precomputed transport |
| Glass | Mode 7 distortion |
| Water | Animated caustics |
| Atmospheric lighting | Gradients and color math |
| Laser interactions | Real geometric ray calculations |
| Detailed stationary scenes | Progressive software ray tracing |
| Final experimental image | Tiny progressive path tracer |

A single scene could contain several of these simultaneously, subject to PPU resource conflicts.

The player wouldn't need to know which technique was responsible for which effect until the technical breakdown.

---

# The secret Mode 11 showcase

Naturally, it would be hidden inside Mode 10.

## 01 — Fiat Lux

The screen is completely black.

The player presses a button.

A single point of light appears.

As it moves, an intricately engraved stone surface emerges from darkness, illuminated using palette-based normal mapping.

## 02 — The Hall of Mirrors

An enormous chrome sculpture rotates inside an illuminated chamber.

The surrounding architecture moves across its reflective surface.

The player can change its material between silver, gold, copper and mercury.

## 03 — Eclipse

A miniature planetary system demonstrates moving shadows, eclipses, atmospheric scattering approximations and illuminated crescents.

The player controls the position of the sun.

## 04 — Cathedral of Glass

A stained-glass cathedral projects colored patterns onto its floor.

Moving sunlight changes the position and apparent shape of the projected colors.

Dust particles drift through visible shafts of light.

## 05 — Prism

An interactive optical laboratory.

The player places mirrors, rotates prisms, separates white light into colors and recombines beams to illuminate sensors.

Actual ray calculations determine the beam paths.

## 06 — Abyss

An underwater environment featuring animated caustics, refraction, atmospheric absorption and bioluminescent creatures.

A moving flashlight penetrates the darkness.

## 07 — Cornell Box

The classic computer graphics test scene.

A white room with a red wall, a green wall, geometric objects and an overhead light.

The player can toggle:

- Direct illumination.
- Shadows.
- Color bleeding.
- Ambient occlusion.
- Reflections.
- Indirect illumination.

This would demonstrate exactly how much each rendering technique contributes to realism.

## 08 — Raystorm

A genuine software ray tracer running on the stock SNES.

Reflective spheres hover above a checkerboard floor.

A diagnostic overlay displays:

- Rays calculated.
- Intersection tests.
- Reflection depth.
- Pixels completed.
- Elapsed rendering time.

The user can move the camera and restart the render.

## 09 — Convergence

The experimental path tracer.

The screen begins almost entirely as noise.

The SNES slowly accumulates samples and reveals an illuminated scene.

The user can leave the console running and watch the image improve over time.

This would be the most computationally unreasonable part of the entire production.

## 10 — Let There Be Light

The finale returns to the volumetric world from Mode 10.

The player enters an underground chamber.

A single torch illuminates the surrounding rock.

They excavate a tunnel.

Sunlight enters through the opening.

Dust becomes visible in the beam.

The light strikes a crystal, refracts into multiple colors, reflects from a pool of water and illuminates ancient machinery.

The machinery activates.

The camera pulls back to reveal that every previous secret mode has been contributing to the scene.

- Mode 7 supplies transformed surfaces.
- Mode 8 supplies layered perspectives.
- Mode 9 supplies polygonal machinery.
- Mode 10 supplies destructible matter.
- Mode 11 supplies illumination.

Then the machinery projects a final message:

> **MODE 11**
>
> REAL RAYS.  
> REAL INTERSECTIONS.  
> REAL REFLECTIONS.
>
> 3.58 MHz  
> 128 KB WRAM  
> 64 KB VRAM
>
> **NO ENHANCEMENT CHIPS.**

That wording would be earned by the genuine software ray-tracing portions of the demonstration.

---

# How close could we actually get?

| Capability | Stock SNES potential |
|---|---|
| Palette-based per-pixel directional lighting | Excellent |
| Simulated specular highlights | Excellent |
| Environment-mapped reflections | Very good |
| Animated caustics | Excellent |
| Projected dynamic shadows | Very good for simple shapes |
| Precomputed global illumination | Very good for constrained environments |
| Interactive optical ray simulation | Very good |
| Simulated glass refraction | Good |
| Genuine low-resolution ray tracing | Feasible, slow |
| Progressive path tracing | Experimental, potentially extremely slow |
| Arbitrary real-time ray-traced environments | Impractical |

These are engineering proposals, not benchmark results.

What makes this especially interesting is that **Mode 11 could contain both the most convincing illusion and the most computationally authentic experiment in the entire demo.**

The rapid palette-based lighting would make people wonder how the SNES was doing it.

The slowly converging ray-traced image would show what the machine was actually capable of calculating when given enough time.

---

And now our fictional evolution of the SNES graphics architecture looks like this:

| Mode | What the machine learns to simulate |
|---|---|
| **7** | Space |
| **8** | Perspective |
| **9** | Geometry |
| **10** | Matter |
| **11** | Light |

At this point, we're essentially reconstructing thirty years of computer graphics history on a machine released in 1990.

---

## 09 | You

Tell the main chat to incorporate all of this into the demo as a secret Mode 11 showcase hidden inside Mode 10, pushing the stock SNES as far as it can possibly go.

I think we'll stop here because it concides with the 11 dimensions of string theory and the Sublime in Iain M. Banks The Culture: The Hydrogen Sonata is in dimensions 7-11


---

## 09 | Codex update

I’ll send the main chat the full Mode 11 brief and your decision to end the sequence there, with dimensions 7–11 and the Sublime as the inspiration for the finale.

---

## 09 | Codex

Sent the complete Mode 11 brief to the main chat, including all ten chapters, genuine software ray tracing, experimental path tracing, and the grand finale.

I also passed along your decision to stop at eleven and the connection to *The Hydrogen Sonata* and the Sublime.

| Mode | Dimension |
|---|---|
| 7 | Space |
| 8 | Perspective |
| 9 | Geometry |
| 10 | Matter |
| 11 | Light |

**Five dimensions of progressively impossible graphics, culminating in the Sublime.**

No Mode 12. No enhancement chips. Just the stock SNES.

---

## 10 | You

Stupid question but How would you depict the actual process of Subliming from The Hydrogen Sonata on a stock SNES as the grand finale of Mode 11?


---

## 10 | Codex update

I’ll check how the novel describes Subliming, especially what someone left behind could see. That distinction could shape the whole finale.

---

## 10 | Codex

Not a stupid question at all. In fact, I think **Subliming could be the artistic justification for the entire demo.**

You've spent the production teaching the SNES to represent progressively more dimensions of reality. The final challenge is to represent something that reality itself cannot adequately describe.

And there's a particularly beautiful way to do that on hardware whose limitations the audience has spent the entire demonstration learning.

# MODE 11 — THE SUBLIME

*The final movement.*

In *The Hydrogen Sonata*, the actual transition is surprisingly understated. In the company of the Presences, an individual declares their intention three times and folds out of ordinary existence along an apparently imperceptible crease in space. [The novel's treatment of Subliming is discussed here.](https://www.duckofminerva.com/2012/12/hydrogen-sonata-forum-part-the-first-cjb.html)

I'd preserve that distinction between the simplicity of the observable event and the incomprehensibility of what lies beyond.

The following would be my original visual interpretation.

---

## Movement I — The Last Evening

**Duration: 45 seconds**

We return to the city constructed during Mode 10.

For the first time, all the techniques we've developed contribute to a single, peaceful environment.

- Mode 7 renders the landscape.
- Mode 8 renders the sky and its reflection.
- Mode 9 renders the architecture.
- Mode 10 supplies the inhabited world.
- Mode 11 supplies the evening light.

The sun is setting.

Little vehicles cross bridges. Lights come on in apartment windows. Two figures sit together overlooking the city.

There is no technical overlay. No frame counter. No explanation.

Just an ordinary evening in an extraordinarily advanced civilization.

A clock counts down.

```text
                        00:01:17
```

The music consists of an original, deliberately difficult string composition, performed through the SNES's eight-channel audio hardware.

Occasionally, an instrument attempts a passage that seems just beyond its capabilities.

## Movement II — The Presences

**Duration: 30 seconds**

Something appears in the sky.

Except it doesn't appear as an object.

It appears as an inconsistency.

A section of the sky contains stars that shouldn't be visible from that direction. A building's reflection turns before the building does. A distant mountain briefly becomes visible through itself.

The geometry of the world begins behaving as though another coordinate axis has become accessible.

### How we'd implement it

- HDMA window masks reveal alternative views.
- Mode 7 transformations introduce localized spatial distortions.
- Palette changes illuminate objects from impossible directions.
- Carefully choreographed sprite priorities create contradictory occlusion.
- Multiple projections of the same geometry intersect.

The Presences should give the impression of something enormously more complex than the cross-section of it that our universe can contain.

The equivalent of dipping a fingertip into Flatland.

## Movement III — The Declaration

The countdown stops.

The player is given control.

At the bottom of the screen:

```text
                   I SUBLIME.

                      [ A ]
```

Press A.

A single musical note sounds.

```text
                   I SUBLIME.
                   I SUBLIME.

                      [ A ]
```

Press A again.

The environment becomes completely silent, apart from the sustained note.

```text
                   I SUBLIME.
                   I SUBLIME.
                   I SUBLIME.

                      [ A ]
```

The third press initiates the transition.

I'd also allow the player to decline.

Because choosing to remain in the Real is an important part of what gives the decision meaning.

---

# Movement IV — The Fold

**Duration: approximately three seconds**

This is the moment I'd want people to rewind.

The character doesn't explode into particles.

They don't ascend into the sky.

They don't dissolve into light.

They **rotate out of existence along an axis that isn't available to the rest of the scene.**

Imagine looking at a sheet of paper rotating edge-on. Its apparent width approaches zero, despite the paper itself retaining its dimensions.

Now apply that principle to three-dimensional matter rotating into a fourth spatial dimension.

We could actually calculate a simplified version of that transformation.

Given a fourth spatial coordinate \(w\), a rotation through the XW plane is:

\[
x'=x\cos\theta-w\sin\theta
\]

\[
w'=x\sin\theta+w\cos\theta
\]

The three-dimensional projection changes as the object rotates through that additional axis.

We could generate projected animation frames of a voxel character undergoing successive higher-dimensional rotations, with different parts of the body undergoing subtly different transformations around an invisible crease.

For a few frames, the character's interior becomes visible.

Their silhouette develops impossible intersections.

Their reflection remains for a fraction of a second.

Then even that disappears.

The camera doesn't move.

The seat is empty.

---

# Movement V — What Remains

**Duration: 30 seconds**

We pull back across the civilization.

Millions of people are undergoing the same transition.

Rather than explosions of light, we see little disappearances.

- A restaurant becomes empty.
- An orchestra loses its musicians.
- An elevated train continues running.
- A vehicle waits at a traffic signal.
- Apartment windows remain illuminated.
- A fountain continues circulating water.

A handful of people remain.

Some machines continue performing their assigned tasks.

The sun finishes setting.

The civilization has left the universe, and the universe has scarcely noticed.

**This is where I would resist the temptation to immediately show the spectacular graphics.**

Let the absence register.

Then, after several seconds of silence, the unfinished musical passage resumes.

Perfectly.

---

# Movement VI — The Seventh Through Eleventh Dimensions

This is where our interpretation goes beyond what an observer in the Real can see.

The screen becomes black.

One white pixel appears.

And the SNES begins reconstructing the entire demonstration in reverse order of comprehension.

## Dimension 7 — Space

The single pixel expands into an infinite Mode 7 plane.

The plane folds upward, downward and through itself.

Every point on the horizon becomes another horizon.

The camera travels along a surface that appears simultaneously finite and infinite.

## Dimension 8 — Perspective

A second projection appears.

Then another.

The same landscape is visible from incompatible viewpoints simultaneously.

We see the front and back of buildings at once.

The inside and outside of a sphere coexist.

Camera movement changes the relationship between perspectives instead of simply changing our position.

## Dimension 9 — Geometry

The familiar cube returns from the beginning of Mode 9.

It unfolds into a tesseract.

Then a penteract.

Then progressively higher-dimensional hypercubes.

Here's something we could genuinely calculate and display through mathematical projections.

| Hypercube | Vertices | Edges |
|---|---:|---:|
| 3D | 8 | 12 |
| 4D | 16 | 32 |
| 5D | 32 | 80 |
| 6D | 64 | 192 |
| 7D | 128 | 448 |
| 8D | 256 | 1,024 |
| 9D | 512 | 2,304 |
| 10D | 1,024 | 5,120 |
| **11D** | **2,048** | **11,264** |

An eleven-dimensional hypercube is a perfectly well-defined mathematical object.

We could compute its higher-dimensional rotations offline, project them down to two dimensions and compress the resulting animation into cartridge data.

We wouldn't need to invent what its mathematical projection looks like.

We could show one.

Rendering all 11,264 edges independently in real time would be prohibitively expensive, but precomputed rasterizations, selective edge display and temporal accumulation would offer several approaches.

## Dimension 10 — Matter

The voxel world returns.

Every voxel contains another world.

Excavating a mountain reveals a city. Entering a building reveals a solar system. Approaching a star reveals the interior of a machine.

A cross-section through a single object reveals multiple mutually exclusive interiors.

The concepts of inside and outside cease to be useful.

## Dimension 11 — Light

Every directional light source illuminates the scene simultaneously.

Shadows become windows into other configurations of the universe.

Reflections contain perspectives that have never existed in the original scene.

The ray tracer begins tracing paths through impossible geometries.

The world appears to become increasingly luminous, but instead of simply washing out to white, greater brightness reveals greater detail.

And then we do something particularly appropriate for the SNES.

---

# Movement VII — Beyond the Palette

The SNES can represent 32,768 distinct native RGB colors.

Let's deliberately display all of them.

A 256×128 region contains exactly 32,768 pixels.

We could construct a carefully arranged sequence that enumerates the entire RGB555 color space using direct-color backgrounds, scanline palette transfers where feasible, or multiple successive frames.

Displaying every distinct value simultaneously would require special engineering and may prove impractical under the PPU's palette and bandwidth restrictions. A temporal enumeration is straightforward.

The colors begin organized into recognizable gradients.

Then mathematical patterns.

Then overlapping structures.

Then animated projections of higher-dimensional shapes.

The music expands across every available DSP voice.

We reach the apparent representational limit of the machine.

And then the screen displays:

```text
              REPRESENTATION EXHAUSTED
```

For the first time in the demonstration, the SNES openly acknowledges that it cannot show the player what happens next.

---

# Movement VIII — The Impossible Chord

I would give particular attention to the audio.

The SNES has eight hardware audio voices.

Our destination is eleven dimensions.

So compose an eleven-part musical resolution and use pre-mixed samples, rapid articulation, harmonic layering and DSP echo to create the perception of more simultaneous voices than the hardware possesses.

The difficult passage from the beginning finally resolves.

Every musical theme from the preceding modes becomes audible within the same composition.

What previously sounded discordant makes sense when heard as part of the whole.

Then the instruments gradually disappear.

The harmony remains through the echo buffer.

Eventually, even that fades away.

---

# Movement IX — Return to the Real

The screen cuts back to the original city.

It is morning.

The sun rises over the empty buildings.

The fountain is still running.

On the seat where the player began, a small animal has fallen asleep.

The player can move the camera around.

Nothing dramatic happens.

There is no triumphant announcement.

After a while, a single line appears.

> **They are no longer here.**

And then, much later:

> **That is all that can be shown from here.**

Those would be original lines written for the demo.

---

# The secret technical masterstroke

I'd make the actual eleven-dimensional mathematical projection the centerpiece of the finale.

An eleven-dimensional rotation has:

\[
\frac{11(11-1)}{2}=55
\]

independent coordinate planes in which elementary rotations can be performed.

We could associate each of those planes with a different musical interval, visual transformation or moment in the composition.

The hypercube would respond to the score through a sequence of mathematically valid higher-dimensional rotations.

The final animation would therefore be an authentic projection of an eleven-dimensional object, accompanied by a composition structurally derived from its geometry.

The stock SNES would be displaying a representation of a mathematical space that no human being can directly visualize.

## What could realistically run on the hardware?

| Effect | Feasibility |
|---|---|
| Emptying civilization through tile and sprite changes | Excellent |
| Interactive threefold declaration | Excellent |
| Apparent fourth-dimensional character rotation | Excellent with prepared graphics |
| Impossible spatial relationships | Very good |
| Animated tesseract | Very good |
| Eleven-dimensional mathematical projection | Feasible with offline computation |
| Recursive voxel-world transitions | Very good with choreography |
| Entire RGB555 color space over time | Excellent |
| Eleven-part musical texture | Feasible with mixed samples |
| Real-time eleven-dimensional general-purpose rendering | Impractical |
| Depicting the actual subjective experience of the Sublime | Intentionally unknowable |

---

# What I'd call the entire production

## **SUPER NINTENDO**
# **THE SUBLIME**
### *Eleven Modes of Reality*

Then, underneath:

```text
          A DEMONSTRATION FOR THE
       SUPER NINTENDO ENTERTAINMENT SYSTEM

              1990 HARDWARE
              11 DIMENSIONS
            0 ENHANCEMENT CHIPS
```

The thing I love most about this concept is that the limitations of the SNES become part of the artistic meaning of the production.

A machine designed to display eight background modes is persuaded to demonstrate four more fictional ones.

A machine capable of displaying two-dimensional images is persuaded to represent eleven-dimensional geometry.

And ultimately, after exhausting every trick available to it, the machine encounters something it cannot represent.

Which is exactly where you'd expect to find the Sublime.

---

## 11 | You

Tell the main chat to incorporate all of this into the demo as the grand finale of Mode 11, depicting the process of Subliming and pushing the stock SNES as far as it can possibly go.


---

## 11 | Codex update

I’ll send the main chat the full nine-movement finale, including the choice to stay, the higher-dimensional fold, and the return to the empty city.

---

## 11 | Codex

Sent the complete nine-movement finale to the main chat, including the threefold declaration, the choice to remain, the higher-dimensional fold, the authentic 11-dimensional hypercube projection, the impossible chord, and the return to the empty city.

**Mode 11 — The Sublime** will be the requested culmination of the entire production.

The final words remain:

> They are no longer here.
>
> That is all that can be shown from here.

---

## 12 | You

How would you get the stock SNES to play the Hydrogen Sonata itself, considering it's written for an 11-string instrument and the SNES only has 8 audio channels?


---

## 12 | Codex update

I’ll check the novel’s description of the instrument and the SNES audio hardware, since the number of strings and the number of simultaneous notes are two different constraints.

---

## 12 | Codex

I'd build a **virtual Antagonistic Undecagonstring inside the SNES sound processor**, complete with eleven independently modeled strings, two bows, sympathetic resonance, and pedal damping.

And I'd exploit a very important distinction.

**The SNES has eight hardware sample-playback channels. It doesn't have an eight-note acoustic limit.**

A single sample can contain an entire orchestra.

## First, what does the instrument actually sound like?

In *The Hydrogen Sonata*, T. C. Vilabier's composition is formally titled *26th String-Specific Sonata for an Instrument Yet to Be Invented*, MW 1211.

The instrument subsequently constructed to play it has:

- Eleven strings.
- Two bows.
- Two damping pedals.
- A massive resonating body.
- Four arms required for the intended performance.
- Bowed and occasionally plucked articulation.

The composition is also exceptionally dissonant, difficult and almost entirely devoid of conventional melody. Banks described it as a satire of atonal music, according to [research discussing his musical influences](https://bura.brunel.ac.uk/bitstream/2438/14388/1/FulltextThesis.pdf#page=230).

I haven't found a canonical playable score, so we'd be composing an original realization of the fictional work.

## Method 1 — Eleven virtual strings across eight physical voices

The simplest solution is dynamic voice allocation.

An eleven-string instrument doesn't necessarily have all eleven strings sounding independently at every instant.

We maintain eleven virtual string states in software and assign the eight hardware voices according to musical activity.

| DSP voice | Typical assignment |
|---|---|
| 1 | Lowest active bass string |
| 2 | Second bass string |
| 3 | Left bow, principal string |
| 4 | Left bow, secondary string |
| 5 | Right bow, principal string |
| 6 | Right bow, secondary string |
| 7 | Plucked notes and harmonics |
| 8 | Sympathetic resonance |

As strings decay or become damped, their channels become available for other strings.

The assignment would change continuously throughout the performance.

## Method 2 — Sample multiple strings together

This is where the SNES's sample-based architecture becomes an advantage.

Suppose we record or synthesize two strings being bowed simultaneously and encode the result as a single BRR sample.

The DSP plays both pitches through one voice.

| Channel | Strings |
|---|---|
| 1 | Strings 1 and 2 |
| 2 | Strings 3 and 4 |
| 3 | String 5 |
| 4 | String 6 |
| 5 | String 7 |
| 6 | String 8 |
| 7 | String 9 |
| 8 | Strings 10 and 11 |

**All eleven strings are genuinely audible simultaneously.**

The limitation is that the paired strings share playback pitch, amplitude envelope and panning unless we substitute another sample.

We could prepare different combinations for specific passages.

## Method 3 — Exploit sympathetic resonance

This is particularly appropriate for an enormous alien string instrument.

When you play one string on a sufficiently resonant instrument, other undamped strings can vibrate sympathetically.

We could synthesize that behavior into the samples themselves.

For example, when the lowest string is bowed, its sample could contain:

- Its fundamental frequency.
- Its natural overtones.
- Bow friction.
- Body resonance.
- Weak vibrations from the other ten strings.
- Slightly detuned sympathetic harmonics.

One DSP channel would consequently produce an acoustic event involving the entire instrument.

We could prepare different sample sets corresponding to the damping pedals.

## Method 4 — Build a physical model of the fictional instrument

Rather than using ordinary orchestral string samples, I'd synthesize the instrument offline using physical modeling.

Each string would have parameters describing:

- Length.
- Tension.
- Linear mass density.
- Stiffness.
- Damping.
- Bow pressure and velocity.
- Coupling to the resonating body.

The approximate fundamental frequency of each string would follow:

\[
f=\frac{1}{2L}\sqrt{\frac{T}{\mu}}
\]

We could deliberately design an instrument with unusual overtone relationships and unstable interactions between strings.

### My proposed tuning

Since we're inventing the instrument's acoustic characteristics, I'd experiment with an eleven-note equal division of the octave, giving each step approximately 109.09 cents.

| String | Frequency |
|---|---:|
| I | 55.00 Hz |
| II | 58.58 Hz |
| III | 62.39 Hz |
| IV | 66.45 Hz |
| V | 70.77 Hz |
| VI | 75.37 Hz |
| VII | 80.27 Hz |
| VIII | 85.49 Hz |
| IX | 91.05 Hz |
| X | 96.97 Hz |
| XI | 103.28 Hz |

That's an experimental starting point. I'd also test spreading the strings across multiple octaves using that temperament.

It would sound distinctly unfamiliar to ears accustomed to twelve-tone equal temperament.

The strings could then be stopped at different positions to produce an enormous range of additional pitches.

## Method 5 — Make the SPC700 perform software mixing

The SNES audio subsystem contains:

- An SPC700 processor running at approximately 1.024 MHz.
- 64 KiB of dedicated audio RAM.
- Eight DSP voices.
- Hardware envelopes.
- Stereo panning.
- An echo system with an eight-tap FIR filter.

[SNES audio hardware reference](https://snes.nesdev.org/wiki/S-SMP)

Theoretically, we could software-mix additional virtual voices into a dynamically generated BRR buffer.

However, the SPC700's processing budget is extremely tight, and BRR encoding adds further computational expense.

I'd investigate it as an experimental technique, particularly for low-frequency resonances, rather than make the entire composition depend on it.

## Method 6 — Stream the entire eleven-string performance

This is the nuclear option.

We could physically model all eleven strings on a modern computer, render the complete performance, encode it into BRR, and progressively transfer it from cartridge ROM into the SNES audio RAM.

BRR stores sixteen samples in nine bytes. [BRR format documentation](https://snes.nesdev.org/wiki/BRR_samples)

That gives us the following approximate storage requirements for mono playback:

| Sample rate | Per minute | Five minutes |
|---|---:|---:|
| 8 kHz | 264 KiB | 1.29 MiB |
| 12 kHz | 396 KiB | 1.93 MiB |
| 16 kHz | 527 KiB | 2.57 MiB |
| 22.05 kHz | 727 KiB | 3.55 MiB |
| 32 kHz | 1.03 MiB | 5.15 MiB |

A 16 kHz performance would require approximately 9,000 bytes of compressed audio per second.

That's a meaningful CPU-to-APU communication commitment, but one worth engineering and benchmarking.

No MSU-1. No CD audio. No additional sound hardware.

Just cartridge ROM and the original SNES audio subsystem.

## Method 7 — The hybrid solution I'd actually choose

I'd combine real-time sequencing with pre-rendered acoustic components.

| DSP voice | Function |
|---|---|
| 1 | Live left-bow melody |
| 2 | Live left-bow double stop |
| 3 | Live right-bow melody |
| 4 | Live right-bow double stop |
| 5 | Bass and pedal tones |
| 6 | Plucked strings and harmonics |
| 7 | Pre-mixed sympathetic string ensemble |
| 8 | Pre-mixed resonating body and additional strings |

The music driver would independently track all eleven strings, even when their audible contributions were combined into shared samples.

The SNES would perform much of the composition in real time, with prepared samples handling the most acoustically complex interactions.

---

# And here's how I'd make it part of the Subliming finale

I'd make the limitations of the sound hardware part of the narrative.

### Before Subliming — Eight voices

The music is difficult, abrasive and occasionally beautiful.

There are eleven musical parts competing for eight available channels.

Notes are interrupted. Resonances disappear prematurely. The apparent performer struggles to complete certain passages.

The audience gradually becomes familiar with a recurring musical figure that never quite resolves.

### During Subliming — The impossible performance

As the player makes the third declaration, the music stops.

The SPC700 loads a new sample bank.

The previously incomplete composition resumes.

Through pre-mixed samples and a different voice allocation strategy, all eleven musical lines become audible simultaneously.

The passage that seemed physically impossible is finally performed.

### Within the Sublime — Eleven dimensions of sound

Each virtual string becomes associated with one dimension of the mathematical projection.

As the eleven-dimensional hypercube rotates through its 55 coordinate planes, corresponding pairs of strings interact.

There are exactly:

\[
\binom{11}{2}=55
\]

unique pairs of eleven strings.

And exactly:

\[
\binom{11}{2}=55
\]

independent coordinate planes of rotation in eleven-dimensional space.

**That's the connection I'd build the entire composition around.**

Every elementary rotation of the hypercube corresponds to a particular musical relationship between two strings.

Every musical relationship has a visible geometric counterpart.

The graphics and music become two representations of the same underlying mathematical structure.

---

## The final chord

All eleven strings sound together.

One by one, the eight physical DSP voices are released, leaving only the echo buffer.

The display fades back to the empty city.

The last trace of the instrument disappears.

And somewhere in the technical credits:

```text
       THE HYDROGEN SONATA
               MW 1211

          11 VIRTUAL STRINGS
           8 PHYSICAL VOICES
           2 VIRTUAL BOWS
           1 SPC700

           55 INTERVALS
           55 ROTATION PLANES

           NO ENHANCEMENT CHIPS
```

There is something wonderfully appropriate about realizing a fictional composition written for an instrument that didn't yet exist, on a real instrument that was never designed to play it.

---

## 13 | You

Tell the main chat to incorporate all of this into the Mode 11 finale, playing The Hydrogen Sonata on the stock SNES with 11 virtual strings across 8 voices and synchronizing the 55 string pairs with the 55 planes of rotation.


---

## 13 | Codex update

I’ll send the main chat the eleven-string arrangement, the 55-pair synchronization plan, and a way to verify that the music and geometry stay in sync.

---

## 13 | Codex

Sent the complete musical and technical brief to the main chat.

**The Hydrogen Sonata — MW 1211**

- 11 virtual strings across 8 physical DSP voices.
- Two virtual bows and damping pedals.
- 55 string pairs synchronized with 55 rotation planes.
- An original realization of the fictional composition.
- All eleven strings sounding together during the final chord.

The music and eleven-dimensional geometry will share a single mathematical score, with synchronization requested for emulator verification.

All on stock SNES hardware. No enhancement chips.

---

## 14 | You

Save this side conversation in full as a file (which one should I?)

