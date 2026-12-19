"""Severance Hall (Severance Music Center), 11001 Euclid Avenue, home of the Cleveland Orchestra (Walker and Weeks,
1929-31; restored and extended by David M. Schwarz, 1998-2000).

From the views of the south front across the lawn at East Boulevard (Wikimedia Commons, "Severance Hall (7811722938).jpg",
"Severance Hall (7811724482).jpg", "Severance Hall, University Circle, Cleveland, OH.jpg", "Severance Hall front.jpg"),
a side view from Euclid Avenue ("Severance Hall fall 01 (27492015985).jpg"), and Esri satellite imagery of the roof.
The Wikipedia article gives the plan: a domed rotunda behind the entrance, the auditorium and service spaces spread out
behind it in a fan. The roof seen from above: a twelve-sided rotunda in two set-back rings with a low pointed roof, a
fan-shaped auditorium roof running north-north-east from it (sloping sides round a flat top with a skylight), and flat
roofs of the two-storey wings filling the corner of Euclid Avenue and East Boulevard. No heights are published: all
are estimated from the photographs, taking the entrance doors as about 3.6 m: the cornice and balustrade of the main
block at 18.5 m, the six Ionic columns (paired at the ends and in the middle) about 9 m on a 6.4 m podium, the
pediment's apex near 22 m, the rotunda's plain attic to 23.5 m and its top ring to 25.5 m; the auditorium roof does not
show above the attic from the lawn, so it is kept under it. Plan positions are traced from the satellite image at
0.11 m a pixel and agree with OpenStreetMap's outline on the south and Euclid Avenue sides to about 2 m; the outline
`o` is OpenStreetMap's. `along` runs east along the south front, `out` runs south, towards the lawn; the origin is
the middle of the rotunda.
"""
import math


def draw(h):
    s = h.site(90, 41.506189, -81.609512)
    part = h.part
    p = []

    def gon(apothem, n=12):
        # A regular polygon round the rotunda's middle, a flat face to the front (out).
        r = apothem / math.cos(math.pi / n)
        return s.ring([(r * math.cos(math.radians(180 / n + 360 * i / n)), r * math.sin(math.radians(180 / n + 360 * i / n)))
                       for i in range(n)])

    # The main block, to the balustrade: the rotunda's base, the wing along East Boulevard and the wing along Euclid
    # Avenue, one flat roof as the satellite image shows it.
    p.append(part(s.ring([(-14.1, -54.4), (25.3, -53.9), (26.6, -50.8), (42.0, -35.4), (40.1, -22.8), (21.9, -4.1),
                          (19.7, 8.7), (11.3, 15.7), (-11.1, 15.2), (-17.8, 8.2), (-20.8, -2.5), (-16.1, -15.3),
                          (-20.0, -42.7), (-14.1, -43.3)]), 0, 18.5))
    # Low parts at the back that OpenStreetMap outlines beyond the wings' roofs: the north range and a court at the
    # north-west corner.
    p.append(part(s.ring([(-14.1, -56.6), (-4.1, -58.2), (9.1, -60.1), (9.3, -61.1), (29.5, -54.4), (26.6, -50.8),
                          (25.3, -53.9), (-14.1, -54.4)]), 0, 5.0))
    p.append(part(s.ring([(-24.7, -54.9), (-14.1, -56.6), (-14.1, -43.3), (-23.3, -44.3)]), 0, 6.0))
    # The auditorium: a fan widening to the north-north-east, its roof sloping in from all sides to a flat top.
    p.append(part(s.ring([(-8.8, -17.0), (2.9, -49.1), (25.3, -48.9), (18.0, -8.6)]), 0, 24.5, 3.5, 'mansard'))
    # The rotunda: the plain twelve-sided attic set back behind the balustrade, a narrower top ring, a low pointed roof.
    p.append(part(gon(15.6), 18.5, 23.5))
    p.append(part(gon(12.5), 23.5, 26.8, 1.3, 'pyramidal'))
    # The portico: the steps, the podium with its three doors, six columns, the entablature and the pediment, whose
    # ridge runs back into the building.
    p.append(part(s.box(-11.5, 11.5, 15.2, 22.0), 0, 0.8))
    p.append(part(s.box(-8.5, 8.5, 15.2, 19.2), 0, 7.2))
    for a in (-7.7, -6.2, -2.15, 2.15, 6.2, 7.7):
        p.append(part(s.circle(a, 18.4, 0.55, 12), 7.2, 16.2))
    p.append(part(s.box(-8.5, 8.5, 15.2, 19.2), 16.2, 18.5))
    q = part(s.box(-8.5, 8.5, 12.0, 19.2), 18.5, 21.9, 3.4, 'gabled')
    q[6] = 1
    p.append(q)
    # The ground the building stands on, as OpenStreetMap outlines it (way 108400841, "Severance Music Center").
    outline = [(-12.5, -57.0), (-24.7, -54.9), (-23.4, -45.4), (-17.4, -44.8), (-16.2, -34.4), (-15.9, -32.6),
               (-13.9, -17.8), (-17.0, -11.0), (-16.3, -3.5), (-15.8, 1.9), (-10.0, 7.5), (-11.4, 12.2), (-4.2, 14.5),
               (3.0, 16.8), (4.3, 12.4), (12.9, 11.0), (17.1, 7.4), (21.2, 2.8), (22.8, -5.2), (29.8, -12.7),
               (37.7, -21.3), (39.9, -23.7), (40.9, -22.8), (47.9, -30.3), (48.1, -31.8), (42.7, -36.8), (44.4, -38.9),
               (34.9, -47.9), (29.4, -53.3), (29.5, -54.4), (9.3, -61.1), (9.1, -60.1), (-4.1, -58.2)]
    # Its mark: the south front, the rotunda's attic over the pediment, the columns, the podium and its three doors.
    mark = ['..#######..',
            '...........',
            '....###....',
            '.#########.',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###',
            '###########']
    # Seen from the lawn at the corner of East Boulevard, as in the photographs: the camera looks north at the portico.
    return {'o': [s.ring(outline)], 'p': p, 'v': 5, 'g': mark}
