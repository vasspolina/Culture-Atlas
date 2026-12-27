"""Mount Stewart, near Newtownards, County Down: the Londonderrys' long two-storey house of dark stone with its Ionic porch.
The listing (HB24/04/052 A) dates it 1820-39; George Dance and William Vitruvius Morrison are named as its architects.

Sources: OpenStreetMap's outline; photographs of the north front, the west end and the south front square on (Flickr
9545766405, 8010125918, 7875343478) and Country Life's view of the porch; Esri's aerial view for the roofs.
Measured: the plan (OpenStreetMap: north front 69.5 m, west end 31.9 m, porch 13.1 by 5.9 m). No height is published.
Read off the three square-on photographs, scaled by those widths: cornice 9.1 m, balustrade 10.7 m, ridges about 12.4 m,
the porch's pediment 11.6 to 14.1 m, the south pediment 9.8 to 12.2 m, chimneys about 14.5 m.
Estimated: the roofs round the inner courts, and the heights of the service wing to the east (8 m, then 4.5 m), which
trees hide in every view seen. The detached yard buildings are left out.
`along` runs down the north front from its west corner to the east (bearing 119.5); `out` runs from that front back
through the house to the south gardens.
"""
import math


def draw(h):
    s = h.site(119.55, h.pin[0] + 35.4 / 111320, h.pin[1] - 38.1 / 64556.0)    # the north-west corner
    part = h.part
    L, m = 69.5, 34.65
    p = []
    p.append(part(s.box(0, L, 0, 20.0), 0, 9.1))                                # the house, two storeys
    p.append(part(s.box(0, L + 0.7, 20.0, 30.0), 0, 9.1))
    for a in (4.8, 65.5):
        p.append(part(s.ring(half(a, 30.0, 4.7, 4.0)), 0, 10.7))                # the two bows on the garden side
    t = 0.7                                                                     # the parapet with its balustrade
    for b in ((0, L, 0, t), (0, L + 0.7, 30.0 - t, 30.0), (0, t, t, 30.0 - t), (L - t, L, t, 30.0 - t)):
        p.append(part(s.box(*b), 9.1, 10.7))
    p.append(part(s.box(-0.3, L + 0.3, -0.3, 0), 8.8, 9.2))                     # its cornice
    p.append(part(s.box(-0.3, 0, 0, 30.0), 8.8, 9.2))
    # slate roofs round the inner courts
    p.append(part(s.box(1.2, L - 1.2, 1.2, 9.4), 9.1, 12.4, 2.6, 'hipped'))
    p.append(part(s.box(1.2, L - 0.6, 20.6, 28.8), 9.1, 12.4, 2.6, 'hipped'))
    p.append(part(s.box(1.2, 9.4, 3.0, 27.0), 9.1, 12.4, 2.6, 'hipped'))
    p.append(part(s.box(62.0, L - 1.0, 3.0, 27.0), 9.1, 12.0, 2.2, 'hipped'))
    p.append(part(s.box(30.8, 41.4, 9.6, 20.2), 9.1, 13.4, 2.8, 'pyramidal'))   # the glass over the central hall
    p.append(part(s.box(56.4, 61.4, 14.6, 19.6), 9.1, 12.0, 1.6, 'pyramidal'))
    p.append(part(s.box(16.0, 25.0, 11.0, 18.0), 9.1, 11.0, 1.4, 'hipped'))
    # the small pediments over the end bays of the north front and the middle of the west end
    for a in (10.6, 58.8):
        p.append(ped(part, s.box(a - 3.9, a + 3.9, -0.35, 0.8), 9.2, 12.0, 1.5))
    p.append(ped(part, s.box(-0.35, 0.8, 11.6, 20.4), 9.2, 12.1, 1.5, 209.5))
    # the porch: four columns in front, two half columns at the wall, entablature and pediment
    for a in (-6.0, -2.1, 2.1, 6.0):
        p.append(part(s.circle(m + a, -5.2, 0.55, 16), 0.5, 9.4))
        p.append(part(s.box(m + a - 0.75, m + a + 0.75, -5.95, -4.45), 0, 0.5))
    for a in (-6.0, 6.0):
        p.append(part(s.box(m + a - 0.45, m + a + 0.45, -0.9, 0), 0, 9.4))
    p.append(part(s.box(m - 6.6, m + 6.6, -5.9, 1.5), 9.4, 11.5))
    p.append(ped(part, s.box(m - 7.1, m + 7.1, -6.3, 9.0), 11.5, 14.1, 2.6))
    # the south front's pediment, over a loggia of paired columns with a terrace on top
    p.append(part(s.box(28.8, 41.6, 30.0, 33.6), 0, 9.8))
    p.append(ped(part, s.box(28.5, 41.9, 24.0, 33.9), 9.8, 12.2, 2.4))
    p.append(part(s.box(28.8, 41.6, 33.6, 36.0), 4.7, 5.6))
    for a in (29.4, 32.8, 33.7, 36.7, 37.6, 41.0):
        p.append(part(s.circle(a, 35.4, 0.32, 10), 0, 4.7))
    for a, o in ((12.0, 5.3), (20.5, 5.3), (49.0, 5.3), (57.5, 5.3), (18.0, 24.7), (27.0, 24.7), (44.0, 24.7), (53.0, 24.7), (5.3, 12.0), (5.3, 21.5)):
        p.append(part(s.box(a - 0.8, a + 0.8, o - 0.45, o + 0.45), 11.0, 14.4))  # chimneys
    # the service wing to the east
    p.append(part(s.box(L + 0.7, 94.0, 5.6, 26.8), 0, 8.0))
    p.append(part(s.box(L + 1.5, 90.0, 19.0, 26.2), 8.0, 10.2, 2.2, 'hipped'))
    p.append(part(s.box(L + 1.5, 92.0, 6.4, 12.6), 8.0, 9.6, 1.6, 'hipped'))
    p.append(part(s.box(94.0, 102.0, 17.5, 26.4), 0, 8.0, 2.0, 'hipped'))
    p.append(part(s.box(102.0, 119.4, 13.5, 25.6), 0, 4.5))
    o = [(0, 0), (28.1, 0), (28.1, -5.9), (41.2, -5.9), (41.2, 0), (L, 0), (L, 5.6), (94.0, 5.6), (94.0, 17.5), (102.0, 17.5), (102.0, 13.5), (119.4, 13.5), (119.4, 25.6),
         (102.0, 26.4), (70.2, 26.8), (70.2, 30.4), (68.8, 32.4), (65.5, 34.0), (62.2, 32.4), (60.8, 30.0), (41.6, 30.0), (41.6, 36.0), (28.8, 36.0), (28.8, 30.0),
         (9.5, 30.0), (8.1, 32.4), (4.8, 34.0), (1.4, 32.4), (0, 30.0)]
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [s.ring(o)], 'p': p, 'v': 209.5, 'g': mark}


def half(a, o, r, d):
    """Half an ellipse standing out from a wall: a wide, o the wall, r half its width, d how far it comes out."""
    return [(a + r * math.cos(math.pi * i / 12), o + d * math.sin(math.pi * i / 12)) for i in range(13)]


def ped(part, ring, base, top, roof, down=119.5):
    """A block under a gable; its slopes fall along `down`, so the ridge runs square to that."""
    q = part(ring, base, top, roof, 'gabled')
    q[5] = down
    return q
