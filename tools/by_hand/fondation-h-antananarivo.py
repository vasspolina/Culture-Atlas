"""Fondation H, Rue Refotaka, Ambatomena, Antananarivo (built 1912 to 1924 for the colonial Direction des Postes et
Telegraphes; restored and extended by Architecture Otmar Dodel, 2021 to 2023; opened April 2023).

The record's pin (-18.9142, 47.5255) is in Ambohidahy, about 680 m south. The foundation's visit page gives the plus
code 3GRF+PVV on Rue Refotaka, which decodes to -18.90814, 47.52467. OpenStreetMap has no outline there. The Esri
satellite view shows a group of brick-red and tiled roofs on the south side of the street, one of them carrying a
field of solar panels (the foundation's site says the building runs on rooftop solar), with a long flat-roofed hall
under strip skylights behind it (the rear extension with 8 m ceilings the site describes). The main block is at about
-18.9080, 47.5244.

Sources: the architects' rendering of the street front (The Art Newspaper France, 8 December 2022) and a photograph of
the front (The Art Newspaper, 4 May 2023): a two-storey brick front under a balustraded parapet, a scrolled central
pediment lettered "Repoblika Malagasy", a two-storey veranda at its west corner, and to the east, beyond a low
glazed link, a hipped two-storey pavilion. The interior photograph from the same article shows
the extension's tall hall with clerestory light. Published: the dates, the 2,200 m2 floor area and the 8 m ceilings
of the extension. Estimated: every plan dimension (read from the satellite view, Esri World Imagery at zoom 19) and
every height (scaled from the rendering: eaves about 10.5 m, the parapet 12.2 m, the pediment about 14.6 m). West of
the main block a long tiled range wraps a garden court; it is left out, since nothing found says it belongs to the
foundation (the 2,200 m2 is about what the parts drawn here hold on two floors).

`along` runs east-south-east along Rue Refotaka (bearing 117); `out` runs away from the street, south-south-west. The
street front stands at out = -9.5; the main block is along = -39 to -17, the eastern wing -12 to -1.5 around a
small court, the extension behind them at out = 17.5 to 27.
"""


def draw(h):
    s = h.site(117, -18.90814, 47.52467)
    part = h.part
    box = s.box
    p = []
    # The main block, the old post office, under a low hipped roof (the solar panels are on its east slope).
    p.append(part(box(-39, -17, -9.5, 10.5), 0, 14.0, 3.5, 'hipped'))
    # Its street front rises above the eaves as a balustraded parapet, with the scrolled pediment a little east of centre.
    p.append(part(box(-35, -17, -10.0, -9.0), 0, 12.2))
    p.append(part(box(-27, -22, -10.2, -9.2), 12.2, 14.6, 1.2, 'gabled'))
    # The two-storey veranda at the west corner, with its lean-to roof.
    p.append(part(box(-39, -35, -10.0, -1), 0, 10.0, 1.2, 'skillion'))
    # East of it, beyond a low glazed link: the lower wing, wrapped round a small court. Its street range is the hipped
    # two-storey pavilion of the rendering; then an east range and a long south range.
    p.append(part(box(-17, -12, -3, 2), 0, 6.5))
    p.append(part(box(-12, -1.5, -5, 2), 0, 11.5, 3.0, 'hipped'))
    p.append(part(box(-6, -1.5, 2, 10.5), 0, 11.5, 2.5, 'hipped'))
    p.append(part(box(-31, -1.5, 10.5, 17.5), 0, 11.5, 3.0, 'hipped'))
    # The 2023 extension behind: a tall flat-roofed hall under strip skylights.
    p.append(part(box(-33, -2, 17.5, 27), 0, 9.0))
    for a in range(-31, -3, 5):
        p.append(part(box(a, a + 3.5, 19.0, 25.5), 9.0, 10.0, 1.0, 'gabled'))
    outline = [(-39, -10), (-17, -10), (-17, -3), (-12, -3), (-12, -5), (-1.5, -5), (-1.5, 17.5), (-2, 17.5),
               (-2, 27), (-33, 27), (-33, 17.5), (-31, 17.5), (-31, 10.5), (-39, 10.5)]
    # Its mark on the map: the street front, the pediment with its oculus over the balustrade and two floors of windows.
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '#.#.###.#.#',
            '###########',
            '#.........#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Rue Refotaka a little from the west, as in the rendering and the photograph: the camera looks south.
    return {'o': [s.ring(outline)], 'p': p, 'v': 190, 'g': mark}
