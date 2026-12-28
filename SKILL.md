---
name: pixel-avatar
description: Design a pixel-art profile picture, icon or logo as a real PNG, in several color sets, with a preview of how each looks in a round frame and at small size. Use this whenever someone wants an avatar, pfp, profile picture, Discord or GitHub icon, favicon or simple pixel logo, or asks to see an existing one in different colors.
---

# Pixel avatar

You draw by writing a grid of letters. The script turns it into clean PNG files, one for each color set, plus a sheet showing them all in a circle, large and small. It needs only Python.

## 1. Pick an idea

Use something about the person: a name, an initial, a pun in the username, what they make. One shape that reads instantly beats a detailed scene, because most people will see it at about 40 pixels.

## 2. Write the design

```json
{
  "grid": [
    "................",
    "......####......",
    "....########....",
    "................"
  ],
  "palettes": {
    "teal":   {".": "#0B1416", "#": "#5CC2B2"},
    "sunset": {".": "#3A1230", "#": "#FF9A5A"}
  }
}
```

Every row must be as long as the number of rows. 16 or 24 squares a side suits most ideas, 32 is for finer shapes. Each letter needs a color in every palette.

What makes it work:

- **Stay inside the circle.** Most sites crop to one, so leave the corners as background. The script warns when something would be cut off.
- **Use 3 to 5 colors.** A main color, a darker one for the shaded edge, one accent and the background.
- **Keep strong contrast** between the main shape and the background, or it disappears at small size.
- **Letters need at least 5 squares of height**, or they turn into other letters.
- For curves, work the squares out with a little Python instead of by eye. A crescent is one circle minus another.

A finished example is in `examples/ghost.json`.

## 3. Draw it and look

```
python scripts/pixels.py DESIGN.json OUTPUT_FOLDER
```

Open `sheet.png` and look at it yourself before showing it. Check the small version first. Fix anything that is unclear, off-center or cut off, then draw it again.

## 4. Show it

Show the sheet with 3 to 6 color sets, recommend one and say why in a sentence. When someone says "same thing, other colors", change only the palettes.

Make original designs. Don't copy a logo or a character that belongs to someone else.
