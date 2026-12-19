"""TarraWarra Museum of Art, 313 Healesville-Yarra Glen Road, Healesville (Allan Powell, Powell & Glenn, 2003).

From OpenStreetMap's footprint of the museum (way 223965389), Esri World Imagery at zoom 18, and photographs on Powell
& Glenn's project page: the long west front seen across the dam, the entry court with its tall concrete columns round
the glass drum, the court's rammed-earth wall with framed openings, and a 2003 aerial from the south-west. The museum
is one long flat-roofed box cut into the hill, its west front of rammed earth and render facing the dam with a row of
small windows, which runs on past the drum; skylight bands run down its roof; at the south end a glass drum (the
entrance) stands behind that front's end and opens onto a court of free-standing columns, walled on the west by a
screen wall with openings and on the east by the curved, tapering rammed-earth wall of the approach from the car park.
No dimensions are published: the box's 71 m length and 25 to 30 m width are the mapped footprint (its rounded southern
tip is the drum), which fits the roof in the imagery; the heights are estimated from the photographs (the west front
about 8.5 m above the grass, the drum just above the roof, the columns a little below it, the screen wall about 4.5
m). The court walls and columns are placed from the imagery and the photographs. The Eva and Marc Besen Centre
(Kerstin Thompson Architects, opened March 2025), east of the museum partly under the former car park, is not drawn:
no imagery of it built was at hand. `along` runs up the west front, bearing 11 degrees; `out` runs east, away from the
dam; both from the pin.
"""


def draw(h):
    s0 = h.site(0)                 # metres east and north of the pin, for points taken from the map and the imagery
    s = h.site(11)                 # along the west front
    part = h.part

    def en(pts):
        return s0.ring([(n, e) for e, n in pts])

    p = []
    # The gallery box: the mapped footprint less its southern tip, which is the drum; set into the hill on the east.
    box = [(-3.0, 40.5), (14.9, 37.4), (15.2, 17.3), (9.7, -9.2), (5.5, -14.9), (1.5, -18.5), (-12.0, -17.9),
           (-14.6, -17.2), (-9.9, 9.1)]
    p.append(part(en(box), 0, 8.5))
    # Skylight bands down the roof, as the imagery shows four dark strips.
    for o0, o1 in ((-6.5, -4.5), (-2.0, 0.0), (2.5, 4.5), (7.0, 9.0)):
        p.append(part(s.box(-12, 33, o0, o1), 8.5, 9.1))
    # The glass drum at the south end, the entrance, a little above the roof.
    p.append(part(s0.circle(-23.6, -5.0, 6.6, 32), 0, 9.4))
    # The west front runs on at full height past the drum, as a narrow wing, to end some 71 m from the north corner.
    p.append(part(en([(-15.0, -17.2), (-12.0, -17.9), (-13.2, -31.0), (-16.4, -31.0)]), 0, 8.5))
    # The court's west screen wall, running on south from there, with its framed openings left out.
    p.append(part(en([(-16.4, -31.0), (-15.6, -31.0), (-19.2, -63.0), (-20.0, -63.0)]), 0, 4.5))
    # The court's south wall.
    p.append(part(en([(-20.0, -63.0), (-8.0, -61.5), (-8.0, -62.3), (-20.0, -63.8)]), 0, 4.5))
    # The curved, tapering east wall of the approach from the car park, down to the court.
    curve = [(11.6, -16.0), (11.0, -25.0), (9.2, -34.0), (6.6, -43.0), (3.4, -52.0)]
    p.append(part(en(curve + [(x - 0.8, y) for x, y in reversed(curve)]), 0, 5.5))
    # The free-standing concrete columns round the drum's south side.
    for e, n in ((-14.0, -33.0), (-11.0, -36.5), (-7.0, -38.5), (-2.5, -38.5), (1.5, -36.0), (-9.0, -44.0)):
        p.append(part(en([(e - 0.45, n - 0.45), (e + 0.45, n - 0.45), (e + 0.45, n + 0.45), (e - 0.45, n + 0.45)]), 0, 8.0))
    # The ground it covers: the mapped footprint and the walled court.
    o = en([(-3.0, 40.5), (14.9, 37.4), (15.2, 17.3), (9.7, -9.2), (5.5, -14.9), (11.6, -16.0), (11.0, -25.0),
            (9.2, -34.0), (6.6, -43.0), (3.4, -52.0), (-8.0, -62.3), (-20.0, -63.8), (-14.6, -17.2), (-9.9, 9.1)])
    # Its mark: the long low box with its row of small windows, the columns standing beside it in the court.
    mark = ['........#.#',
            '#######.#.#',
            '#.#.#.#.#.#',
            '#######.#.#',
            '###########']
    # Seen from across the dam, as in the photographs: the camera looks east at the west front.
    return {'o': [o], 'p': p, 'v': 101, 'g': mark}
