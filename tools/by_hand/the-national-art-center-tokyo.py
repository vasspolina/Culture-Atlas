"""The National Art Center, Tokyo, 7-22-2 Roppongi (Kisho Kurokawa with Nihon Sekkei, 2002-2006; opened January 2007).

From OpenStreetMap's footprint of the building (way 136048451, 国立新美術館), the GSI seamless aerial photograph of
the site (zoom 18), a photograph of the front at dusk (Wikimedia Commons, "The National Art Center , Tokyo -
panoramio (1).jpg") and published figures. Published: the wave-shaped glass curtain wall, about 22 m high and about
160 m long, on the south side; the atrium ceiling at 21.6 m; four storeys and one basement; greatest height 32.5 m;
building area 12,990 m2. Estimated: the gallery block at 30 m (three gallery floors with 8 m ceilings), the lower back
band on the north at 20 m, the lean of the glass wall (its foot about 4 m behind its top, as the photograph shows),
the conical glazed main entrance at 15 m, narrowing from 9.6 m to 5 m radius, and the roof plant reaching 32.5 m.
The aerial photograph shows the gallery block as a rectangle with a white parapet, a darker, lower roof behind it on
the north, the louvred atrium roof in front of it and the round top of the entrance cone at the east end of the wave;
the wave line and the cone sit where OpenStreetMap draws them, and the tall roof leans a few metres west in the photo.
The two inverted concrete cones inside the atrium are hidden by the glass and left out.
`along` runs east along the front; `out` runs south, towards the glass wall and the garden.
"""


def draw(h):
    s = h.site(90.0)              # at the pin: along = metres east, out = metres south
    part = h.part

    def m(e, n):                  # metres east and north of the pin
        return (e, -n)

    # OpenStreetMap's outline, metres east and north of the pin.
    outline = [(69.6, 45.2), (69.5, 31.5), (69.1, -30.0), (72.5, -30.1), (72.5, -43.6), (66.4, -43.4), (63.7, -44.0),
               (59.5, -45.8), (55.9, -47.9), (51.7, -50.8), (47.8, -53.8), (44.9, -58.5), (46.9, -59.2), (48.9, -60.5),
               (52.0, -63.6), (53.2, -65.6), (53.8, -67.7), (54.1, -70.9), (53.5, -73.9), (52.9, -75.1), (51.8, -77.6),
               (49.0, -79.4), (46.9, -80.0), (44.7, -80.0), (44.0, -79.8), (42.2, -79.2), (39.9, -77.8), (38.0, -75.7),
               (36.8, -73.7), (35.8, -71.5), (35.4, -69.4), (35.2, -66.2), (35.6, -63.1), (32.0, -61.5), (22.6, -59.6),
               (18.6, -60.2), (15.2, -61.5), (7.5, -67.4), (0.2, -72.7), (-3.5, -72.9), (-7.0, -72.2), (-14.3, -65.9),
               (-16.7, -63.3), (-21.1, -60.1), (-25.3, -59.6), (-29.8, -60.6), (-35.7, -64.0), (-39.5, -65.0),
               (-43.9, -63.5), (-48.2, -57.7), (-51.6, -54.9), (-56.0, -52.8), (-59.3, -53.1), (-63.0, -52.3),
               (-67.6, -46.9), (-73.5, -43.1), (-79.8, -42.4), (-86.3, -42.3), (-86.1, -32.9), (-73.8, -32.9),
               (-68.2, -32.9), (-69.6, 46.2)]
    o = s.ring([m(e, n) for e, n in outline])

    # The top of the glass wall: the outline's wave from east to west, passing behind the entrance cone.
    wave = [(72.5, -43.6), (66.4, -43.4), (63.7, -44.0), (59.5, -45.8), (55.9, -47.9), (51.7, -50.8), (47.8, -53.8),
            (44.9, -58.5), (35.6, -63.1), (32.0, -61.5), (22.6, -59.6), (18.6, -60.2), (15.2, -61.5), (7.5, -67.4),
            (0.2, -72.7), (-3.5, -72.9), (-7.0, -72.2), (-14.3, -65.9), (-16.7, -63.3), (-21.1, -60.1), (-25.3, -59.6),
            (-29.8, -60.6), (-35.7, -64.0), (-39.5, -65.0), (-43.9, -63.5), (-48.2, -57.7), (-51.6, -54.9),
            (-56.0, -52.8), (-59.3, -53.1), (-63.0, -52.3), (-67.6, -46.9), (-73.5, -43.1), (-79.8, -42.4),
            (-86.3, -42.3)]
    back = [(-86.1, -32.9), (69.1, -30.0), (72.5, -30.1)]

    def atrium(setback):          # the glazed atrium, its front drawn back by `setback` metres to the north
        front = [(e, min(n + setback, -34.0)) for e, n in wave]
        return s.ring([m(e, n) for e, n in front + back])

    p = []
    # The atrium behind the wave: the glass leans out as it rises, so its foot stands back from its top.
    p.append(part(atrium(4.0), 0, 7.5))
    p.append(part(atrium(2.0), 7.5, 15.0))
    p.append(part(atrium(0.0), 15.0, 22.0))
    # The louvred atrium roof, rising a little towards the gallery block.
    p.append(part(s.box(-86.1, 69.1, 33.0, 41.0), 22.0, 23.5))
    # The gallery block: three floors of galleries with 8 m ceilings.
    p.append(part(s.box(-69.6, 69.6, -27.0, 33.0), 0, 30.0))
    # The lower band on the north, towards Nogizaka.
    p.append(part(s.box(-69.6, 69.6, -46.0, -27.0), 0, 20.0))
    # Roof plant on the gallery block, to the published greatest height.
    p.append(part(s.box(-24.0, -14.0, -2.0, 30.0), 30.0, 32.5))
    p.append(part(s.box(1.0, 9.0, 8.0, 30.0), 30.0, 32.5))
    # The conical glazed main entrance at the east end of the wave, narrowing as it rises.
    ca, co = 44.6, 69.5
    z = 0.0
    for radius, top in ((9.6, 3.0), (8.7, 6.0), (7.8, 9.0), (6.8, 12.0), (5.8, 14.0), (5.0, 15.0)):
        p.append(part(s.circle(ca, co, radius, 32), z, top))
        z = top

    # Its mark on the map: the building from above, the gallery block behind the wave of glass and the round cone.
    mark = ['###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '.#########.',
            '..##.##.##.',
            '...#..#.##.',
            '........##.']
    # Seen from the garden on the south side, a little from the east: the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 350, 'g': mark}
