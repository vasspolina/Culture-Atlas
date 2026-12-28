"""Glebe House and Gallery, Churchill, County Donegal: the red two-storey house with its slate hipped roof, and the white former
farm buildings round the gravel court beside it, where visitors enter the gallery.

Plan: OpenStreetMap's outlines; roof shapes from the aerial (Esri, six dates), which shows hips on all four sides of the house round a
small flat in the middle. Heights are estimated from photographs of the house's front and garden sides and of the court, against the
doors and windows: house 5.8 m to the eaves and 8.6 m to the top, west range 5 and 7.4 m, the low ranges about 2.7 and 5 m.
A guess: the south range's wing, seen only from above. Left out: chimneys, the iron verandah, the glass porch and the ruined shed.
`along` runs east-south-east (bearing 111.4) with the front of the house, `out` runs south-south-west to the garden.
"""


def draw(h):
    s = h.site(111.4, 55.00414, -7.90333)
    p = [h.part(s.box(23, 37, -13, 1.2), 0, 5.8),                                  # the house, then its roof
         h.part(s.box(23, 37, -13, -6), 5.8, 8.6, 2.8, 'hipped'),
         h.part(s.box(23, 37, -5.8, 1.2), 5.8, 8.6, 2.8, 'hipped'),
         h.part(s.box(26.5, 33.5, -9.5, -2.3), 5.8, 8.5)]
    for a0, a1, d in ((23, 26.5, 291.4), (33.5, 37, 111.4)):
        q = h.part(s.box(a0, a1, -9.5, -2.3), 5.8, 8.6, 2.8, 'skillion')
        q[5] = d
        p.append(q)
    p += [h.part(s.box(-16.2, -9.6, -26.4, -1.9), 0, 7.4, 2.4, 'gabled'),          # two-storey west range
          h.part(s.box(-22.5, 5.4, -33.2, -26.4), 0, 5, 2.3, 'gabled'),            # north range
          h.part(s.box(-9.6, 6, -1.9, 3.7), 0, 4.8, 2.1, 'gabled'),                # south range
          h.part(s.box(-1.7, 6, 3.7, 9.4), 0, 4.8, 2.1, 'gabled')]
    p[-1][5] = 111.4                                                               # its ridge runs away from the court
    o = [s.box(23, 37, -13, 1.2),
         s.ring([(-22.5, -33.2), (5.4, -33.2), (5.4, -26.4), (-9.6, -26.4), (-9.6, -1.9), (6, -1.9), (6, 9.4), (-1.7, 9.4),
                 (-1.7, 3.7), (-9.6, 3.7), (-9.6, -1.9), (-16.2, -1.9), (-16.2, -26.4), (-22.5, -26.4)])]
    return {'o': o, 'p': p, 'v': 228, 'g': [
        '...#####...',
        '..#######..',
        '.#########.',
        '###########',
        '.#########.',
        '.#.##.##.#.',
        '.#########.',
        '.####.####.',
        '.#.##.##.#.',
        '.####.####.']}
