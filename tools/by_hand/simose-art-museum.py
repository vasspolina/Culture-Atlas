"""Simose Art Museum, Otake, Hiroshima (Shigeru Ban, opened 2023).

A mirrored glass wall 180 m long and 8.5 m high (the architect's page; the Japanese press says 190 m) runs parallel to the
shore. Behind it stand the earth-roofed fixed gallery and a service building, at its south end the oval entrance hall passes
through it, and before it eight coloured glass galleries sit in a shallow basin, joined by short links. The galleries float
and are moved, so they stand here as OpenStreetMap maps them. Plans are OpenStreetMap's. The aerial tiles that load here are
older than the building, so where the wall begins and ends is judged from photographs of its south end and of the hall seen
from the gallery roof. Heights measured off the photographs against the wall: hall 5 m, galleries 4.8 m, corridor 4 m, fixed
gallery about 7 m. The service building was seen in no photograph and its 5 m is a guess. The earth slope beside the fixed
gallery, the guest villas, the restaurant and the villa reception are left out.
`along` runs from the land to the sea (bearing 98), `out` runs south along the wall.
"""


def draw(h):
    s = h.site(98, 34.2419526, 132.2271649)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # The mirrored wall.
    add(s.box(7.2, 7.9, -78, 102), 0, 8.5)
    # The fixed gallery, the service building and the corridor behind the wall.
    add(s.box(-27, 7.2, 2.3, 38.3), 0, 7)
    add(s.box(-17.6, 6.6, -63.4, -14.9), 0, 5)
    add(s.box(4, 7.2, 38.3, 67), 0, 4)
    # The oval hall: mirrored wall on the land side, an open canopy over a set-back glazed front towards the sea.
    oval = [(-8.1, 95.9), (-5.2, 97.7), (-2, 99), (0.9, 99.5), (4.6, 99.1), (8.2, 97.9), (11.3, 95.6), (13.4, 92.4), (14.3, 88.2),
            (14.1, 84.3), (12.8, 79.9), (10.2, 75.4), (7.5, 72.3), (4.6, 69.5), (1.2, 66.7), (-2.9, 64.3), (-6.8, 63.5), (-10, 63.8),
            (-14.5, 65.8), (-17.4, 69.2), (-18.8, 72.6), (-19.2, 76.2), (-18.5, 80.3), (-16.7, 85), (-14.4, 89), (-11.4, 92.7)]
    add(s.ring([(7.2, 72)] + oval[13:] + oval[:5] + [(7.2, 98.2)]), 0, 4.4)
    add(s.ring([(7.9, 74), (9.4, 76.5), (10.6, 80.5), (11, 84.5), (7.9, 88)]), 0, 4.4)
    add(s.ring(oval), 4.4, 5)
    # The eight floating galleries, just clear of the water.
    for a, o in ((12.3, 6.8), (27.3, 6.8), (27.3, 22.1), (42.5, 22.1), (42.5, 37.2), (27.3, 37.2), (27.3, 51.9), (12.2, 51.9)):
        add(s.box(a, a + 11.5, o, o + 10.8), 0.4, 4.8)
    # The links between them.
    for a0, a1, o0, o1 in ((7.9, 12.3, 11.1, 13.6), (23.8, 27.3, 11.1, 13.6), (32.1, 34.5, 17.6, 22.1), (38.8, 42.5, 26, 28.6),
                           (46.8, 49.3, 32.9, 37.2), (38.8, 42.5, 41.1, 43.6), (32.1, 34.5, 48, 51.9), (23.7, 27.3, 56.1, 58.8),
                           (7.9, 12.2, 56.1, 58.8)):
        add(s.box(a0, a1, o0, o1), 0.4, 3.4)
    o = [s.box(-27, 7.9, 2.3, 38.3), s.box(-17.6, 7.9, -63.4, -14.9), s.ring(oval), s.box(7.2, 7.9, -78, 102)]
    o += [s.box(a, a + 11.5, q, q + 10.8) for a, q in ((12.3, 6.8), (27.3, 6.8), (27.3, 22.1), (42.5, 22.1), (42.5, 37.2), (27.3, 37.2),
                                                       (27.3, 51.9), (12.2, 51.9))]
    mark = ['###########',
            '###########',
            '...........',
            '###.###.###',
            '###.###.###',
            '...........',
            '.###...###.',
            '.###...###.']
    # From the shore to the south-east, over the basin.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
