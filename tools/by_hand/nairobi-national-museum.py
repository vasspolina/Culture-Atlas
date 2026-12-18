"""Nairobi National Museum, Museum Hill (opened 1930 as the Coryndon Museum; rebuilt and extended 2005 to 2008, with a
visitors' centre by Triad Architects).

OpenStreetMap names the old museum block (way 95122002) as a single flat outline, about 48 by 42 m, with a small circle
at its south-east corner for the tower. Here the block is drawn from aerial imagery (Esri World Imagery and Google
satellite, both at about 0.15 to 0.3 m a pixel, turned square to the block) and from photographs on Wikimedia Commons
(category "External views of the Nairobi National Museum": the portico and tower from the forecourt, "Nairobi National
Museum 02.JPG" looking out from the new entrance, the 2008 entrance from the forecourt, "Nairobi National Museum -
panoramio.jpg"). What the photographs and the roofs show: a big central hall under a pale hipped roof with a flat top
(about 34 by 31 m on the imagery); red-tiled ranges round it on the north, east and west sides, the west side as two
parallel ranges with a light well between them; on the south front, facing the paved forecourt, the 1930 stone block
with its four Egyptian-capital columns set between two solid ends at the west end, a two-storey wing with tall windows
running east from it, and a rendered tower with rounded corners and a tiled roof at the east end; and west of the old
block the 2008 entrance, a flat-roofed pavilion with paired red columns and a passage through to the garden court.

No dimensions are published. Every height is estimated from the photographs, scaled by doors, people and storeys: the
portico block about 12 m to the cornice and 14.5 m to its roof; the wing and the side ranges about 9 to 9.5 m to the
eaves; the tower about 15.5 m to the eaves and 19 m to the top, about 6.5 m across; the central hall about 9.5 m to
the eaves and 13 m to its flat top; the entrance pavilion 7 m with its roof slab at 8.2 m. Plan sizes come from the
imagery. Both imagery
sources lie a few metres off OpenStreetMap, in different directions; the drawing keeps OpenStreetMap's place (its
north and south walls and its tower) and takes the shapes from the imagery, which makes the block about 55 m long, some
5 m longer to the east than the mapped outline, and adds the ranges OpenStreetMap maps as separate strips on the west.

`along` runs east-south-east along the forecourt front, from the entrance pavilion to the tower (bearing 103); `out`
runs south-south-west, out of the front into the forecourt. The front is at out = 0; the north wall at out = -42.5.
"""


def draw(h):
    s = h.site(103.0, -1.2742143, 36.8150843)
    part = h.part
    p = []
    # The central hall: pale hipped roof with a broad flat top.
    p.append(part(s.box(-28.0, 6.5, -35.5, -4.0), 0, 13.0, 3.5, 'mansard'))
    # The red-tiled ranges round it: north, east, and on the west two ranges with a light well, and a low flat strip
    # against the hall.
    p.append(part(s.box(-44.5, 10.0, -42.5, -35.5), 0, 11.5, 2.5, 'hipped'))
    p.append(part(s.box(5.0, 10.0, -42.5, -3.0), 0, 11.5, 2.5, 'hipped'))
    p.append(part(s.box(-44.5, -40.0, -42.5, -10.0), 0, 10.0, 2.0, 'hipped'))
    p.append(part(s.box(-38.8, -33.0, -42.5, -10.0), 0, 11.5, 2.5, 'hipped'))
    p.append(part(s.box(-33.0, -28.0, -36.0, -8.0), 0, 8.0))
    # The two-storey wing on the forecourt, from the portico block to the tower.
    p.append(part(s.box(-20.5, 3.0, -9.0, 0.0), 0, 12.0, 2.5, 'hipped'))
    # The 1930 portico block at the west end of the front: its body under a hipped roof, two solid ends, and between
    # them four columns under the entablature and attic.
    p.append(part(s.box(-41.5, -20.5, -10.0, -3.0), 0, 14.5, 2.5, 'hipped'))
    p.append(part(s.box(-41.5, -35.0, -3.0, 0.0), 0, 12.0))
    p.append(part(s.box(-27.0, -20.5, -3.0, 0.0), 0, 12.0))
    p.append(part(s.box(-35.0, -27.0, -3.0, 0.0), 8.6, 12.0))
    p.append(part(s.box(-35.0, -27.0, -3.0, -0.6), 0, 1.0))
    for a in (-34.2, -32.0, -29.9, -27.8):
        p.append(part(s.box(a, a + 0.9, -1.4, -0.5), 1.0, 8.6))
    # The tower at the east end, its corners rounded: drawn as an octagon under a low tiled roof.
    p.append(part(s.circle(5.5, 0.0, 3.4, 8), 0, 19.0, 3.5, 'pyramidal'))
    # The 2008 entrance pavilion west of the old block: back wall with the passage through it, paired red columns,
    # a thin flat roof slab overhanging, and the low link to the portico block.
    p.append(part(s.box(-64.0, -58.0, -8.0, -2.0), 0, 7.0))
    p.append(part(s.box(-53.5, -47.5, -8.0, -2.0), 0, 7.0))
    p.append(part(s.box(-58.0, -53.5, -8.0, -2.0), 3.8, 7.0))
    for a in (-64.4, -58.8, -53.0, -47.4):
        p.append(part(s.box(a - 0.9, a + 0.9, -0.2, 0.6), 0, 7.0))
    p.append(part(s.box(-66.0, -46.0, -8.5, 1.2), 7.0, 8.2))
    p.append(part(s.box(-46.0, -41.5, -8.0, -0.5), 0, 6.0))
    outline = [s.ring([(-66.0, 1.2), (-46.0, 1.2), (-46.0, -0.5), (-41.5, -0.5), (-41.5, 0.0), (2.1, 0.0),
                       (3.1, 2.4), (5.5, 3.4), (7.9, 2.4), (8.9, 0.0), (10.0, 0.0), (10.0, -42.5), (-44.5, -42.5),
                       (-44.5, -10.0), (-41.5, -10.0), (-41.5, -8.0), (-46.0, -8.0), (-46.0, -8.5), (-66.0, -8.5)])]
    # Its mark: the forecourt front, the portico block with its columns, the lower wing, and the tower with its roof.
    mark = ['.........#.',
            '........###',
            '#####...#.#',
            '#####...#.#',
            '#.#.#####.#',
            '#.#.#####.#',
            '#.#.#####.#',
            '###########']
    # Seen from the forecourt, looking north-north-east at the front.
    return {'o': outline, 'p': p, 'v': 13, 'g': mark}
