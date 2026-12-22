"""Dib Bangkok, 111 Soi Sukhumvit 40, Khlong Toei, Bangkok.

A three-storey 1980s concrete warehouse converted into a museum by Kulapat Yantrasast (WHY), with Architects 49;
opened 2025. OpenStreetMap does not map the museum (the warehouse is not drawn there), so the whole layout is taken
from Esri World Imagery (zoom 19, the courtyard with Alicja Kwade's spheres visible) at 0.29 m a pixel, and the
massing from photographs (designboom, Wallpaper*: the polycarbonate-clad warehouse seen from the courtyard, its glass
ground floor, sloping skirt, flat upper wall and five sawtooth skylights facing north; the leaning conical Chapel
clad in mosaic) and from Architectural Record's site description: warehouse down the west edge, entrance at the
north end, reflecting pool and the Chapel in front of the warehouse, a courtyard at the heart, restaurant and roof
terrace on the east flank behind a planted steel palisade, a windowless temporary gallery at the rear, a four-storey
concrete service block at the south-west corner, and James Turrell's cylindrical rooftop tower.

Published: three storeys for the warehouse, four for the service block, 1,400 m2 courtyard, 80 m ground-floor
gallery. Every height is estimated from the photographs (storeys of about 4.5 m; the teeth about 5.5 m tall); the
cone's and the Turrell tower's heights are guesses; plan positions are read off the aerial view (a few metres).
`along` runs north along the warehouse's courtyard face, `out` runs east, from the courtyard's north-west corner.
The open courtyard and the pool are not drawn.
"""

BEARING = 0
LAT, LON = 13.712474, 100.579721     # courtyard's north-west corner, at the warehouse's east face
M = 0.29                             # metres per pixel of the aerial view


def xy(px, py):
    """(along, out) of a pixel of the aerial view (origin pixel 470, 600)."""
    return (round((600 - py) * M, 2), round((px - 470) * M, 2))


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part

    def bx(x0, y0, x1, y1, base, top, roof=0, shape=''):
        a0, o0 = xy(x0, y1)
        a1, o1 = xy(x1, y0)
        return part(s.box(a0, a1, o0, o1), base, top, roof, shape)

    p = []
    # The warehouse: north half (sawtooth end) and south half, read where the aerial view puts their roofs.
    for x0, x1, y0, y1 in ((412, 474, 395, 600), (400, 465, 600, 840)):
        p.append(bx(x0, y0, x1 - 5, y1, 0, 4.5))                 # glass ground floor, set back under the skirt
        p.append(bx(x0, y0, x1 - 2.5, y1, 4.5, 9.0))              # the sloping polycarbonate skirt (stepped)
        p.append(bx(x0, y0, x1, y1, 9.0, 15.5))                   # the flat upper wall
    # North end block with plant on its roof.
    p.append(bx(420, 395, 474, 430, 15.5, 17.5))
    # Five sawtooth skylights, ridges east-west, glazed faces to the north, falling south.
    for i in range(5):
        y0 = 430 + i * 23
        a0, o0 = xy(415, y0 + 23)
        a1, o1 = xy(474, y0)
        p.append([[s.box(a0, a1, o0, o1)], 15.5, 21.0, 5.5, 'skillion', 180, 0])
    # Skylight monitors over the third-floor galleries in the south half.
    p.append(bx(405, 605, 460, 662, 15.5, 17.0))
    p.append(bx(405, 722, 458, 800, 15.5, 17.0))
    # The Chapel: a truncated cone leaning east, from a base of about 16 m to a top of about 6 m.
    ba, bo = xy(484, 550)
    ta, to = xy(495, 545)
    n = 6
    for i in range(n):
        f = (i + 0.5) / n
        r = 8.0 - 5.0 * f
        p.append(part(s.circle(ba + (ta - ba) * f, bo + (to - bo) * f, r, 24), round(18.0 * i / n, 2), round(18.0 * (i + 1) / n, 2)))
    # East flank: the restaurant (the planted palisade, a screen, is left out), and the curved canopy round the courtyard.
    p.append(bx(545, 640, 588, 760, 0, 7.5))                     # the restaurant, halfway down the east flank
    p.append(bx(530, 600, 540, 790, 6.5, 7.5))                   # canopy along the courtyard's east side
    ca, co = xy(495, 790)
    p.append(part(s.arc(ca, co, 11.6, 14.5, 90, 270), 6.5, 7.5))  # canopy round its rounded south end
    # Rear: the windowless temporary gallery under the roof terrace, and the four-storey service block.
    p.append(bx(470, 830, 540, 990, 0, 10.0))
    p.append(bx(385, 840, 470, 935, 0, 18.0))
    # James Turrell's cylindrical tower on the rear roof.
    ra, ro = xy(505, 925)
    p.append(part(s.circle(ra, ro, 3.5, 24), 10.0, 22.0))

    a0, o0 = xy(385, 990)
    a1, o1 = xy(596, 395)
    o = [s.box(a0, a1, o0, o1)]
    g = [
        '...........',
        '....#.#.#.#',
        '...##.##.##',
        '.#.########',
        '.##########',
        '.##########',
        '###########',
        '###.......#',
        '###########',
        '...........',
        '...........',
    ]
    return {'o': o, 'p': p, 'v': 250, 'g': g}
