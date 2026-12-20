"""Hollyhock House, 4800 Hollywood Boulevard, on Olive Hill in Barnsdall Art Park (Frank Lloyd Wright, 1919-1921).

The footprint is OpenStreetMap's (relation 6246565, from the Los Angeles County building outlines): a U of wings round
the central patio, with the 21 m entrance loggia running north to the motor court, the living room's bay to the west and
the bedroom wing's end to the south-east. It matches the Esri aerial view (taken about 4 m further west there) wing for
wing. No other space's drawing covers the house; the Municipal Art Gallery and the Gallery Theatre in the park are
separate buildings and are not drawn.

From the English Wikipedia article: wings round a patio, dining and kitchen to the north, living and music rooms to the
west, bedrooms to the south; the bedroom wing's upper storey crosses the patio's east end as a bridge over a
4.9 by 7.9 m passage to the round pool; flat roofs at several levels with parapets; hollyhock friezes 2.0 to 2.4 m above
the water table, with the walls above sloping inward at 10 degrees; the living room ceiling 3.7 m. From photographs
(Wikimedia Commons: "Aline Barnsdall Complex (9736565582).jpg", "Large terraced pool.jpg", the Shulman view of the patio
colonnade, "Hollyhock House entrance.JPG"): the living-room block stands about twice as high as the one-storey wings; the
bridge over the pool passage about two and a half times the opening. The heights are estimates from those photographs:
one-storey wings 4.6 m, living room 7.0 m, the bedroom wing's upper storey 7.8 m, the loggia 3.2 m, the patio stair's
finials 6 m. The sloping upper walls are drawn as a step in at the frieze.

`along` runs north, `out` runs east, in metres from the pin, which stands in the patio.
"""


def draw(h):
    s = h.site(0, 34.100026, -118.294336)
    part = h.part

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    p = []

    def wing(e0, e1, n0, n1, top, base=0.0, frieze=2.8, step=0.35):
        """A wall up to the frieze, then the sloping upper wall drawn as a step in."""
        if base < frieze:
            p.append(part(box(e0, e1, n0, n1), base, frieze))
        p.append(part(box(e0 + step, e1 - step, n0 + step, n1 - step), max(base, frieze), top))

    # North wing: music room and entrance hall, then the dining room and kitchen behind the patio colonnade.
    wing(-14.7, -0.1, -1.8, 5.5, 4.6)
    wing(-0.1, 9.9, -1.8, 2.7, 4.6)
    # West wing: the interior loggia and the living room, raised above the rest, with its low bay and balcony to the west.
    wing(-14.6, -4.8, -11.5, -1.8, 4.6)
    wing(-14.6, -7.2, -11.0, -1.0, 7.0)
    wing(-23.1, -14.6, -11.6, -3.6, 3.6, frieze=2.4)
    # South wing: the alcove, study and bedrooms along the patio's south side.
    wing(-14.6, -9.3, -20.5, -11.2, 4.6)
    wing(-9.3, 9.6, -19.3, -11.2, 4.6)
    # East wing, ground storey: north and south of the passage that runs under the bridge to the round pool.
    wing(9.9, 14.8, -16.0, -10.6, 4.6)
    wing(9.9, 14.8, -2.6, 6.1, 4.6)
    wing(14.8, 17.1, -22.0, -16.0, 4.0, frieze=2.4)
    wing(9.6, 14.0, -29.5, -16.0, 4.6)
    # The bridge over the passage, and the bedroom wing's upper storey that runs on from it along the east side.
    p.append(part(box(9.9, 14.8, -10.6, -2.6), 3.0, 4.6))
    p.append(part(box(10.3, 14.6, -24.0, 6.0), 4.6, 7.8))
    # The entrance loggia running north to the motor court, and the vestibule at its end.
    p.append(part(box(-9.7, -6.3, 5.5, 26.6), 0, 3.2))
    p.append(part(box(-12.7, -9.7, 22.8, 24.8), 0, 3.2))
    # The finials either side of the concrete stair that climbs from the patio's west end to the roofs.
    for n in (-10.6, -2.4):
        p.append(part(box(-4.8, -4.0, n - 0.4, n + 0.4), 0, 6.0))

    outer = s.ring([(n, e) for e, n in [
        (11.6, -29.0), (11.2, -29.0), (11.2, -23.8), (10.3, -23.9), (10.3, -21.1), (9.6, -21.1), (9.6, -19.3),
        (-8.0, -19.3), (-8.0, -18.2), (-9.3, -18.2), (-9.3, -20.4), (-14.6, -20.5), (-14.6, -11.5), (-23.1, -11.6),
        (-23.1, -3.6), (-14.6, -3.5), (-14.7, 5.5), (-9.6, 5.5), (-9.7, 22.8), (-12.7, 22.8), (-12.7, 24.8),
        (-9.7, 24.8), (-9.7, 26.6), (-6.4, 26.6), (-6.3, 17.5), (-7.3, 17.5), (-7.2, 5.5), (-0.1, 5.5), (-0.1, 2.7),
        (9.3, 2.7), (9.3, 1.9), (11.3, 1.9), (11.3, 2.7), (10.9, 2.7), (10.8, 6.1), (14.7, 6.1), (14.8, -16.0),
        (17.1, -16.0), (17.1, -22.0), (14.9, -22.1), (15.0, -23.7), (13.9, -23.7), (13.9, -28.8), (13.6, -28.8),
        (13.6, -29.5), (11.6, -29.5)]])
    # Its mark: the west front, the living-room block with its sloping top over the low wings and the hollyhock frieze.
    mark = ['...........',
            '...#####...',
            '..#######..',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from the lawn to the west, as in most photographs: the camera looks east at the living room and the patio stair.
    return {'o': [outer], 'p': p, 'v': 80, 'g': mark}
