"""Bangkok Art and Culture Centre, 939 Rama I Road, Pathum Wan (Robert G. Boughey and Associates, opened 2008).

The ground is OpenStreetMap's outline (way 48966995, tagged with the centre's name, nine levels): a block on the
northwest corner of the Pathum Wan intersection whose southeast side is one curve, a circle of about 52 m radius with
its middle just north of the block. The massing comes from photographs on Wikimedia Commons ("BKK Art and Culture
Centre.jpg", from the skywalk to the southeast; "BangkokACC090504a.jpg", from under the BTS line on Rama I;
"Bangkok Art and Culture Centre.jpg", the curved front from the skywalk): a white curved drum facing the junction,
with a low podium, a recessed glazed floor, a tall blank curved wall and a glazed band under its roof; behind it the
round drum of the atrium (the spiral of ramps inside) and a lower part-drum beside it, both with gold rims; and on
the west a square tower under a louvred sunshade. No heights are published (nine floors per OpenStreetMap and
listings): every height here is estimated from the photographs at about 4.5 m a floor, the curved wall to 37 m,
the atrium drum to 45 m, the tower's sunshade to 47 m. Plan positions are taken from the mapped outline.
`along` runs east and `out` runs south, in metres from the pin; e and n below are metres east and north.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):                         # (east, north) -> ring
        return s.ring([(e, -n) for e, n in pts])

    def circle(e, n, r, k=36):
        return s.circle(e, -n, r, k)

    cx, cy, R = -6.9, 38.4, 52.2           # the circle of the curved front
    a0, a1 = math.radians(-86.0), math.radians(-17.5)

    def drum(inset, west=-5.0):
        """The curved block, its front pulled in by `inset`: the arc, the north edge, back along the west side."""
        r = R - inset
        pts = []
        for i in range(19):
            t = a0 + (a1 - a0) * i / 18
            e, n = cx + r * math.cos(t), cy + r * math.sin(t)
            if e >= west:
                pts.append((e, n))
        pts += [(cx + r * math.cos(a1), 24.0 - inset * 0.2), (8.1, 28.6), (west, 30.6)]
        return ring(pts)

    p = []
    # The podium: the whole mapped ground, one high ground floor and a mezzanine.
    outline = [(-23.1, 33.9), (-26.1, 16.7), (-32.0, -18.7), (-7.7, -22.8), (-4.9, -23.3), (-3.2, -13.8), (1.6, -13.1),
               (11.8, -10.2), (20.3, -5.9), (32.2, 3.6), (39.3, 13.5), (42.7, 22.8), (8.1, 28.6), (-1.3, 30.2)]
    p.append(part(ring(outline), 0, 11.0))
    # The curved drum: a recessed glazed floor, the tall blank wall, the glazed band set back under the roof.
    p.append(part(drum(4.0), 11.0, 15.5))
    p.append(part(drum(0.0), 15.5, 33.0))
    p.append(part(drum(1.8), 33.0, 37.0))
    # The back of the block between the drum and the tower, at the drum's height.
    p.append(part(ring([(-26.1, 16.7), (-23.1, 33.9), (-5.0, 30.6), (-5.0, 8.0), (-12.0, 8.0), (-12.0, 16.0)]), 11.0, 37.0))
    # The west tower on Rama I, its glazed top floor, and the louvred sunshade over it, wider than the tower.
    tower = [(-32.0, -18.7), (-7.7, -22.8), (-4.9, -23.3), (-3.6, -16.0), (-5.0, 8.0), (-12.0, 8.0), (-12.0, 16.0), (-26.1, 16.7)]
    p.append(part(ring(tower), 11.0, 38.0))
    p.append(part(ring([(-30.5, -16.5), (-6.5, -20.5), (-6.0, 6.0), (-26.0, 9.5)]), 38.0, 43.0))
    p.append(part(ring([(-33.5, -20.5), (-3.0, -25.0), (-3.5, 9.0), (-28.0, 12.5)]), 46.0, 47.0))
    # The atrium's drum above the roof, and the lower part-drum beside it to the east, each with a rim.
    p.append(part(circle(4.0, 13.0, 11.5), 37.0, 44.3))
    p.append(part(circle(4.0, 13.0, 11.9), 44.3, 45.0))
    p.append(part(circle(15.0, 15.0, 8.5), 37.0, 41.0))
    # The northeast corner on Phaya Thai, raised a little behind the front's glazed band (gold edge).
    p.append(part(ring([(30.0, 17.0), (41.5, 19.5), (42.7, 22.8), (28.0, 25.2)]), 37.0, 39.5))

    o = ring(outline)
    # The front from the junction: the tower and sunshade at left, the atrium drum over the wide curved wall.
    mark = ['#####......',
            '.###..###..',
            '.###.#####.',
            '.##########',
            '.##########',
            '.##########',
            '.##########',
            '.###.......',
            '.##########',
            '.##########',
            '.#.#.#.#.##']
    # The camera stands at the Pathum Wan junction, southeast of the curve, and looks northwest at it.
    return {'o': [o], 'p': p, 'v': 320, 'g': mark}
