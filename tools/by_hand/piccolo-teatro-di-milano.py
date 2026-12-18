"""Piccolo Teatro di Milano: the Teatro Giorgio Strehler, Largo Greppi (Marco Zanuso with Pietro Crescini, designed
from 1977, built over some eighteen years, opened 1998).

The record names two houses (Via Rovello 2, the Teatro Grassi; Largo Greppi 1, the Teatro Strehler); its pin stands on
the Strehler, the company's main house, so that is the building drawn. OpenStreetMap maps it (way 4998830, "Piccolo
Teatro Strehler", wikidata Q56477161) as one outline with no height; the outline matches the aerial view and is kept.
Sources: five photographs from Largo Greppi and Via Tivoli (Wikimedia Commons, Category:Teatro Strehler (Milan):
"Milano - teatro Strehler - 2026-05-04.jpg", "Theatre Piccolo - Milan (IT25) - 2022-09-03" 1 to 4, "Day Two in Milan
(43504917640).jpg") and Esri World Imagery from above. They show a brick building with flat roofs about 13 m high; set
back on it the auditorium under a broad copper roof, hipped on three sides with a flat top,; behind that, to the north, the brick fly tower lettered
PICCOLO under a copper pyramid, with a narrower block against its east side; low brick wings to the north under ribbed
copper roofs, and a lower wing with windows to the west. No heights are published that I could find: all heights are
estimated from the photographs (the walls about 13 m, the auditorium roof to 24 m, the tower to 30 m and its pyramid
to 39 m). Plan sizes are read off the aerial view: the tower about 28 by 22 m, the auditorium roof about 35 by 33 m.

Two frames: `s` (bearing 80) follows the outline, whose sides run some ten degrees off north, `along` to the
east-north-east, `out` to the south-south-east; `t` (bearing 90) follows the tower and auditorium, which stand square
to north: `along` east, `out` south. The front, with its garden and the entrance portico, faces Largo Greppi to the
south.
"""


def clip(pts, keep):
    """The part of a polygon (along, out points) where keep(point) >= 0; keep is linear."""
    res = []
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        fa, fb = keep(a), keep(b)
        if fa >= 0:
            res.append(a)
        if (fa >= 0) != (fb >= 0):
            c = fa / (fa - fb)
            res.append((a[0] + (b[0] - a[0]) * c, a[1] + (b[1] - a[1]) * c))
    return res


def draw(h):
    s = h.site(80, 45.47256, 9.18234)
    t = h.site(90, 45.47256, 9.18234)
    part = h.part
    outline = [[9.1818788, 45.472843], [9.1819604, 45.4725864], [9.1818671, 45.472482], [9.1820195, 45.4724107],
               [9.1820437, 45.4723402], [9.1821575, 45.4722867], [9.1821855, 45.4722872], [9.1823676, 45.4721967],
               [9.1823965, 45.4722288], [9.1824537, 45.4722922], [9.1825147, 45.4722995], [9.1825613, 45.4723472],
               [9.1827461, 45.4725364], [9.1827267, 45.4726277], [9.1826174, 45.4726127], [9.1826113, 45.4726344],
               [9.1827206, 45.4726495], [9.1827144, 45.4726715], [9.1826703, 45.472829], [9.1823804, 45.4727891],
               [9.1823726, 45.4728169], [9.1825048, 45.4728351], [9.1824783, 45.4729298], [9.1818788, 45.472843]]
    flat = [s.of(q) for q in outline[:-1]]
    p = []
    # The brick ground storeys: the west wing with windows lower, the rest (front, portico, east side) at 13 m.
    p.append(part(s.ring(clip(flat, lambda q: -20 - q[0])), 0, 11.0))
    p.append(part(s.ring(clip(flat, lambda q: q[0] + 20)), 0, 13.0))
    # The north wings under ribbed copper: an L to the north-west and a block to the north-east.
    p.append(part(s.box(-30, -21, -37, -2), 0, 15.0))
    p.append(part(s.box(-30, 7.5, -37, -17), 0, 15.0))
    p.append(part(s.box(11, 30.8, -25, -2.2), 0, 16.0))
    # The auditorium: a broad copper roof set back on the flat roof, sloping on three sides up to the face of the fly
    # tower; its top is flat (plant stands on it, seen from above), so it is drawn as a mansard.
    p.append(part(t.box(-18, 17, -6, 26), 13.0, 24.0, 11.0, 'mansard'))
    # The fly tower, lettered PICCOLO on its south face, under a copper pyramid; the narrower block on its east side.
    p.append(part(t.box(-21, 7, -16, 6), 0, 30.0))
    p.append(part(t.box(-21, 7, -16, 6), 30.0, 39.0, 9.0, 'pyramidal'))
    p.append(part(t.box(7, 12.5, -18, 3), 0, 28.5))
    # Its mark: the tower and its pyramid over the hipped roof and the long brick front.
    mark = ['.....#.....',
            '...#####...',
            '...#...#...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.........#',
            '#.........#',
            '###########']
    # Seen from Largo Greppi, south-south-east of the front, looking north-north-west at the tower.
    return {'o': [outline], 'p': p, 'v': 345, 'g': mark}
