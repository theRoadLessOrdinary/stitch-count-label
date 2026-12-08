#!/usr/bin/env python3
"""Stitch Count Label.

Counts the stitches Ink/Stitch makes for the selected objects (its own CSV
export, run on the selection only) and writes the count as sans-serif text
just above and to the left of the selection.
"""

import csv
import io
import os
import subprocess

import inkex
from inkex import TextElement

HERE = os.path.dirname(os.path.abspath(__file__))
INKSTITCH = os.path.join(os.environ.get('XDG_CONFIG_HOME') or os.path.expanduser('~/.config'), 'inkscape', 'extensions', 'inkstitch', 'bin', 'inkstitch')  # extension folders are symlinks, so HERE is not the extensions dir

LABEL_SCREEN_PX = 14      # text height on screen at the current zoom
OFFSET_SCREEN_PX = 4      # gap between the selection's corner and the text


class StitchCountLabel(inkex.EffectExtension):

    def count_stitches(self):
        ids = [f'--id={el.get_id()}' for el in self.svg.selection.values()]
        try:
            result = subprocess.run(
                [INKSTITCH, '--extension=output', '--format=csv', *ids,
                 self.options.input_file],
                capture_output=True, text=True, timeout=600)
        except FileNotFoundError:
            raise inkex.AbortExtension(f'Ink/Stitch was not found at {os.path.normpath(INKSTITCH)}')
        for row in csv.reader(io.StringIO(result.stdout)):
            if len(row) >= 3 and row[0] == '>' and row[1] == 'COMMAND_STITCH':
                return int(row[2])
        if 'COMMAND_END' in result.stdout:
            return 0
        detail = (result.stderr or '').strip().splitlines()
        raise inkex.AbortExtension(
            'Ink/Stitch did not return a stitch count.'
            + (f'\n\n{detail[-1]}' if detail else ''))

    def zoom(self):
        """Screen pixels per user unit at the current zoom, or None."""
        try:
            zoom = float(self.svg.namedview.get('inkscape:zoom'))
        except (TypeError, ValueError):
            return None
        # The namedview stores the zoom as screen px per px.
        return zoom / self.svg.unittouu('1px')

    def effect(self):
        if not self.svg.selection:
            raise inkex.AbortExtension('Select the embroidery objects to count first.')
        stitches = self.count_stitches()
        if stitches == 0:
            raise inkex.AbortExtension('Ink/Stitch makes no stitches from the selection.')

        zoom = self.zoom()
        size = LABEL_SCREEN_PX / zoom if zoom else self.svg.unittouu('4mm')
        gap = OFFSET_SCREEN_PX / zoom if zoom else self.svg.unittouu('1mm')
        bbox = self.svg.selection.bounding_box()
        x, y = bbox.left - gap, bbox.top - gap

        layer = self.svg.get_current_layer()
        x, y = (-layer.composed_transform()).apply_to_point((x, y))

        text = TextElement()
        text.text = f'{stitches:,} stitches'
        text.set('x', f'{x:.4f}')
        text.set('y', f'{y:.4f}')
        text.set('xml:space', 'preserve')
        text.style = {
            'font-family': 'sans-serif',
            'font-size': f'{size:.4f}px',
            'line-height': '1.25',
            'text-anchor': 'end',
            'text-align': 'end',
            'fill': '#000000',
            'stroke': 'none',
        }
        layer.add(text)


if __name__ == '__main__':
    StitchCountLabel().run()
