"""documenta, Kassel: the documenta-Halle, Du-Ry-Strasse 1 (Jochem Jourdan and Bernhard Mueller, Jourdan & Mueller PAS;
competition 1989, opened for documenta IX in 1992).

documenta is an exhibition. Its organiser runs three buildings in Kassel: the Fridericianum (its own record,
fridericianum-kassel), the documenta archiv and the documenta-Halle. The record's source points to OpenStreetMap way
61690065, the documenta-Halle, so that building is the one drawn here. It stands on the edge of the slope
(the "Auehang") where the Friedrichsplatz drops to the Karlsaue, below the Staatstheater. It is a long, low building
that bends with the slope edge. The front to the park is glass along one curve, with concrete columns standing in front
of it. Its head is a glass entrance hall under a thin, overhanging flat roof, which faces the square at the west end.

Sources: OpenStreetMap's outline (way 61690065), which matches the building's own floor plan (documenta, "documenta
Halle, Grundriss EG / KG", 1:350, 2018); Esri aerial imagery; photographs from the Friedrichsplatz (Wikimedia
Commons "Documenta-Halle.jpg", "Documenta-Halle de Kassel.JPG", "D14 documenta Halle 2017-07-07.JPG", "D15 - documenta
Halle 2022-06-20.JPG" and "D15 - documenta Halle 2022-07-09.JPG"; documenta's own exterior photograph by Nicolas
Wefers); interior views of the high hall and the side-lit hall (documenta). No photograph of the park side was found.
Order from west to east, as plan and aerial agree: the entrance hall; the block of Kabinett 1 to 3, under a low gabled
roof glazed on its south slope, with the side-lit hall along the glass front south of it; the cafeteria; the high hall
("Grosse Halle"), turned to run east-north-east, under a glazed gabled roof; Kabinett 4 and a link block at the east
end.

Published (documenta's hire page): the high hall is 50 x 18 m and 12 m high; the side-lit hall is 39 x 10 m and 8 m high;
the cabinets are 8.5 x 12 m and 8.5 m high; the cafeteria is 11 x 15 m and 12 m high. The high hall, the cafeteria and
Kabinett 4 stand on the lower floor (KG) and rise through the ground floor. Heights here are measured from the
Friedrichsplatz, the level of the entrance, which is how the building is seen. On the park side the lower floor
lies partly in the slope. Estimated: the lower floor about 3.5 m below the square; the entrance hall 7 m to its roof slab,
which overhangs by about 2.5 m; the cabinet block 10 m to the eaves and 12.5 m to the ridge (its gable shows above
the entrance hall in the photographs); the side-lit hall and the cafeteria 9 m; the high hall 9 m to the eaves and
11.5 m to the ridge; Kabinett 4 and the link 6.5 m. The colonnade canopy in front of the glass, about 3.5 m deep at
about 8 m, is read from the aerial and the entrance photographs.

The frame is plain east and north: `along` runs east, `out` runs south, from a point (51.3121, 9.4995) near the middle of
the cabinet block. The glass front is the arc of OpenStreetMap's south side, a circle of about 135 m radius whose
centre lies north, under the Staatstheater. The pin stands on the high hall's roof.
"""
import math

def circle(a, b, c):
    """The circle through three points (east, north)."""
    (x1, y1), (x2, y2), (x3, y3) = a, b, c
    d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    ux = ((x1 * x1 + y1 * y1) * (y2 - y3) + (x2 * x2 + y2 * y2) * (y3 - y1) + (x3 * x3 + y3 * y3) * (y1 - y2)) / d
    uy = ((x1 * x1 + y1 * y1) * (x3 - x2) + (x2 * x2 + y2 * y2) * (x1 - x3) + (x3 * x3 + y3 * y3) * (x2 - x1)) / d
    return ux, uy, math.hypot(x1 - ux, y1 - uy)


def draw(h):
    s = h.site(90, 51.3121, 9.4995)
    part = h.part
    cx, cy, r = circle((-70.3, -4.3), (-9.9, -17.3), (53.1, -0.3))

    def south(e, grow=0.0):
        """The glass front's north coordinate at east e; grow > 0 moves the line out, into the park."""
        rr = r + grow
        return cy - math.sqrt(rr * rr - (e - cx) ** 2)

    def arc(e0, e1, grow=0.0, n=12):
        return [(e0 + (e1 - e0) * i / n, south(e0 + (e1 - e0) * i / n, grow)) for i in range(n + 1)]

    def ring(pts):
        # (east, north) to the frame's (along, out)
        return s.ring([(e, -n) for e, n in pts])

    p = []
    # The entrance hall and the foyer behind it, to its roof slab; the north wall slants out towards the square.
    west = [(-39.4, -1.3), (-65.2, 7.9), (-68.2, 0.7)] + arc(-70.3, -39.4, n=10)
    p.append(part(ring(west), 0, 6.4))
    # The thin roof slab, overhanging the glass on the square and on the north side.
    p.append(part(ring([(-39.4, 0.6), (-65.8, 10.3), (-70.8, 1.4), (-73.0, -4.0), (-70.3, south(-70.3)),
                        (-56.0, south(-56.0)), (-39.4, south(-39.4))]), 6.4, 7.0))
    # The block of Kabinett 1 to 3, under its low gabled roof (ridge east-west, glazed on the south slope).
    p.append(part(ring([(-39.4, -7.0), (-5.9, -7.0), (-5.9, 3.9), (-39.0, 5.0)]), 0, 12.5, 2.5, 'gabled'))
    # The side-lit hall along the glass front, south of the cabinets.
    p.append(part(ring([(-39.4, -7.0), (-5.9, -7.0)] + arc(-5.9, -39.4)), 0, 9.0))
    # The cafeteria, between the cabinets and the high hall, to the high hall's west wall.
    ha = math.radians(69.8)                              # the high hall's axis, from its north-west corner
    u, v = (math.sin(ha), math.cos(ha)), (math.cos(ha), -math.sin(ha))
    hx, hy = 7.1, 1.0

    def hall(a, o):
        return (hx + a * u[0] + o * v[0], hy + a * u[1] + o * v[1])
    sw = hall(0, 16.3)                                   # where the west wall meets the glass front
    p.append(part(ring([(-5.9, 4.7), (7.1, 4.3), (hx, hy), sw] + arc(sw[0], -5.9)), 0, 9.0))
    # The high hall: walls on the outline (north wall straight, south wall the glass curve), and the glazed gable.
    se = (53.1, -0.3)
    p.append(part(ring([(hx, hy), (50.3, 16.9), (52.4, 1.7), se] + arc(se[0], sw[0])), 0, 9.0))
    p.append(part(ring([hall(0.5, 0.5), hall(45.5, 0.5), hall(45.5, 14.5), hall(0.5, 14.5)]), 9.0, 11.5, 2.5, 'gabled'))
    # Kabinett 4 and the link block at the east end, as outlined.
    p.append(part(ring([(52.4, 1.7), (55.6, 3.0), (53.5, 8.6), (58.2, 11.4), (60.3, 8.1), (62.9, 11.1), (65.2, 14.3),
                        (67.2, 17.5), (68.8, 20.9), (64.8, 25.2), (54.5, 17.2), (50.8, 15.6)]), 0, 6.5))
    # The colonnade canopy in front of the glass front, from the entrance hall to the high hall.
    p.append(part(ring(arc(-70.0, 50.0, 0.0, 30) + arc(50.0, -70.0, 3.5, 30)), 7.6, 8.1))

    # The ground the building covers: OpenStreetMap's outline.
    outline = [(53.1, -0.3), (52.4, 1.7), (55.6, 3.0), (53.5, 8.6), (58.2, 11.4), (60.3, 8.1), (62.9, 11.1),
               (65.2, 14.3), (67.2, 17.5), (68.8, 20.9), (64.8, 25.2), (54.5, 17.2), (50.8, 15.6), (50.3, 16.9),
               (7.1, 1.0), (7.1, 4.3), (-5.9, 4.7), (-5.9, 3.9), (-39.0, 5.0), (-39.4, -1.3), (-65.2, 7.9),
               (-68.2, 0.7), (-70.3, -4.3)] + arc(-70.3, 53.1, n=24)[1:-1]
    # Its mark: the glass entrance hall under its overhanging roof, the cabinets' gable behind.
    mark = ['......#....',
            '....#####..',
            '..#########',
            '###########',
            '.#.......#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.']
    # Seen from the Friedrichsplatz, as in the photographs: the camera looks east-south-east at the entrance hall.
    return {'o': [ring(outline)], 'p': p, 'v': 105, 'g': mark}
