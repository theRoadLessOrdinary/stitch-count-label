# Stitch Count Label

**Made for [Ink/Stitch](https://inkstitch.org) machine embroidery.**

An Inkscape extension that counts the stitches [Ink/Stitch](https://inkstitch.org) makes for the selected objects and writes the count on the canvas as text, such as "12,345 stitches", just above and to the left of the selection.

![Stitch Count Label demo](docs/demo.gif)

Menu: **Extensions > Map's Edge Tools > Embroidery > Info > Stitch Count Label** (extension ID `maps_edge.stitch_count_label`).

## Using it

1. Select the embroidery objects to count.
2. Run **Stitch Count Label**.

- The count comes from Ink/Stitch itself: its CSV export, run on the selection only.
- The text is sans-serif, black, in the current layer. Its size is about 14 screen pixels at the current zoom.
- If Ink/Stitch makes no stitches from the selection, a message says so and nothing is added.

## Requirements

- Inkscape 1.x (developed and used on Inkscape 1.4.4, Flatpak, on Linux; other platforms have not been tried)
- Ink/Stitch installed in a folder named `inkstitch` in the same extensions directory (the tool runs `inkstitch/bin/inkstitch`)

## Install

Copy the files in this repository into a folder of their own inside Inkscape's user extensions directory, then restart Inkscape. To find that directory, open **Edit > Preferences > System** and look at **User extensions**. Typical locations:

| Install type | User extensions folder |
|---|---|
| Linux (native) | `~/.config/inkscape/extensions/` |
| Linux (Flatpak) | `~/.var/app/org.inkscape.Inkscape/config/inkscape/extensions/` |
| macOS | `~/Library/Application Support/org.inkscape.Inkscape/config/inkscape/extensions/` |
| Windows | `%APPDATA%\inkscape\extensions\` |

For example, on native Linux:

```bash
git clone https://github.com/theRoadLessOrdinary/stitch-count-label.git \
    ~/.config/inkscape/extensions/stitch-count-label
```

To uninstall, delete the folder and restart Inkscape.
