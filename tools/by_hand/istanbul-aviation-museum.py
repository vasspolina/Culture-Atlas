"""Istanbul Aviation Museum (Havacılık Müzesi), Yeşilköy: a low pavilion with a deep canopy in front of a white hangar.

Built 1977 to 1983, opened 1985 (abstract of a Turkish thesis). Sources: a photograph of the entrance from the south-east,
four Flickr photographs of the hangar's west end and the pavilion's west side, dated Esri satellite pictures, and
OpenStreetMap's two outlines, which fit the 2010s satellite picture.
Measured on them: the plan, the 3 by 3 skylight, the two raised wings. Estimated, from doors, people and aircraft in the
photographs: every height (hangar 8.4 m, pavilion 5 m, raised wings 7.2 m, canopy underside 3.1 m).

`along` runs east-south-east (bearing 96.4) from the hangar's north-west corner, `out` runs south towards the entrance.
"""
LAT, LON = 40.9642 + 23.2 / 111320, 28.8261 - 22.6 / 84058.0


def draw(h):
    s = h.site(96.4, LAT, LON)
    P, b = h.part, s.box
    gable = P(b(0, 28.4, 0, 34.4), 0, 8.4, 0.7, 'gabled')
    gable[6] = 1     # the ridge runs east to west, across the longer side
    p = [
        gable,
        P(b(28.4, 49.5, 0, 33.6), 0, 7.9),
        # the link and the pavilion under its deep fascia
        P(b(19.8, 45.4, 33.6, 36.4), 0, 4.3),
        P(b(14.6, 36.4, 36.8, 58.3), 0, 4.0),
        P(b(14.2, 36.4, 36.4, 58.7), 4.0, 5.0),
        P(b(36.4, 45, 36.4, 58.7), 0, 5.0),
        P(b(45, 56.5, 43.5, 50), 0, 5.0),
        # the two raised wings to the east, with white panels between their windows
        P(b(41, 57.6, 37.3, 43.5), 0, 6.6),
        P(b(43.5, 58.5, 50, 58.5), 0, 7.2),
        P(b(44.6, 48.2, 58.5, 58.9), 0.5, 7.0),
        P(b(50.0, 53.4, 58.5, 58.9), 0.5, 7.0),
        P(b(54.8, 57.6, 58.5, 58.9), 0.5, 7.0),
        # the canopy with the museum's name, and the steps
        P(b(36.0, 43.4, 58.7, 65), 3.1, 5.0),
        P(b(34.8, 44.4, 58.7, 66.2), 0, 0.5),
        # white panels on the pavilion's front
        P(b(16.0, 20.4, 58.3, 58.7), 0.5, 4.0),
        P(b(22.4, 26.8, 58.3, 58.7), 0.5, 4.0),
        P(b(28.8, 33.2, 58.3, 58.7), 0.5, 4.0),
    ]
    # nine small glass pyramids over the hall
    for i in range(3):
        for j in range(3):
            a, o = 22.2 + 2.6 * i, 44.0 + 2.6 * j
            p.append(P(b(a, a + 2.5, o, o + 2.5), 5.0, 6.1, 0.9, 'pyramidal'))
    o = [s.ring([(0, 0), (49.5, 0), (49.5, 33.6), (45.4, 33.6), (45.4, 37.3), (57.6, 37.3), (57.6, 50), (58.5, 50), (58.5, 58.5),
                 (45, 58.7), (44.4, 66.2), (34.8, 66.2), (34.8, 58.7), (14.2, 58.7), (14.2, 36.4), (19.8, 36.4), (19.8, 34.4), (0, 34.4)])]
    g = ['...........',
         '..#########',
         '..#########',
         '.#.#.######',
         '###########',
         '######.....',
         '#.#.##.#.#.',
         '#.#.##.#.#.',
         '#.#.##.#.#.',
         '###########']
    return {'o': o, 'p': p, 'v': 325, 'g': g}
