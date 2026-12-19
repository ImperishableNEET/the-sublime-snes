# The Sublime • Design and implementation review

The reference is the complete side conversation through exchange 14. User directions in exchanges 03, 05, 07, 09, 11 and 13 set the scope. The later request for real-time polygons governs Mode 9. The hypothetical processors and lists of possible hardware techniques in the replies are proposals. The notes below refer to the actual ROM, including the revised finale.

## Results that matter most

- The nested doors work on controller 1. The full build starts at zero and ends its normal tour before any secret chapter. The direct build starts in 9. Neither adds a Mode 12.
- The 5A22 draws the Mode 9 meshes. The original flipbook gallery is absent. The renderer trades the original illustrated scenes for interactive yaw, pitch and camera distance at approximately 20–60 updates/s. LiveGuide.md lists measured scene times.
- A test dug out the wall in isometric view, walked into its former position and confirmed the empty cell in section. Mode 11 addresses the same cell.
- The first 11-cube camera discarded coordinates 4–11 before projection, so 28 rotation planes could only change the drawing through changes in edge selection. The corrected camera mixes every coordinate into the view. Each cue draws the same 153 edges. The 55 successive rotations changed 618–1,074 pixels each in the 96 × 80 drawing, including the first rotation relative to its starting pose. All 55 rasters matched the corresponding Snes9x output pixels exactly. See rotation-audit.csv.
- Each coordinate pair triggers two SPC700 note commands. The visual and musical schedules share the same ordered axis list. The unskipped test recorded all 55 pairs, 24 refreshes apart. The eight DSP voices now release individually, 12 refreshes apart. The prepared double stops share envelopes. The measured chord contains all eleven fundamentals.
- Both declaration branches, return to morning, exit and replay passed in Snes9x. The palette sweep produced all 32,768 distinct RGB555 values before video compression. Native console operation and exact acoustic onset against the beam remain unmeasured.

## Mode 8 • Exchanges 01–03

| Chapter | What the cartridge does | Where it differs |
|---|---|---|
| Gemini | Odd and even lines counterrotate at fixed parity | Each virtual plane gets half the rows |
| Cathedral | Different perspective functions above and below the horizon | No separate sprite horizon |
| Möbius | Changing window width and reversal of the texture | A ribbon illusion without a topological surface mesh |
| Event Horizon | Row-dependent lens and twist | No general two-dimensional displacement field |
| Orrery | Chord-scaled planet, latitude mapping, sprite ring and moon | One large textured world with painted bands |
| Looking Glass | Disturbed reflected skyline | Separate row transforms share a map |
| Escher | Repeated folds about two creases | No walkable volume |
| Stargate | Expanding distorted aperture and orbiting points | Sparse exterior |
| Inception | Sine-curled skyline | No building geometry |
| Mode 8 | Globe, cloud treatment, twist, water, bridge stripe, aperture, road and reveal | Changes between staged formulas |

## Mode 9 • Exchanges 04–05 and the live-rendering instruction

| Chapter | Live output | Original concept still missing |
|---|---|---|
| Genesis | Complete wireframe cube | Growth from one point |
| Solid State | Culled opaque cube | Morph from wireframe |
| Prism | Dithered faceted bipyramid | Translucency and interpolated lighting |
| Papercraft | Folded diamond | Moving hinges and surface texture |
| Mercury | 32 faces with live normal lighting | Liquid deformation and reflected landscape |
| Monument | Three solid towers | Growth over a Mode 7 landscape |
| Voxel Earth | Rotating 32-triangle terrain | Fogged mountain flyover |
| Assembly | Displaced vertices converge | Hundreds of independent fragments |
| Free Flight | Rotatable ship, moving depth gates, camera adjustment | Unrestricted flight through a navigable world |
| The Impossible Machine | Two rotating solids and a separate lit end card | A working TV showing the demo and connected console reveal |

The CPU uses lookup tables for scalar arithmetic, raster masks and draw routines. No general near-plane clipper or depth buffer was found. Object ordering uses coarse view sectors. The stock PPU window and textured-quad ideas were alternatives to the chosen rasterizer.

## Mode 10 • Exchanges 06–07

| Chapter | Implemented | Simplification |
|---|---|---|
| Genesis | Progressive reveal of a region | No recursive subdivision or rotation |
| Anatomy | Mechanical cross-section and selectable elevation | Fixed machine |
| Geode | Excavatable crystal shell | No internal optical simulation |
| Strata | Cutaway through turf, sediment, caverns and lava | Manual traversal |
| The Living City | Generated editable tower district | No moving vehicles or growth sequence |
| Deluge | Editable barrier and local water motion | No reservoir pressure or global flow solver |
| Atmosphere | High cloud cells | No volumetric storm ascent |
| The Excavator | Walk, turn, dig, place and blast | Four headings and a single-level raycast |
| Alchemy | Local material rules in shared WRAM | Small update volume and directional rules |
| The Universe Within | Cuts between addresses in the same volume, then the palette joke | No continuous multi-scale zoom |

## Mode 11 • Exchanges 08–09

| Chapter | Implemented | Simplification |
|---|---|---|
| Fiat Lux | A reveals the relief and the player can turn the light | Directional palettes |
| The Hall of Mirrors | Normal-indexed reflective surface | No four-material selector |
| Eclipse | Moving eclipse | Baked fields |
| Cathedral of Glass | Animated stained glass | Baked, without particle shafts |
| Prism | Three grid paths, source adjustment and mirror reversal | No free placement, sensors or general ray intersections |
| Abyss | Caustic field and moving bright spot | No flashlight or active refraction |
| Cornell Box | Colored room and moving illumination | Baked, no component switches |
| Raystorm | Two-sphere orthographic tracer, one reflection, ground shadow, movable camera | Counts rays, tests, bounces and passes rather than elapsed time and completed pixels |
| Convergence | Random diffuse secondary paths with RGB sums | One bounce and a 32-pass cap |
| Let There Be Light | Opening the shared wall changes the cave illumination | Symbolic response without a linked crystal, pool and machine |

## The nine movements • Exchanges 10–13

1. **The Last Evening.** The 45-second sunset, two people, train, fountain and clock use original pixel art. The city is separate from the editable volume.
2. **The Presences.** Stars appear in the sky and water. Architectural contradictions, mountain and delayed building reflections are absent.
3. **The Declaration.** Three separate A presses or the B choice. The second note does not isolate a physically modeled bowed string.
4. **The Fold.** A prepared, row-staggered XW projection changes the silhouette. No separate lingering reflection.
5. **What Remains.** The train, fountain, bench and interrupted music carry the absence. The view stays local. No restaurant or orchestra sequence.
6. **Dimensions.** Live affine lattice and interleaved transforms lead to the prepared 11-cube. The full 3D-to-11D progression, recursive voxel interiors and impossible ray-traced worlds remain conceptual.
7. **Beyond the Palette.** A temporal color enumeration and the requested exhaustion message. No layered projection montage.
8. **The Impossible Chord.** Three two-pitch samples and five singles, staged releases and DSP echo. The player hears an original realization. The engine does not maintain eleven physical string models, two bows, pedal states, coupled resonance or a physical resonating body. It uses two synthesized timbres, rotating voice allocation and prepared chord samples.
9. **Return to the Real.** Morning, a small sleeping animal, limited camera pan and both delayed closing lines. Staying leaves a witness visible. The two choices share the projection and closing text.

For verification, the source package includes the geometry and cue tables, the full console program, controller scripts and the emulator comparison. Timings and observations are specific to this build and emulator.
