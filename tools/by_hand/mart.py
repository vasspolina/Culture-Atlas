"""Mart, Museo di arte moderna e contemporanea di Trento e Rovereto, Corso Bettini 43 (Mario Botta with Giulio
Andreolli, designed from 1988, opened 15 December 2002).

The museum stands behind two eighteenth-century palazzi on Corso Bettini and is reached by a narrow passage between
them. Neither palazzo belongs to it (Palazzo dell'Annona holds the civic library, Palazzo Alberti Poja is separate),
and neither does the Auditorium Melotti, the low stone block that wraps the museum's south-west corner; none is drawn.

Sources: OpenStreetMap's building relation "Mart" (1919518) and its parts, which fit the roof seen in Esri aerial
imagery (a stone block of about 90 by 67 m set with skylight boxes, the glazed dome over the round piazza and the
narrow gap where the passage comes in from the west); Wikimedia Commons photographs "MART - ingresso.jpg" (the view
down the passage from Corso Bettini) and "MART di Rovereto - Area esterna.jpg" (the piazza looking back to the
street, upper storeys cantilevered over a recessed ground floor, the glass bridge across the gap). Published: the
piazza's 40 m diameter and the dome's greatest height, given as 23 m in one source and 25 m in another (24 m drawn); a
9 m oculus. Estimated: the block's height of 13 m (OpenStreetMap gives 12 m to the roof and 13 m to the skylights;
the width of the gap in the passage photograph scales the flanking blocks at about 12 to 13 m); the ground floor
round the piazza recessed to a 22 m radius under a soffit at 6.5 m; the bridge at 6.5 to 10 m.

`along` runs north, with the museum's west front and Corso Bettini; `out` runs east, from the passage into the
museum. The frame's origin is the centre of the piazza.
"""
import math


def draw(h):
    s = h.site(355.5, 45.894006, 11.044646)
    part = h.part
    p = []
    R = 19.6                       # the piazza, as the upper storeys ring it and the dome springs from them
    TOP, SOFFIT = 13.0, 6.5

    def arc(r, deg0, deg1, n=12):
        return [(r * math.cos(math.radians(deg0 + (deg1 - deg0) * i / n)),
                 r * math.sin(math.radians(deg0 + (deg1 - deg0) * i / n))) for i in range(n + 1)]

    def quarters(r):
        """The block in four pieces round a round void of radius r, leaving the passage's gap on the west."""
        gn, gs = 2.1, -3.1         # the gap's north and south sides
        nw = [(gn, -29.4), (43.2, -29.3), (43.5, 0.0)] + arc(r, 0, math.degrees(math.atan2(-math.sqrt(r * r - gn * gn), gn)))
        ne = [(43.5, 0.0), (43.9, 37.2), (0.0, 37.6)] + arc(r, 90, 0)
        se = [(0.0, 37.6), (-46.5, 38.0), (-46.45, 0.0)] + arc(r, 180, 90)
        sw = [(-46.45, 0.0), (-46.4, -29.6), (gs, -29.55)] + arc(r, 360 + math.degrees(math.atan2(-math.sqrt(r * r - gs * gs), gs)), 180)
        return [s.ring(q) for q in (nw, ne, se, sw)]

    # The ground floor, set back round the piazza under the cantilever.
    for ring in quarters(22.0):
        p.append(part(ring, 0, SOFFIT))
    # The two storeys above, out to the edge of the piazza, and the skylit roof.
    for ring in quarters(R):
        p.append(part(ring, SOFFIT, TOP))
    # The glass bridge across the gap, on the piazza's edge.
    p.append(part(s.box(-3.1, 2.1, -24.0, -20.5), SOFFIT, 10.0))
    # The dome: steel and glass in six steps from the top of the walls to the 9 m oculus at 24 m, open over the gap.
    c, rs2 = 1.96, 506.0           # the sphere through (19.6 m, 13 m) and (4.5 m, 24 m)
    z, steps = TOP, 6
    for i in range(steps):
        z1 = TOP + (24.0 - TOP) * (i + 1) / steps
        r = math.sqrt(rs2 - ((z + z1) / 2 - c) ** 2)
        p.append(part(s.arc(0, 0, 4.5, min(r, R), 276, 618, 40), round(z, 2), round(z1, 2)))
        z = z1
    # The ground it covers: the block and the piazza, with the passage's gap on the west.
    o = s.ring([(43.2, -29.3), (43.9, 37.2), (-46.5, 38.0), (-46.4, -29.6), (-3.1, -29.55), (-3.1, -19.4),
                (2.1, -19.4), (2.1, -29.4)])
    # Its mark: the view down the passage, the two stone blocks, the bridge between them and the dome's ring above.
    mark = ['...#####...',
            '.##.....##.',
            '####...####',
            '####...####',
            '####...####',
            '###########',
            '####...####',
            '####...####',
            '####...####',
            '####...####',
            '####...####']
    # Seen from Corso Bettini, as in the photographs: the camera looks east down the passage at the piazza.
    return {'o': [o], 'p': p, 'v': 85.5, 'g': mark}
