# The Sublime: Some Additional Modes

A Super Nintendo Demonstration

## First viewing

Load **Performance.sfc** in an NTSC SNES emulator with a standard controller in port 1 and stereo audio enabled. Let the title clear by itself. The opening follows the music automatically. When the clock stops, press **A three separate times** or choose **B** to stay. Let the morning linger for both lines. Left and Right pan the camera. Reset to start the performance again.

**Performance.mp4** is the complete 4 minute 46 second capture with controller input for the three declarations. B is worth a second run. **Stay.mp4** records that choice. Performance.flac contains the first recording’s stereo console audio, including the silences. The video keeps every other refresh, so alternating patterns and fine colors are best seen on the ROM. Expect fast motion and high contrast.

## Explore

**TheSublime.sfc** is the interactive edition. It includes the complete gallery, the secret progression and the same ending. Audio begins in the finale here. Use Left and Right to change scenes, Start to hold or resume, Select to jump to Mode 7 and Up or Down to step the motion. Hold carries across scene changes. The performance is a selection from this larger program.

The separate Secrets.md contains the doors and chapter controls. Implementation-review.md gives away the ending as well. The other short recordings isolate individual sequences.

## Build

Each .sfc is a standalone 4 MiB unheadered NTSC FastROM LoROM. No enhancement chip, external track, extra RAM or save file is needed. All testing was in Snes9x via its libretro core. Physical console timing remains unverified.

Extract Source.zip. Tested with Python 3.11, numpy 2.4.6, Pillow 12.3, Windows Georgia and Consolas Bold fonts, and ca65.exe and ld65.exe from cc65 V2.19 Git 0264732 in a local bin directory. Run in the extracted directory.

    python build.py
    python build.py --direct
    python build.py --show

These produce TheSublime.sfc, Live9.sfc and Performance.sfc respectively. The builder generates the data, machine code, sample bank and score. Font or library changes can affect the output. Tools, fonts and emulator are external dependencies.

For the optional capture suite put snes9x_libretro.dll beside verify.py, put ffmpeg on PATH and create a sibling outputs directory for video. Use a scratch directory since the scripts overwrite their generated captures. The test logs and cue data are included.

    python regression.py
    python features.py
    python verify.py bench
    python verify.py world
    python checkending.py stay
    python checkending.py
    python performance.py
    python performance.py stay
    ffmpeg -f s16le -ar 32040 -ac 2 -i Performance.pcm -c:a flac Performance.flac
