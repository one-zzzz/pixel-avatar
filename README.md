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

**Claude Code:** run this, then start a new session.

```
git clone https://github.com/one-zzzz/pixel-avatar "$HOME/.claude/skills/pixel-avatar"
```

**Claude app:** download [pixel-avatar.zip](https://github.com/one-zzzz/pixel-avatar/releases/latest/download/pixel-avatar.zip) and upload it where you manage your skills.

It needs Python 3.10 or newer, and no other packages.

## More skills

- [tidy-folder](https://github.com/one-zzzz/tidy-folder): sort a messy folder, with a plan first and an undo
- [repo-privacy-check](https://github.com/one-zzzz/repo-privacy-check): find leaked keys and emails in a git repository
- [subtitle-fix](https://github.com/one-zzzz/subtitle-fix): fix late, drifting or broken .srt subtitles
- [find-an-issue](https://github.com/one-zzzz/find-an-issue): find open source issues nobody has taken

## Tests

```
python -m unittest discover tests
```

## License

[MIT](LICENSE)
