"""Cantor Arts Center, 328 Lomita Drive, Stanford (the Leland Stanford Junior Museum: Percy and Hamilton, architects,
Ernest Ransome, engineer, 1891-1894, reinforced concrete; most of it lost in 1906; seismic retrofit and new wing by
Polshek and Partners, Richard Olcott, 1995-1999). The Anderson Collection, the separate building to the north, is not
drawn.

Sources: OpenStreetMap's multipolygon relation 12236339 "Cantor Arts Center" (City of Palo Alto footprint, outer way
232841879 and the courtyard, way 900330539), which lies square to a bearing of 15 degrees and matches the Esri World
Imagery aerial to within a few metres; the aerial for the roofs; photographs on Wikimedia Commons: "Iris & B. Gerald
Cantor Center for Visual Arts, Stanford, California - 20060728" (the east front), "Cantor Arts Center exterior wing 1",
"Cantor Arts Center rear exterior section 1" and "Cantor Arts Center cafeteria exterior". Published: the architects and
dates, the 1990s wing's floor area (42,000 sq ft), 130,000 sq ft in all. Every plan position is from the OpenStreetMap
outline. Estimated, from the photographs (people and doors for scale) and the aerial: the entrance pavilion's attic at
19.5 m, the old wings' cornices at 12.5 m under low hipped roofs, the two octagonal pavilions at 14 m with pyramidal
roofs, the new wing at 14.5 m, the cafe block that faces the Rodin garden at 12.5 m, the round drum at 16 m, the dome
over the stair hall behind the attic.

Layout: the old building is the long east range on Lomita Drive (96.7 m), its portico pavilion in the middle, two
wings with skylit hipped roofs and slightly projecting end blocks, and an octagonal pavilion at the back of each wing.
The 1999 wing runs parallel behind it to the west, with the round drum at its north end and the cafe at its south end;
a low link (where the pin stands) and the courtyard lie between.

Frame: h.site(15) at the pin: `along` runs north-north-east along Lomita Drive, `out` runs east-south-east towards it,
in metres. The front of the pavilion is at out = 32.5.
"""

# OpenStreetMap's outline (way 232841879) and courtyard (way 900330539), as (along, out) in the frame.
OUTER = [(-49.1, -14.0), (-49.2, -31.8), (-42.5, -31.9), (-42.5, -38.9), (-33.2, -38.9), (-33.2, -31.8), (-1.5, -31.9),
         (-1.5, -27.1), (1.3, -28.4), (4.5, -29.1), (7.6, -28.2), (9.6, -27.0), (11.4, -25.3), (12.7, -22.4),
         (13.2, -18.6), (12.5, -15.2), (11.2, -13.3), (9.1, -11.5), (9.1, -6.6), (10.5, -6.6), (10.5, 7.9), (38.2, 7.8),
         (36.8, 6.3), (36.6, -0.8), (42.3, -6.3), (49.7, -6.4), (54.8, -1.1), (54.8, 6.3), (49.9, 10.7), (49.9, 11.9),
         (52.6, 11.9), (52.7, 30.5), (39.1, 30.5), (39.1, 29.1), (16.9, 29.2), (16.9, 32.5), (3.9, 32.5), (-8.9, 32.5),
         (-8.9, 29.0), (-31.0, 29.1), (-31.0, 30.4), (-44.0, 30.4), (-44.0, 12.2), (-41.4, 12.2), (-41.4, 11.3),
         (-46.3, 6.6), (-46.4, 2.6), (-46.4, -1.0), (-41.1, -6.1), (-41.1, -7.3), (-48.2, -7.3), (-48.3, -14.0)]
COURT = [(-6.5, -6.8), (-11.2, -6.8), (-34.1, -6.9), (-28.4, -1.1), (-28.5, 6.6), (-33.6, 11.0), (-33.6, 12.4),
         (-31.0, 12.4), (-31.0, 13.4), (-9.3, 13.6), (-9.2, 7.6), (-6.6, 7.6)]


def octagon(a0, a1, o0, o1, cut):
    """An octagon in the box a0..a1, o0..o1 with its corners cut by `cut` metres."""
    return [(a0 + cut, o0), (a1 - cut, o0), (a1, o0 + cut), (a1, o1 - cut), (a1 - cut, o1), (a0 + cut, o1), (a0, o1 - cut),
            (a0, o0 + cut)]


def draw(h):
    s = h.site(15)
    part = h.part
    p = []
    # The portico pavilion on Lomita Drive, 25.8 m square, its attic at 19.5 m; behind the attic a low hipped roof and
    # the dome over the stair hall.
    p.append(part(s.box(-8.9, 16.9, 6.7, 32.5), 0, 19.5))
    p.append(part(s.box(-7.4, 15.4, 8.2, 31.0), 17.5, 20.5, 3.0, 'hipped'))
    p.append(part(s.circle(4.0, 19.6, 5.2, 24), 19.0, 23.0, 3.6, 'dome'))
    # The old wings, north and south of the pavilion, under hipped roofs with a skylight strip; their end blocks stand
    # forward of the front by 1.3 m.
    p.append(part(s.box(16.9, 39.1, 7.9, 29.2), 0, 15.0, 2.5, 'hipped'))
    p.append(part(s.box(39.1, 52.7, 11.9, 30.5), 0, 15.0, 2.5, 'hipped'))
    p.append(part(s.box(-31.0, -8.9, 13.5, 29.0), 0, 15.0, 2.5, 'hipped'))
    p.append(part(s.box(-44.0, -31.0, 12.2, 30.4), 0, 15.0, 2.5, 'hipped'))
    # The two octagonal pavilions at the back of the wings, symmetric about the portico, under pyramidal roofs.
    p.append(part(s.ring(octagon(36.6, 54.8, -6.4, 11.2, 5.2)), 0, 17.5, 3.5, 'pyramidal'))
    p.append(part(s.ring(octagon(-46.4, -28.4, -6.9, 11.2, 5.2)), 0, 17.5, 3.5, 'pyramidal'))
    # The low link behind the pavilion, with the plant on its roof (the pin stands on it).
    p.append(part(s.box(-6.6, 10.5, -6.6, 7.9), 0, 10.0))
    p.append(part(s.box(-1.5, 9.1, -11.5, -6.6), 0, 10.0))
    # The 1999 wing: a long flat-roofed block to the west, the round drum at its north end, the cafe block facing the
    # Rodin garden at its south end, and a low porch on its west side.
    p.append(part(s.box(-38.0, -1.5, -31.9, -6.9), 0, 14.5))
    p.append(part(s.circle(4.2, -19.8, 9.2, 36), 0, 16.0))
    p.append(part(s.ring([(-49.2, -31.8), (-38.0, -31.8), (-38.0, -6.9), (-41.1, -6.9), (-41.1, -7.3), (-48.2, -7.3),
                          (-48.3, -14.0), (-49.1, -14.0)]), 0, 12.5))
    p.append(part(s.box(-42.5, -33.2, -38.9, -31.8), 0, 6.0))
    o = [s.ring(OUTER), s.ring(COURT)]
    # Its mark: the east front, the attic over four columns between piers, the lower wings either side, the steps.
    mark = ['..#######..',
            '..#######..',
            '.#########.',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '###########']
    # The camera looks west-north-west across Lomita Drive at the portico.
    return {'o': o, 'p': p, 'v': 285, 'g': mark}
