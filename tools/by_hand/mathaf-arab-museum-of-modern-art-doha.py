"""Mathaf: Arab Museum of Modern Art, Education City, Doha (a former school, converted by Jean-François Bodin, opened 2010).

Sources: OpenStreetMap's footprint (way 216062856, named Mathaf), which Esri World Imagery shows to be right: a near-square
block about 70 by 66 m; the same imagery for the roof (a white flat roof with four raised grey gallery halls, one large to
the southwest, three in a row along the east side, and a smaller one north of the large hall); the photograph "Near the
entrance to Mathaf Museum in Fereej Al Zaeem.jpg" (Wikimedia Commons, 2020) from the sculpture yard to the southwest: a
white wall with a stepped, crenellated parapet and a taller screened entrance block at its southern end. Published: about
5,500 m2 of floor (Frieze, Metropolis), which with a ground floor of about 4,600 m2 means one tall storey with little
upper floor. Estimated: the wall at 7.5 m with merlons to 8.5 m, the raised halls at 11.5 m (the small one 10 m), the
entrance block at 9 m. Hall positions are measured off the imagery to about a metre.

`along` runs east-northeast (bearing 68) along the north wall from the northwest corner; `out` runs square to it,
south-southeast, so the west wall (towards the sculpture yard) is along = 0 and the south wall is out = 66.
"""


def draw(h):
    s = h.site(68.1, 25.310556 + 24.7 / 111320, 51.419722 - 28.7 / (0.904 * 111320))
    part = h.part
    p = []
    # The block itself: one tall white storey over the whole footprint.
    p.append(part(s.box(0, 70.4, 0, 66), 0, 7.5))
    # The raised gallery halls with grey roofs, as the aerial view shows them.
    p.append(part(s.box(3, 33, 24, 41), 7.5, 11.5))          # the large hall, southwest
    p.append(part(s.box(36.5, 62.5, 9.5, 19), 7.5, 11.5))     # east row, north
    p.append(part(s.box(36, 62, 28, 39), 7.5, 11.5))          # east row, middle
    p.append(part(s.box(36, 62, 47, 56), 7.5, 11.5))          # east row, south
    p.append(part(s.box(11, 29, 14, 20), 7.5, 10.0))          # the small hall north of the large one
    # The entrance block at the southwest corner, taller than the wall.
    p.append(part(s.box(0, 14, 52, 66), 0, 9.0))
    # The crenellated parapet along the west wall and the south wall, facing the sculpture yard.
    for o in range(2, 50, 4):
        p.append(part(s.box(0, 0.8, o, o + 2), 7.5, 8.5))
    for a in range(16, 70, 5):
        p.append(part(s.box(a, a + 2.4, 65.2, 66), 7.5, 8.5))
    o = s.box(0, 70.4, 0, 66)
    mark = ['...........',
            '...........',
            '..#####....',
            '..#####....',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '###########',
            '###########']
    # Seen from the sculpture yard to the southwest: the camera looks northeast.
    return {'o': [o], 'p': p, 'v': 45, 'g': mark}
