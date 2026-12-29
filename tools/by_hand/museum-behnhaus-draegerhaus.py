"""Museum Behnhaus Drägerhaus, Königstraße 9-11, Lübeck: two eighteenth-century merchants' houses side by side, each with a deep tiled roof that
runs back from the street behind a straight cornice, and each with a long wing into the garden. The higher house to the south is the Behnhaus,
the lower one to the north the Drägerhaus, joined to it as a museum in 1981.

Measured: plan, the state's open 20 cm aerial with OpenStreetMap's and the open LoD2 outlines, which agree within about 0.5 m; heights above the
pavement, the state's open 20 cm surface model of 2023 (Behnhaus cornice 15.7 m, ridges 19.3 and 18.4, wing 11.2; Drägerhaus cornice 13.0,
ridge 17.7, wing 12.2). A frontal photograph gives the same 15.7 m for the Behnhaus.
Seen: the street front, and the garden side with both wings. Estimated: how the small roofs in the middle of the Drägerhaus meet.
Left out: the statues on the cornice, dormers and roof lights, the garden terraces, and the Overbeck pavilion, another institution's building.
The date: the museum's own site.

`along` runs from the street to the garden (bearing 92), `out` runs south along the street.
"""


def draw(h):
    s = h.site(92, 53.87028, 10.689935)
    r, b, part = s.ring, s.box, h.part
    garden, south, street, north = 92, 182, 272, 2

    def tilt(pts, eave, top, falls):
        q = part(r(pts), 0, top, top - eave, 'skillion')
        q[5] = falls
        return q
    # Behnhaus: the front house, its roof hipped to the street behind the cornice
    p = [part(r([(-21.6, -3.1), (-21.0, -3.1), (-22.2, 13.0), (-22.8, 13.0)]), 0, 15.7),
         tilt([(-22.2, 13.0), (-21.0, -3.1), (-19.2, 5.4)], 15.4, 19.3, street),
         tilt([(-19.2, 5.4), (-12.7, 5.4), (-12.7, 13.0), (-22.2, 13.0)], 13.4, 19.3, south),
         tilt([(-19.2, 5.4), (-21.0, -3.1), (-12.7, -3.1), (-12.7, 5.4)], 10.3, 19.3, north)]
    # its back house, hipped to the garden, with lower roofs on both sides
    p += [tilt([(-12.7, 4.1), (0.4, 4.1), (5.0, 8.4), (-12.7, 8.4)], 10.7, 18.4, south),
          tilt([(-12.7, 4.1), (-12.7, -1.0), (5.0, -1.0), (0.4, 4.1)], 12.6, 18.4, north),
          tilt([(0.4, 4.1), (5.0, -1.0), (5.0, 8.4)], 13.2, 18.4, garden),
          part(b(-12.7, 0, -3.1, -1.0), 0, 10.4), part(b(0, 5.0, -3.1, -1.0), 0, 12.6),
          tilt([(-12.7, 8.4), (-1.4, 8.4), (-1.4, 13.2), (-12.7, 13.2)], 10.5, 12.4, north),
          part(b(-1.4, 5.0, 8.4, 13.2), 0, 2.6)]
    # its garden wing
    p += [tilt([(5.0, 9.6), (22.0, 9.6), (25.0, 13.2), (5.0, 13.2)], 8.7, 11.2, south),
          tilt([(5.0, 9.6), (5.0, 5.4), (25.0, 5.4), (22.0, 9.6)], 8.7, 11.2, north),
          tilt([(22.0, 9.6), (25.0, 5.4), (25.0, 13.2)], 8.7, 11.2, garden)]
    # Drägerhaus: cornice, the large roof, and the small one north of it
    p += [part(r([(-21.1, -19.7), (-20.5, -19.7), (-21.0, -3.1), (-21.6, -3.1)]), 0, 13.0),
          tilt([(-21.0, -3.1), (-20.6, -14.7), (-16.5, -8.6)], 12.8, 17.7, street),
          tilt([(-16.5, -8.6), (-3.1, -8.6), (-3.1, -3.1), (-21.0, -3.1)], 10.0, 17.7, south),
          tilt([(-16.5, -8.6), (-20.6, -14.7), (-3.1, -14.7), (-3.1, -8.6)], 9.7, 17.7, north),
          tilt([(-20.6, -17.6), (-14.8, -17.6), (-14.8, -14.7), (-20.6, -14.7)], 10.2, 12.5, south),
          tilt([(-20.6, -17.6), (-20.5, -19.7), (-14.8, -19.6), (-14.8, -17.6)], 10.2, 12.5, north),
          tilt([(-14.8, -14.7), (-14.8, -19.4), (-8.5, -19.2), (-8.5, -14.7)], 8.8, 11.0, north)]
    # its cross roof and garden wing
    p += [tilt([(-2.2, -19.7), (-2.2, -12.0), (-4.2, -14.7), (-4.2, -19.7)], 10.8, 12.5, street),
          tilt([(-2.2, -19.7), (1.4, -19.7), (1.4, -14.2), (-2.2, -11.2)], 9.6, 12.5, garden),
          tilt([(-3.1, -11.2), (21.0, -11.2), (24.2, -8.0), (-3.1, -8.6)], 8.8, 12.2, south),
          tilt([(-2.2, -11.2), (1.4, -14.2), (24.2, -13.9), (21.0, -11.2)], 8.8, 12.2, north),
          tilt([(21.0, -11.2), (24.2, -13.9), (24.2, -8.0)], 8.8, 12.2, garden)]
    mark = ['....#######',
            '....#######',
            '#####.#.#.#',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.###',
            '#######.###']
    o = [r([(-21.1, -19.7), (1.4, -19.7), (1.4, -14.1), (24.2, -13.9), (24.2, -8.0), (-3.1, -8.6), (-3.1, -3.1), (5.0, -3.1), (5.0, 5.4), (25.0, 5.4),
            (25.0, 13.2), (-22.8, 13.0), (-21.6, -3.1)])]
    # The street front from the south-west.
    return {'o': o, 'p': p, 'v': 65, 'g': mark}
