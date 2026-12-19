# Review guide â€¢ spoilers

For an unprompted reaction watch the performance before reading the design archive. If reviewing via an AI assistant, distinguish code inspection from execution and include filenames, labels or timestamps for each finding. A good review can disagree with the archived conversation.

## Start with a question

* Which cuts feel driven by the music? Does the wait at sunset create anticipation or stall the piece? Compare staying with leaving.
* Can a stock machine sustain the DMA transfers and scanline effects during the busiest scenes? Check the worst frame, including interrupt work. Watch for tearing, missing sprites, missed inputs and audio dropouts.
* Can you break the painter order by holding a model and moving the camera? Isolate a controller sequence that shows the error.
* Do the edits survive switching views? Check the edges of the packed grid and whether the fluid update depends on traversal order.
* Does the pitch pairing read as a musical gesture? The test checks command timing and raster identity. Listening and measuring actual DSP onsets are separate work.

## Code map

| File | What to inspect |
| --- | --- |
| [build.py](../build.py) | Asset generator, ROM layout and Python emitter for 65816 code. Search for rot, partial, track, project11, brr and cuts. The SPC700 driver is generated here too. |
| [ten.s](../ten.s) and [ten.cfg](../ten.cfg) | Assembled entry points, packed world, simulation, projections and linker layout |
| [light.inc](../light.inc) | Optical experiments, material lighting and tiny progressive tracers |
| [ending.inc](../ending.inc) | City, choice, cue dispatch, palette and finale |
| [score.s](../score.s) | CPU-side title and vertical blank sequencer. The show waits for score row 17 after 16 title rows. |
| [extra.py](../extra.py) and [verify.py](../verify.py) | ctypes emulator harness. The wrapper consumes the setup prefix of an older capture script and substitutes the ROM name. Run the commands in the guide. |

## Evidence from this build

[First performance log](../evidence/runlog) · [Second performance log](../evidence/staylog) Â· [Regression log](../evidence/reglog) Â· [Renderer timings](../evidence/metrics.json) Â· [Pairs](../evidence/pairs.csv) Â· [Rotation audit](../evidence/rotation-audit.csv) Â· [Cue frames](../evidence/cue_frames.json)

Both performance logs are from 0.2.0. The broader gallery regression log and rendering measurements are retained from 0.1.0.

Each timing row gives the scene ID, emulated refresh count, observed update count and updates per second. Screen recording skips alternate refreshes in the performance. Use the ROM for temporal effects. The source at the tag is the unpacked build snapshot with explanatory material. Generated outputs can be reproduced in a disposable checkout using the [guide](../Guide.md).

[Scene-by-scene assessment](../Implementation-review.md)

![Polygon gallery in Snes9x](images/Live9.png)
