"""National Art Museum of Ukraine, 6 Hrushevskoho Street, Kyiv (Petr Boitsov, reworked by Wladyslaw Horodecki, 1897 to 1899).

Built for the Kyiv Art, Industrial and Scientific Museum and opened in 1904 (English Wikipedia). It is a neoclassical
block with a hexastyle Doric portico, entablature with triglyphs and a sculpted pediment, raised on a broad flight of
steps flanked by Emilio Sala's lions. OpenStreetMap maps it (way 62805191, named for the museum, Wikidata Q1189277)
as one block of 3 levels with no height. That outline, read from the OSM API, is used as it is: a 41 by 46 m
rectangle with a 3.5 m recess in the middle of the street front (where the portico stands), a matching recess at the
back, and a 4.4 m projection in the middle of the north-west side.

Photograph seen: the street front from the north-east (Commons, National Art Museum of Ukraine 20190505.jpg): six
columns about 10 m tall standing in the recess between two plain wings, the pediment rising above the wings' cornice,
a raised roof behind it, the steps about 3 m high. Every height is an estimate from that photograph, scaled from the
people on the steps: steps and podium 3 m, columns to 13 m, entablature to 16.5 m, pediment apex 20.5 m, wing
cornice 15.5 m with a low attic to 17 m, the central hall behind the portico to 16.5 m with a pitched roof and a
skylight roof at the back (the museum's skylights are mentioned in the 2026 damage report). Plan figures come from
the mapped outline; the depth of the steps (9 m) is estimated.

`along` runs south-east along the Hrushevskoho Street front from the building's north corner; `out` runs square to
it, away from the street (south-west), so the building lies at out > 0 and the steps at out < 0.
"""


def draw(h):
    s = h.site(145.5, 50.4496787, 30.5308946)
    part = h.part
    # The mapped outline (OSM way 62805191), in along/out.
    o = s.ring([(0.0, 0.0), (10.9, 0.0), (10.9, 3.5), (30.6, 3.5), (30.6, 0.0), (41.0, 0.0), (41.0, 45.7),
                (30.6, 45.7), (30.6, 42.7), (10.9, 42.7), (10.9, 45.7), (0.0, 45.8), (0.0, 31.2), (-4.4, 31.2),
                (-4.4, 14.6), (0.0, 14.6)])
    p = []
    # The two side wings, full depth, to the main cornice, each with a low attic set back from the street.
    for a0, a1 in ((0.0, 10.9), (30.6, 41.0)):
        p.append(part(s.box(a0, a1, 0.0, 45.7), 0, 15.5))
        p.append(part(s.box(a0 + 1.0, a1 - 1.0, 1.0, 44.7), 15.5, 17.0))
    # The middle projection on the north-west side.
    p.append(part(s.box(-4.4, 0.0, 14.6, 31.2), 0, 15.5))
    # The central body behind the portico: front halls under the pediment's roof, the top-lit hall at the back.
    p.append(part(s.box(10.9, 30.6, 3.5, 42.7), 0, 16.5))
    p.append(part(s.box(12.0, 29.5, 22.0, 41.5), 16.5, 19.0, 2.5, 'hipped'))
    # The portico: podium, six columns, entablature, and the pediment whose roof runs back over the front halls.
    p.append(part(s.box(10.9, 30.6, -0.5, 3.5), 0, 3.0))
    for i in range(6):
        p.append(part(s.circle(12.6 + i * 3.3, 0.6, 0.75, 16), 3.0, 13.0))
    p.append(part(s.box(10.6, 30.9, -0.5, 3.5), 13.0, 16.5))
    p.append(part(s.box(10.6, 30.9, -0.5, 22.0), 16.5, 20.5, 4.0, 'gabled'))
    # The flight of steps down to the garden path, and the two pedestals carrying the lions.
    for k, (o0, top) in enumerate(((-9.0, 1.0), (-6.0, 2.0), (-3.0, 3.0))):
        p.append(part(s.box(12.5, 29.0, o0, -0.5), 0, top))
    for a0, a1 in ((10.0, 12.5), (29.0, 31.5)):
        p.append(part(s.box(a0, a1, -8.0, -0.5), 0, 3.4))
    # Its mark: the pediment over six columns, the wings either side, the steps.
    mark = ['....###....',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '...#####...',
            '..#######..']
    # The street front faces north-east, so the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 235, 'g': mark}
