"""Museo Nacional de Arte (MUNAL), Mexico City: the Palacio de Comunicaciones (Silvio Contri, 1904 to 1911; museum since 1982).

OpenStreetMap outlines the palace well (relation 14592229, "Museo Nacional de Arte"): the whole block between Calle
Tacuba and the Plaza Manuel Tolsa (south), Xicotencatl (east), Donceles (north) and Marconi (west), about 81 by 55 m,
with its one court, notched on its south side by the apse of the double staircase. It has no height there. The outline and
the court are kept as mapped. Heights are estimates from photographs on Wikimedia Commons: the main facade from the
plaza ("Main facade - Museo Nacional de Arte - Mexico 2024.jpg", "El Caballito and Museo Nacional de Arte, Mexico City,
2017.jpg", "Plaza Manuel Tolsa - Mexico 2024.jpg") and the view down onto the palace from the Torre Latinoamericana
("Museo Nacional de Arte desde la Torre Latinoamericana.JPG"), scaled by the mapped facade length and a passer-by. They
show a stone block of three tall storeys under a cornice at about 23.5 m and a parapet at about 26 m; at the middle of
the facade a raised crest of about 19 m with finials, to about 29 m; and on the roof a plain white attic storey, set
well back from the stone fronts and running round the court, to about 28 m, with two small plant rooms on it to about
31 m. No published heights were found.
`along` runs east-south-east along the main (south) facade from its west corner on Marconi; `out` runs south, so the
palace lies at negative `out`, the facade on the plaza at out = 0.
"""


def draw(h):
    s = h.site(98.9, 19.4362722, -99.1398341)
    part = h.part
    outer = [[-99.1397523, 19.4367675], [-99.1398341, 19.4362722], [-99.1390723, 19.4361602], [-99.1390506, 19.4362918],
             [-99.1390078, 19.4362855], [-99.1389693, 19.4365188], [-99.1390018, 19.4365236], [-99.1389803, 19.436654],
             [-99.1397523, 19.4367675]]
    court = [[-99.1395781, 19.4366589], [-99.1396118, 19.4364399], [-99.1394906, 19.4364228], [-99.1394816, 19.4364469],
             [-99.1394644, 19.4364667], [-99.1394411, 19.4364799], [-99.1394145, 19.4364849], [-99.1393877, 19.4364811],
             [-99.1393638, 19.436469], [-99.1393456, 19.43645], [-99.1393353, 19.4364264], [-99.139334, 19.4364008],
             [-99.139207, 19.4363845], [-99.1391732, 19.4366034], [-99.1395781, 19.4366589]]

    def offset(ring, d):
        """The ring moved d metres inward (negative: outward), corner by corner."""
        pts = [s.of(p) for p in ring[:-1]]
        n = len(pts)
        area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
        sign = 1 if area > 0 else -1
        lines = []
        for i in range(n):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
            L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            nx, ny = -(y1 - y0) / L * sign, (x1 - x0) / L * sign
            lines.append(((x0 + nx * d, y0 + ny * d), (x1 - x0, y1 - y0)))
        out = []
        for i in range(n):
            (p, r), (q, t) = lines[i - 1], lines[i]
            den = r[0] * t[1] - r[1] * t[0]
            if abs(den) < 1e-9:
                out.append(q)
                continue
            u = ((q[0] - p[0]) * t[1] - (q[1] - p[1]) * t[0]) / den
            out.append((p[0] + r[0] * u, p[1] + r[1] * u))
        return s.ring(out)

    p = []
    # The stone palace round its court, to the cornice.
    p.append([[outer, court], 0, 23.5, 0, '', None, 0])
    # The parapet and balustrade along the four fronts.
    p.append([[outer, offset(outer, 1.2)], 23.5, 26.0, 0, '', None, 0])
    # The white attic storey on the roof, set back from the fronts and running round the court.
    # (narrower on the north side, where the wing behind the court is only 9 m deep).
    attic = s.ring([(7.5, -7.5), (73.4, -7.5), (73.4, -22.4), (78.0, -22.4), (78.0, -33.7), (74.5, -33.7), (74.5, -53.0),
                    (7.5, -53.0)])
    p.append([[attic, offset(court, -1.5)], 23.5, 28.0, 0, '', None, 0])
    # The crest over the middle of the main facade, with its finials, and the raised corners of that front.
    p.append(part(s.box(30.5, 49.5, -3.0, 0.4), 23.5, 29.0))
    p.append(part(s.box(0.3, 5.0, -4.5, 0.0), 23.5, 27.0))
    p.append(part(s.box(76.0, 80.8, -4.5, 0.0), 23.5, 27.0))
    # The middle bays of that front, round the entrance, stand a little forward of it from the ground up.
    p.append(part(s.box(32.0, 48.0, -0.5, 0.6), 0, 23.5))
    # The raised corners at the back, on Donceles.
    p.append(part(s.box(0.3, 5.0, -55.5, -51.0), 23.5, 27.0))
    p.append(part(s.box(77.3, 81.8, -55.5, -51.0), 23.5, 27.0))
    # Two plant rooms on the attic over the front wing, as seen from the Torre Latinoamericana.
    p.append(part(s.box(26.5, 31.5, -17.0, -12.0), 28.0, 31.0))
    p.append(part(s.box(43.0, 48.0, -17.0, -12.0), 28.0, 31.0))
    # Its mark: the facade on the plaza, three storeys of windows under the crest.
    mark = ['.....#.....',
            '#...###...#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the Plaza Manuel Tolsa, past El Caballito: the camera looks north-north-east at the main facade.
    return {'o': [outer, court], 'p': p, 'v': 9, 'g': mark}
