"""Hoeryong Revolutionary History Museum, Hoeryong (architect and date not published).

A square, two-storey block of white concrete on a low podium, facing south-east over a paved square with lawns, with
a wooded hill behind it: ten bays of tall windows, round-headed upstairs, between flat pilasters, a solid panel at each
end, a deep flat cornice, and a central flight of steps to three doors. Behind the cornice a shallow hipped roof rises
to a raised flat-roofed clerestory in the middle. Sources: Koryo Tours' page on the museum (May 2020) and its one
photograph, the front seen straight on from the square; Esri World Imagery from above, which shows the hipped roof,
the clerestory and the front terrace. OpenStreetMap maps the footprint (way 202333865, tagged museum but unnamed, the
only museum-sized building near the pin); it fits the aerial view and is kept: 52 m along the front by 55 m deep.
That this building is the one in the photograph is a match of form (white two-storey square block, broad square in
front, hill behind), not a caption on a map. Published: two storeys (Koryo Tours). Everything else is an estimate:
the cornice at 15 m and the podium at 1.5 m are scaled from the people in the photograph against the 52 m front; the
roof's rise (2 m) and the clerestory (about 20 m by 30 m, 1.5 m above the roof) are read off the aerial view's shadows
and are the least certain figures. The sides and back were not seen from the ground. The frame is set at the middle
of the front: `along` runs with the front, from south-west to north-east; `out` runs forward from it, towards the
square, so the building lies at negative `out`.
"""


def draw(h):
    s = h.site(56.886, 42.444695, 129.748624)
    part = h.part
    HALF, DEEP = 26.0, 55.0
    PODIUM, WALL, RISE = 1.5, 15.0, 2.0
    p = []
    # The podium under the whole block, and the terrace and steps across the middle of the front.
    p.append(part(s.box(-HALF - 1, HALF + 1, -DEEP - 1, 0), 0, PODIUM))
    p.append(part(s.box(-15, 15, 0, 4), 0, PODIUM * 2 / 3))
    p.append(part(s.box(-11, 11, 4, 6), 0, PODIUM / 3))
    # The two storeys up to the cornice, and the deeper cornice slab.
    p.append(part(s.box(-HALF, HALF, -DEEP, 0), PODIUM, WALL - 0.8))
    p.append(part(s.box(-HALF - 0.6, HALF + 0.6, -DEEP - 0.6, 0.6), WALL - 0.8, WALL))
    # The shallow hipped roof behind the cornice, and the raised clerestory in its middle.
    p.append(part(s.box(-HALF + 0.5, HALF - 0.5, -DEEP + 0.5, -0.5), WALL, WALL + RISE, RISE, 'hipped'))
    p.append(part(s.box(-10, 10, -DEEP / 2 - 15, -DEEP / 2 + 15), WALL, WALL + RISE + 1.5))
    # The solid end panels of the front, standing a little proud of the window bays.
    for k in (-1, 1):
        a = sorted((k * HALF, k * (HALF - 4.5)))
        p.append(part(s.box(a[0], a[1], -2, 0.4), PODIUM, WALL - 0.8))
    # The frame of the three doors at the head of the steps.
    p.append(part(s.box(-6, 6, -0.5, 0.5), PODIUM, 6.5))
    return {
        'o': [s.box(-HALF - 1, HALF + 1, -DEEP - 1, 0), s.box(-15, 15, 0, 4), s.box(-11, 11, 4, 6)],
        'p': p,
        'v': 326.886,
        'g': [
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '...#####...',
        ],
    }
