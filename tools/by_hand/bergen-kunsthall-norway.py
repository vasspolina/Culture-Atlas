"""Bergen Kunsthall, Rasmus Meyers allé 5 (Ole Landmark, 1934 to 1935, for Bergens Kunstforening; functionalist).

From three photographs on Wikimedia Commons: the front from the park by Lille Lungegårdsvann ("Bergen kunsthall.jpg"),
the east corner from the plaza by Rasmus Meyers samlinger ("BergenKunsthall.jpg") and the entrance ("Bergen Kunsthall
art gallery and Landmark café ... Photo 2018-03-18.jpg"). A long two-storey rendered box: tall plain wall with a row of
small windows below, a continuous band of steel clerestory windows under a projecting cornice, and above it a low
set-back attic. On the front, about two fifths of the way from the east end, the entrance sits in a shallow frame that
rises to the clerestory sill, with a flat canopy over the doors.

The footprint is OpenStreetMap's way 133607327 (52 by 20 m, near rectangular; its west end abuts the Stenersen
building), used as it is. No heights are published: the cornice at 10.5 m (OSM gives 10 m) and the attic to 12.3 m are
estimated from the photographs, scaled from the ground-floor windows and doors; the entrance frame (6 m wide, 7.2 m
high), the canopy at about 3.5 m, the cornice overhang and the attic setback are also estimates.

`along` runs east-south-east along Rasmus Meyers allé from the building's north-west corner (where it meets the
Stenersen building); `out` runs square to it, away from the allé, so the front is at out = 0 and the back at out = 20.
"""


def draw(h):
    s = h.site(112.5, 60.3898824, 5.3261397)
    part = h.part
    o = [[5.3261397, 60.3898824], [5.3260346, 60.3897418], [5.3260309, 60.389711], [5.3268785, 60.3895356],
         [5.3270198, 60.3896986], [5.3265903, 60.389784], [5.3261397, 60.3898824]]
    p = []
    # The body: the solid walls up to the clerestory sill, on a low plinth, and the window band above them.
    p.append(part(s.ring([(-0.1, -0.1), (27.1, 0.5), (52.7, 0.3), (52.4, 20.2), (1.7, 20.0), (0.5, 16.8)]), 0, 0.8))
    p.append([[o], 0.8, 7.4, 0, '', None, 0])
    p.append(part(s.ring([(0.2, 0.2), (27.1, 0.8), (52.4, 0.6), (52.1, 19.9), (2.0, 19.7), (0.8, 16.6)]), 7.4, 10.0))
    # The cornice, a thin slab overhanging the walls.
    p.append(part(s.ring([(-0.5, -0.5), (53.1, -0.5), (53.1, 20.6), (2.0, 20.6), (0.2, 17.0)]), 10.0, 10.5))
    # The attic, set back behind the cornice.
    p.append(part(s.box(1.8, 51.4, 1.2, 18.8), 10.5, 12.3))
    # The entrance frame on the front, rising to the clerestory sill, and the canopy over the doors.
    p.append(part(s.box(28.0, 34.0, -0.7, 0.2), 0, 7.2))
    p.append(part(s.box(27.4, 35.0, -2.6, -0.7), 3.3, 3.7))
    # The entrance steps.
    p.append(part(s.box(28.5, 33.5, -3.4, -0.7), 0, 0.9))
    # The broad steps up to the side door on the east end, from the plaza by Rasmus Meyers samlinger.
    for i, (depth, top) in enumerate(((4.2, 0.4), (3.0, 0.8), (1.8, 1.2))):
        p.append(part(s.box(52.3, 52.3 + depth, 3.5 + i * 0.6, 15.0 - i * 0.6), 0, top))
    # Its mark: the front, attic over the cornice, the clerestory band, the entrance frame left of middle.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###...#####',
            '#.#...#.#.#',
            '###...#####',
            '###########']
    # Seen from the park across the allé: the camera looks south-south-west at the front.
    return {'o': [o], 'p': p, 'v': 202, 'g': mark}
