"""Museum of Cycladic Art, Athens: the main building at Neofytou Douka 4 (Ioannis Vikelas, opened 1986) and the
Stathatos Mansion on the corner of Vasilissis Sofias and Irodotou (Ernst Ziller, 1895; restored by Pavlos Kalligas,
given to the museum in 1991), which a glazed corridor joins to it.

Sources: OpenStreetMap's two footprints (way 220890927, "Museum of Cycladic Art", 6 levels; way 220890939, "Stathatos
Mansion"), the English Wikipedia article on the mansion (two near-symmetrical wings joined by a corner entrance with a
semicircular porch), and Wikimedia Commons photographs: the Neofytou Douka front ("Museum of Cycladic Art.jpg": a white
marble frame round a glass curtain wall four storeys high, over a marble entrance porch, with a top band of strip
windows) and the mansion from Vasilissis Sofias ("The Museum of Cycladic Art on August 3, 2020.jpg", "Stathatos Mansion
side.jpg", "Goulandris Museum of Cycladic Art, Athens - Joy of Museums.jpg"). Footprints are OpenStreetMap's. Heights
are estimates: the main building at six storeys, about 22 m; the mansion's cornice and balustrade about 13.5 m, the
corner pavilion's attic with its two statues about 16 m, the porch and its balcony about 7.5 m. The glazed link runs
through the garden behind the house next door (OSM way 220890925, not the museum's); its route could not be seen in
any photograph, so it is not drawn. Positions are metres east (e) and north (n) of the record's pin.
"""
import math


def draw(h):
    lat0, lon0 = h.pin
    k = math.cos(math.radians(lat0)) * 111320

    def ll(e, n):
        return [round(lon0 + e / k, 6), round(lat0 + n / 111320, 6)]

    def ring(pts):
        r = [ll(e, n) for e, n in pts]
        return r + [r[0]]

    def rect(ce, cn, bearing, half_along, half_out):
        b = math.radians(bearing)
        u, v = (math.sin(b), math.cos(b)), (math.cos(b), -math.sin(b))
        return ring([(ce + a * u[0] + o * v[0], cn + a * u[1] + o * v[1])
                     for a, o in ((-half_along, -half_out), (half_along, -half_out), (half_along, half_out), (-half_along, half_out))])

    def circle(ce, cn, r, n=28):
        return ring([(ce + r * math.cos(2 * math.pi * i / n), cn + r * math.sin(2 * math.pi * i / n)) for i in range(n)])

    part = h.part
    p = []
    # The main building, as OpenStreetMap outlines it; its street front on Neofytou Douka is the west side.
    main = [(-10.8, 16.0), (-14.4, -6.9), (-6.8, -8.1), (-7.2, -11.2), (4.6, -13.0), (5.0, -10.3), (11.5, -11.3),
            (14.4, 6.9), (2.7, 8.8), (3.1, 11.0), (0.6, 11.4), (1.1, 14.1)]
    p.append(part(ring(main), 0, 18.6))
    # The top storey of strip windows, a little in from the back and sides, and a plant room on the roof.
    top = [(-10.6, 14.6), (-13.9, -6.2), (-6.0, -7.4), (-6.3, -10.0), (4.0, -11.6), (4.4, -9.2), (10.5, -10.2),
           (13.0, 5.8), (0.0, 7.9), (0.6, 13.0)]
    p.append(part(ring(top), 18.6, 22.0))
    p.append(part(rect(0.0, 1.0, 9.3, 5.0, 4.0), 22.0, 24.5))
    # The marble entrance porch standing out from the glass front onto Neofytou Douka.
    p.append(part(rect(-13.4, 3.0, 9.3, 6.0, 1.4), 0, 5.6))
    # The Stathatos Mansion: its two wings under one balustraded cornice.
    stat = [(35.1, -2.8), (35.7, 0.2), (36.3, 1.8), (39.1, 3.1), (39.1, 3.6), (35.1, 2.6), (33.3, 9.0), (41.2, 11.2),
            (42.6, 6.1), (46.8, 7.2), (51.3, -7.8), (49.1, -8.3), (45.5, -11.5), (43.7, -16.1), (30.0, -14.3), (31.6, -2.6)]
    p.append(part(ring(stat), 0, 12.9))
    inner = [(36.0, -3.6), (36.8, 1.2), (34.3, 8.3), (40.6, 10.2), (42.0, 5.4), (46.1, 6.3), (50.4, -7.6),
             (45.0, -11.2), (43.2, -15.2), (30.8, -13.6), (32.3, -3.4)]
    p.append(part(ring(inner), 12.9, 13.8))
    # The corner pavilion facing the crossing, its attic carrying the two statues, and the round porch before it.
    p.append(part(rect(45.0, -9.4, 135, 4.0, 4.2), 0, 14.6))
    p.append(part(rect(44.6, -9.0, 135, 2.6, 2.8), 14.6, 16.2))
    p.append(part(circle(47.6, -12.0, 4.6), 0, 7.6))
    p.append(part(circle(47.6, -12.0, 4.9), 7.6, 8.4))
    o = [ring(main), ring([(35.1, -2.8), (35.7, 0.2), (36.3, 1.8), (39.1, 3.1), (39.1, 3.6), (35.1, 2.6), (33.3, 9.0),
                          (41.2, 11.2), (42.6, 6.1), (46.8, 7.2), (51.3, -7.8), (49.1, -8.3), (50.7, -9.0), (51.7, -9.7),
                          (52.4, -11.6), (51.8, -13.4), (50.0, -15.5), (46.6, -16.8), (45.0, -16.6), (43.9, -14.6),
                          (43.7, -16.1), (30.0, -14.3), (31.6, -2.6)])]
    # The mansion's corner as seen from Vasilissis Sofias: the statues on the attic, the balustrade, the arched porch.
    mark = ['....#.#....',
            '...#####...',
            '#.#######.#',
            '###########',
            '##.##.##.##',
            '###########',
            '#.###.###.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the crossing of Vasilissis Sofias and Irodotou the camera looks north-west at the mansion's corner,
    # with the main building behind it to the left.
    return {'o': o, 'p': p, 'v': 320, 'g': mark}
