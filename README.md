# The Sublime: Some Additional Modes

![The opening title on SNES](docs/images/title.png)

**Experimental SNES demo Â· Work in progress Â· Feedback welcome**

What else could you make the Super Nintendo do after Mode 7? This started as a tour of the eight background modes and turned into an experiment in how far the same hardware could carry that question. Some sequences work better as technical studies than as finished scenes. Iâ€™m sharing this build so people can play it, read the code and tell me where the idea comes through.

[**Watch the performance**](https://github.com/ImperishableNEET/the-sublime-snes/releases/download/v0.2.0-experimental/Performance.mp4) Â· [**Download the ROMs and guides**](https://github.com/ImperishableNEET/the-sublime-snes/releases/download/v0.2.0-experimental/Cartridges.zip) Â· [All recordings and source](https://github.com/ImperishableNEET/the-sublime-snes/releases/tag/v0.2.0-experimental)

## First viewing

Run **Performance.sfc** in NTSC mode with stereo sound and a controller in port 1. Let the demo play until it asks you to choose. Give the last shot time. The first recording runs 4 minutes 46 seconds. For a second viewing, [watch the other choice](https://github.com/ImperishableNEET/the-sublime-snes/releases/download/v0.2.0-experimental/Stay.mp4) or try B on the controller. Expect fast motion and high contrast.

**TheSublime.sfc** is the interactive gallery. Left and Right switch scenes, Start holds the animation and Select jumps to Mode 7. Sound begins later in this edition. **Live9.sfc** jumps straight to the software polygon renderer.

Each cartridge is a standalone 4 MiB FastROM LoROM targeting an ordinary SNES. No expansion chips or external soundtrack. Tested in Snes9x. Real hardware testing is open.

## Review this build

[Open an issue](https://github.com/ImperishableNEET/the-sublime-snes/issues/new) with a timestamp or scene, what you saw or heard, and what you expected. For a hardware report please include the console region, cartridge or emulator version, ROM name and input sequence. For an artistic review, a useful starting point is the first moment your attention wandered.

* [Playing, building and recording](Guide.md)
* [Technical review guide for people and AI assistants](docs/Review.md)
* [Secret controls](Secrets.md) and [implementation limits](Implementation-review.md) **contain spoilers**
* [Design conversations, earlier review and references](docs/References.md) **contain full spoilers**

## Credits

In memory of **Iain M. Banks**. His final Culture novel, ***The Hydrogen Sonata*** (2012), inspired certain aspects of this demo.

Concept, direction and selection by **Imperishable_NEET**. Developed with OpenAI Codex, which generated the implementation, procedural art, original music and automated tests under that direction. The design conversations preserve the division between prompts, proposals and the shipped experiment.

Thanks to **Claude (Anthropic)** for the review that led to clearer lettering, a moving sunset and a shorter polygon sequence, and for suggesting a second viewing with B.

This is an independent, unofficial homebrew project. No competition entry or hardware certification is implied.

## License

[MIT License](LICENSE) · Copyright © 2026 ImperishableNEET.

The MIT License covers the entire original project, including the source code, ROMs, music, sound recordings, artwork, videos and documentation. The music and artwork use the same MIT terms as the code. Third-party material remains subject to its own terms.
