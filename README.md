# pixel-avatar

[![Tests](https://github.com/one-zzzz/pixel-avatar/actions/workflows/tests.yml/badge.svg)](https://github.com/one-zzzz/pixel-avatar/actions/workflows/tests.yml)

A skill for [Claude](https://claude.com). Draw pixel-art profile pictures as real PNG files, in several colors.

> "Make me a pixel ghost pfp"

Claude writes the picture as a grid of letters, and a small script turns it into clean PNG files. You get every color set at once, plus a preview of how each looks in a round frame and at small size.

<p align="center"><img src="docs/example.png" width="600" alt="A pixel ghost in three color sets"></p>

This ghost is [examples/ghost.json](examples/ghost.json). Change the letters or the colors and draw it again:

```
python scripts/pixels.py examples/ghost.json output
```

It warns you when part of the drawing would be cut off by a round frame.

## Install

**Claude Code, as a plugin:**

```
/plugin marketplace add one-zzzz/claude-skills
/plugin install pixel-avatar@one-zzzz-skills
```

**Claude Code, by hand:**

```
git clone https://github.com/one-zzzz/pixel-avatar ~/.claude/skills/pixel-avatar
```

**Claude app:** download this repository as a zip and upload it where you manage your skills.

It needs Python 3.10 or newer, and no other packages.

## Tests

```
python -m unittest discover tests
```

## License

[MIT](LICENSE)
