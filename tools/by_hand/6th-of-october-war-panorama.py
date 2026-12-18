"""6th of October War Panorama, Salah Salem Street, Heliopolis, Cairo (opened 5 October 1989; built with North Korean
architects and Mansudae Overseas Projects; run by the Egyptian armed forces' military museums department).

A drum of about 45 m across, fort-like, with a crenellated parapet, flanked by two low crenellated halls (the
"Steadfastness and Challenge" hall to the west-southwest and the "Crossing" hall to the east-northeast). Sources: the
building's OpenStreetMap way 39457150 (the drum, a 20-point circle of radius 22.5 m, 13 m from the pin; OSM maps
nothing else of the building), Esri World Imagery for the two halls' footprints and the central roof lantern,
the site model shown in the museum's hall (Wikimedia Commons, "6th of October War Panorama 40.jpg" to "42.jpg") for
the arrangement and for which side is the front, and the front views on Commons ("6th of October War Panorama 17.jpg",
"24.jpg", "28.jpg", February 2025, taken late in the morning with the sun on the front: so the front faces
south-southeast, away from the fountain plaza and the gate on Salah Salem). No height or diameter is published.
The diameter is OSM's; every height is estimated from the front photographs, scaled by the drum's width: the
podium about 2 m (the entrance stairs), the canopy ring at about 8.7 m, the crenellations at about 28 m, the halls at
about 12.6 m. The halls' plans (about 21 by 31 m each) are read off the satellite image and may be a few metres out.
The forecourt kiosks, the weapon courts and the separate halls further out are left out.
`along` runs east-northeast along the front (bearing 70), `out` runs towards the front (south-southeast); the
drum's centre, the middle of OSM's circle, is at along = 0, out = 0.
"""


def draw(h):
    s = h.site(70, 30.073873, 31.306998)
    part = h.part
    p = []
    # The red podium the drum and the halls stand on, with the front terrace round the drum and the stairs.
    p.append(part(s.box(-49, 49, -15.5, 18), 0, 2.0))
    p.append(part(s.circle(0, 0, 26.0), 0, 2.0))
    p.append(part(s.box(-11, 11, 25, 28.5), 0, 1.4))
    p.append(part(s.box(-11, 11, 28.5, 31), 0, 0.7))
    # The drum: the ground floor set back under a projecting canopy ring, a band of windows, the tall panelled wall,
    # a second band of windows, a flaring cornice and the crenellated parapet.
    p.append(part(s.circle(0, 0, 21.0), 2.0, 6.8))
    p.append(part(s.circle(0, 0, 23.3), 6.8, 8.7))
    p.append(part(s.circle(0, 0, 22.0), 8.7, 11.7))
    p.append(part(s.circle(0, 0, 21.6), 11.7, 21.8))
    p.append(part(s.circle(0, 0, 22.0), 21.8, 23.6))
    p.append(part(s.circle(0, 0, 22.5), 23.6, 24.7))
    p.append(part(s.circle(0, 0, 23.0), 24.7, 25.8))
    for a0 in (0, 90, 180, 270):
        p.append(part(s.arc(0, 0, 22.1, 23.0, a0, a0 + 90, 12), 25.8, 28.0))
    # The octagonal lantern in the middle of the roof (the satellite image; its height a guess).
    p.append(part(s.circle(0, 0, 3.3, 8), 25.8, 29.5, 1.0, 'pyramidal'))
    # The two halls either side: a lower block with the relief on its front, a cornice, and a crenellated upper storey
    # round a skylit court; a low link joins each to the drum.
    for sign in (-1, 1):
        a_in, a_out = sorted((sign * 27.0, sign * 48.0))
        p.append(part(s.box(a_in, a_out, -15.0, 16.0), 2.0, 7.6))
        p.append(part(s.box(a_in - 0.7, a_out + 0.7, -15.7, 16.7), 7.6, 9.6))
        c_in, c_out = sorted((sign * 28.0, sign * 47.0))
        p.append(part(s.box(c_in, c_out, -14.5, 15.0), 9.6, 12.6))
        l_in, l_out = sorted((sign * 19.0, sign * 27.5))
        p.append(part(s.box(l_in, l_out, -11.0, 11.0), 2.0, 7.6))
    # The ground it covers: the two halls and the drum between them, bulging past them to front and back.
    import math
    pts = [(-48.5, -15.5), (-48.5, 16.7), (-16.25, 16.7)]
    pts += [(23.3 * math.cos(math.radians(d)), 23.3 * math.sin(math.radians(d))) for d in range(130, 49, -10)]
    pts += [(16.25, 16.7), (48.5, 16.7), (48.5, -15.5), (17.4, -15.5)]
    pts += [(23.3 * math.cos(math.radians(d)), 23.3 * math.sin(math.radians(d))) for d in range(310, 229, -10)]
    pts += [(-17.4, -15.5)]
    o = s.ring(pts)
    # Its mark: the crenellated drum with its panelled wall over the canopy, the two low crenellated halls beside it.
    mark = ['..#.#.#.#..',
            '.#########.',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '#.#######.#',
            '###########',
            '###########',
            '####...####']
    # The front faces south-southeast: the camera looks north-northwest at it.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
