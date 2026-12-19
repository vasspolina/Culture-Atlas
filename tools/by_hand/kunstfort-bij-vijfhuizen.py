"""Kunstfort bij Vijfhuizen: the Fort bij Vijfhuizen of the Stelling van Amsterdam (Ministerie van Oorlog, built
from 1897, the fort building dated 1899 in the BAG; restored for the Kunstfort by Jan Boot, opened 2005).

From the Rijksdienst voor het Cultureel Erfgoed photographs on Wikimedia Commons (the gorge front across the fort
moat, "Hoofdgebouw, keelzijde", 20339340 and 20341747; two oblique aerials, 20242357 and 20242359), two later
views of the gorge front ("Vijfhuizen fort.jpg", "Fort bij Vijfhuizen.jpg") and the current PDOK orthophoto. The
fort building is a long, low concrete block under an earth cover: only its gorge front shows, a plain wall with doors
and small windows facing east-north-east onto a sunken gorge court, bent in the middle, with a low casemate block
standing out at each end of the court. Behind the wall the earth body runs back west, about as wide as the island's
crown, to a second, lower wing on the west side whose wall faces a lower court.

The footprint is OpenStreetMap's (BAG building 0394100000211044, way 1429165482; it matches the orthophoto): the
main arms, the two casemate blocks, the tails at either end, the passage west and the west wing. The earth body is
drawn over the main arms and the ground between them and the west wing, as the orthophoto shows it, out to where
the grass crown ends (north end at about 80 m, south end at about 85 m from the pin). No heights are published:
the gorge wall is taken as 5.0 m (doors about 3.4 m with their transoms, about 1.5 m of wall above), the earth
cover as a low mound rising about 1.5 m above the wall top, the casemate blocks as 4.5 m and the west wing as 4.0 m;
all estimates from the photographs. The row of small vent stacks along the wall top is in the photographs and the
orthophoto. `along` runs north, `out` runs east; positions are OpenStreetMap's, in metres east and north of the pin.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):            # (east, north) in metres from the pin
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The main building: the concrete block behind the gorge wall, with the tails at either end, to the wall's top.
    main = [(-7.5, 3.5), (-6.9, 12.8), (-3.0, 61.6), (-8.5, 81.6), (-2.9, 83.0), (-1.0, 85.1), (7.3, 50.1),
            (6.7, 39.7), (5.4, 23.4), (3.6, 1.8), (3.8, -2.4), (10.6, -43.4), (10.9, -45.3), (12.5, -55.2),
            (12.1, -56.5), (1.3, -87.6), (-6.3, -85.2), (-0.5, -68.4), (0.9, -55.2), (-7.2, -4.3)]
    p.append(part(ring(main), 0, 5.0))
    # The earth body over it, out to the west wing and the ends of the island's crown, as a low mound in steps:
    # flush with the gorge wall on the east, sloping down to the west and to the north and south ends.
    face = [(7.3, 50.1), (6.7, 39.7), (5.4, 23.4), (3.6, 1.8), (3.8, -2.4), (10.6, -43.4), (10.9, -45.3), (12.5, -55.2)]
    for lo, hi, pts in (
            (0, 2.0, [(-22, 80), (-8.5, 81.6), (-2.9, 83.0), (-1.0, 85.1)] + face +
             [(12.1, -56.5), (1.3, -87.6), (-6.3, -85.2), (-16, -70), (-25.3, -29), (-25.3, 27.5), (-21, 50)]),
            (2.0, 4.0, [(-18, 70), (-5, 74)] + face + [(4, -75), (-4, -73), (-12, -62), (-23, -29), (-23, 27.5), (-17, 50)]),
            (4.0, 5.0, [(-16, 66), (-3, 68)] + face + [(11, -58), (2, -70), (-9, -58), (-20.5, -28), (-20.5, 27.5), (-15, 48)])):
        p.append(part(ring(pts), lo, hi))
    # The earth cover above the wall top: two low steps, set back from the gorge wall.
    cap = [(-13, 62), (-3, 64), (4.6, 49.5), (3.9, 23.4), (2.0, 1.8), (2.3, -2.4), (9.0, -43.4), (9.5, -56),
           (0.5, -66), (-7, -56), (-18, -28), (-18, 27.5), (-12.5, 47)]
    p.append(part(ring(cap), 5.0, 5.9))
    crown = [(-10, 56), (-3, 58), (1.5, 48), (0.5, 23.4), (-1.5, 1.8), (-1.2, -2.4), (5.0, -43), (5.5, -54),
             (-1, -60), (-6, -52), (-15, -27), (-15, 27), (-10, 45)]
    p.append(part(ring(crown), 5.9, 6.5))
    # The two casemate blocks at the ends of the gorge court, standing out from the wall.
    p.append(part(ring([(6.7, 39.7), (13.7, 41.0), (14.7, 46.2), (13.9, 48.7), (7.3, 50.1)]), 0, 4.5))
    p.append(part(ring([(10.6, -45.3), (18.6, -46.5), (19.0, -46.7), (19.5, -47.2), (19.8, -53.1), (19.1, -54.0),
                        (12.5, -54.8)]), 0, 4.5))
    # The west wing, lower, with its own court on the west side; its roof is earth-covered too.
    west = [(-25.3, -3.2), (-24.2, -27.4), (-24.4, -28.9), (-25.9, -29.1), (-26.7, -20.5), (-32.0, -20.6),
            (-32.4, -14.3), (-34.1, -14.3), (-35.1, 11.2), (-33.6, 15.4), (-33.8, 17.7), (-28.1, 18.5), (-28.8, 27.4),
            (-25.3, 27.5)]
    p.append(part(ring(west), 0, 4.0))
    p.append(part(ring([(-25.3, -26), (-25.3, 25), (-31.5, 15.5), (-32.5, -12.5)]), 4.0, 4.5))
    # Vent stacks along the top of the gorge wall, about one per room bay.
    for e, n in ((5.3, 21), (4.7, 13), (4.1, 6), (4.2, -6), (5.4, -13), (6.6, -20), (7.8, -27), (9.0, -34.5), (4.3, 30)):
        p.append(part(s.box(n - 0.4, n + 0.4, e - 1.6, e - 0.8), 5.0, 5.8))

    # The ground the building stands on: OpenStreetMap's outline (BAG), in metres east and north of the pin.
    outline = [(-35.1, 11.2), (-33.6, 15.4), (-33.8, 17.7), (-28.1, 18.5), (-28.8, 27.4), (-26.6, 27.5), (-25.5, 0.8),
               (-24.0, 1.5), (-22.6, 2.2), (-22.6, 2.9), (-7.5, 3.5), (-7.5, 4.4), (-6.9, 12.8), (-3.0, 61.6),
               (-8.5, 81.6), (-2.9, 83.0), (-3.1, 84.6), (-1.8, 84.9), (-1.0, 85.1), (7.3, 50.1), (13.9, 48.7),
               (14.7, 46.2), (13.7, 41.0), (6.7, 39.7), (5.4, 23.4), (3.6, 1.8), (3.8, -2.4), (10.6, -43.4),
               (10.9, -45.3), (18.6, -46.5), (19.0, -46.7), (19.5, -47.2), (19.6, -47.5), (19.8, -53.1), (19.7, -53.4),
               (19.1, -54.0), (12.5, -54.8), (12.5, -55.2), (12.1, -56.5), (1.3, -87.6), (-0.9, -86.9), (-6.3, -85.2),
               (-0.5, -68.4), (2.1, -69.3), (2.7, -67.1), (0.9, -55.2), (-7.2, -4.3), (-22.3, -5.2), (-22.3, -4.7),
               (-23.9, -3.9), (-25.3, -3.2), (-24.2, -27.4), (-24.4, -28.9), (-24.8, -29.0), (-25.9, -29.1),
               (-26.7, -20.5), (-32.0, -20.6), (-32.4, -14.3), (-34.1, -14.3)]
    o = ring(outline)
    # Its mark: the gorge front, a long low wall with a row of doors under the earth's line, a casemate at each end.
    mark = ['...........',
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the gorge court side: the camera looks west-south-west at the wall.
    return {'o': [o], 'p': p, 'v': 260, 'g': mark}
