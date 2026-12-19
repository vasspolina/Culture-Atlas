"""Folger Shakespeare Library, 201 East Capitol Street SE, Washington (Paul Philippe Cret, 1929-32; rear additions 1959
and Hartman-Cox 1977-83; KieranTimberlake renovation 2020-24).

Sources: OpenStreetMap's footprint (way 67460587, named and tagged Q728116), which matches the aerial imagery to a metre
or two: a block 68.7 m along East Capitol Street and 35-36 m deep. The north front from the street (Wikimedia Commons,
"Folger Shakespeare Library (53830789502).jpg", 2024) and Cret's East Capitol Street elevation ("Folger facade (Cret).jpg"):
one marble block with a flat cornice, a slightly raised attic over the seven-window middle, and blank end bays with the
doors. Esri aerial views from before and during the renovation: a flat main roof with a small penthouse near the
northwest corner, and a lower rear middle (the reading-room additions) with four small roof lights.
Published: the plan (OSM). Estimated from the photograph, scaled by the 68.7 m frontage: the cornice at 14.2 m (OSM's
10.88 m is too low), the attic at 14.7 m; the rear middle at about 10 m and its roof lights at 12.5 m, from the aerials.
The 2024 entrances and the Adams Pavilion lie below grade, under the front lawn and the sloping east and west gardens:
only the low front terrace over the pavilion (0.9 m, from the photograph and the aerial) stands above ground, so the
entrances themselves are not drawn.
`along` runs east along East Capitol Street from the pin; `out` runs south, away from the street. The north front is
at out = -14.7, the end walls at along = -34.6 and 34.
"""


def draw(h):
    s = h.site(90, 38.88942, -77.00279)
    part = h.part
    p = []
    # The main block to the cornice: the whole front range, and the west and east wings running back beside the rear
    # middle (their inner notches follow OSM).
    p.append(part(s.box(-34.6, 34.0, -14.6, 2.3), 0, 14.2))
    p.append(part(s.ring([(-34.6, 2.3), (-16.8, 2.3), (-16.8, 11.9), (-18.7, 11.9), (-18.7, 20.0), (-34.6, 20.0)]), 0, 14.2))
    p.append(part(s.ring([(16.2, 2.3), (34.0, 2.3), (34.0, 19.3), (18.4, 19.3), (18.4, 11.6), (16.2, 11.6)]), 0, 14.2))
    # The attic over the seven tall windows, a little higher than the end bays.
    p.append(part(s.box(-10.5, 10.5, -14.6, -9.0), 14.2, 14.7))
    # The small penthouse on the roof near the northwest corner.
    p.append(part(s.box(-27.5, -20.5, -9.3, -1.2), 14.2, 16.4))
    # The rear middle: the reading-room additions, lower than the main block, with four small gabled roof lights.
    p.append(part(s.ring([(-16.8, 2.3), (16.2, 2.3), (16.2, 20.7), (15.4, 20.7), (15.4, 21.3), (-15.5, 21.3),
                          (-15.5, 20.9), (-16.8, 20.9)]), 0, 10.0))
    for a in (-10.5, -3.5, 3.5, 10.5):
        p.append(part(s.box(a - 2.4, a + 2.4, 3.0, 7.0), 10.0, 12.5, 1.2, 'gabled'))
    # The 2024 front terrace over the Adams Pavilion, between the street and the north front.
    p.append(part(s.box(-31.0, 31.0, -24.0, -14.7), 0, 0.9))
    # The ground the building stands on: OpenStreetMap's outline, in metres along and out from the pin.
    outline = [(34.0, -14.7), (34.0, -11.6), (34.1, 19.2), (18.4, 19.3), (18.4, 11.6), (16.2, 11.6), (16.2, 20.7),
               (15.4, 20.7), (15.4, 21.3), (-15.5, 21.3), (-15.5, 20.9), (-16.8, 20.9), (-16.8, 11.9), (-18.7, 11.9),
               (-18.7, 20.0), (-34.6, 20.0), (-34.7, -14.5), (-32.1, -14.5), (-25.9, -14.6), (4.7, -14.6), (27.5, -14.7)]
    o = s.ring(outline)
    # Its mark: the north front, the raised attic over the tall windows between the blank end bays, on its terrace.
    mark = ['...#####...',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###########']
    # The famous side faces north onto East Capitol Street: the camera looks south.
    return {'o': [o], 'p': p, 'v': 180, 'g': mark}
