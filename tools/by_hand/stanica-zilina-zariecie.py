"""Stanica Zilina-Zariecie: a small railway station, still a stop on the line to Rajec, whose house the arts group Truc
spherique runs as a cultural centre. One storey under a big steep hipped roof, with a lower wing of the same kind to the
south, a glazed porch and a flat canopy on the side of the track.

Measured: the outline (the Slovak state building set in EUBUCCO, which fits the roof on Esri's aerial picture better than
OpenStreetMap's) and the height, 10.7 m to the ridge (the same set). Three photographs from the bridge above the track
(tikzilina.eu and two others) solved together with that plan give 10.5 m without being told it, eaves at 3.5, the ridge
of the wing at 9.4 and the ends of both ridges, all +-0.25.
Estimated: how far the eaves stand out, and the depth of the porch. The canopy's outline is from the aerial picture. The
west side is known from above only. The stage of containers and the hall under the bridge are not drawn.

`along` runs east, towards the track; `out` runs south. Heights are from the platform.
"""


def draw(h):
    s = h.site(90, 49.2183, 18.73098)
    part, b = h.part, s.box
    p = [
        # Walls under the eaves: the main house and the wing.
        part(b(-13.6, -0.3, -22.1, -4.1), 0, 3.4),
        part(b(-13.6, -2.9, -4.1, 6.7), 0, 3.4),
        # The roofs. The wing's runs on into the main one.
        part(b(-14.1, 0.3, -22.6, -3.6), 3.3, 10.7, 7.2, 'hipped'),
        part(b(-14.0, -2.4, -15.6, 7.2), 3.3, 9.3, 5.8, 'hipped'),
        # The glazed porch, and the canopy that turns the corner over it.
        part(b(-0.3, 2.0, -7.6, -3.6), 0, 3.0),
        part(s.ring([(0.2, -11.3), (3.0, -11.3), (3.0, -1.0), (-2.3, -1.0), (-2.3, -3.5), (0.2, -3.5)]), 3.0, 3.3),
    ]
    o = s.ring([(-14.1, -22.6), (0.3, -22.6), (0.3, -7.6), (2.0, -7.6), (2.0, -3.6), (-2.4, -3.6), (-2.4, 7.2), (-14.1, 7.2)])
    # From the track: the low wing's roof running into the high one, the canopy, the glazed front.
    mark = ['......##...',
            '.....####..',
            '.########..',
            '##########.',
            '##########.',
            '###########',
            '###########',
            '...........',
            '##.########',
            '##.#.#.#.##',
            '####.#.#.##']
    return {'o': [o], 'p': p, 'v': 300, 'g': mark}
