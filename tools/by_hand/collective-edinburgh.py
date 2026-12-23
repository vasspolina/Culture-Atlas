"""Collective, Edinburgh: the City Observatory enclosure on the summit of Calton Hill.

Inside the walled enclosure stand William Henry Playfair's City Observatory (1818), a Greek cross with a portico on
each face and a central dome; the City Dome (late 19th century, built for a 22-inch refractor) in the north-east
corner; Transit House on the west side; James Craig's Observatory House (1776, the Gothic tower, let by Collective)
in the south-west corner; the Playfair Monument in the south-east corner; and the two additions by Collective
Architecture (2018, begun by Malcolm Fraser Architects): the Hillside, an exhibition space dug into the ground north of
the observatory with a flat roof terrace, and the Lookout, a two-storey restaurant in the north-west corner whose glazed
end cantilevers over the wall and the hill.

Sources: OpenStreetMap (footprints of every building, the observatory's parts, heights for the observatory 10 m,
City Dome 15 m, Playfair Monument; the Lookout mapped as a two-storey building), Esri aerial imagery (the layout, the
green copper City Dome, the Lookout's roof), Wikipedia (City Observatory) and press on the 2018 scheme. No published
heights; all heights are estimates: observatory body 6 m, pediments to 8 m, dome to 11 m; City Dome drum 7 m, dome to
13 m; Observatory House 10 m with its tower to 13 m; Lookout 8 m; Hillside 3.5 m above the enclosure ground.

Positions are metres east (e) and north (n) of the pin, taken from OpenStreetMap; the aerial imagery sits about 7 m
north of it, so OpenStreetMap was trusted. The frame is h.site(0): along runs north, out runs east.
"""


def draw(h):
    part = h.part
    s = h.site(0)

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    def circle(e, n, r, k=32):
        return s.circle(n, e, r, k)

    p = []
    # The City Observatory (Playfair, 1818), as OpenStreetMap maps it: the cross-shaped body, a pediment at each arm's
    # end, and the dome over the centre.
    cross = [[-3.183598, 55.955019], [-3.183547, 55.955019], [-3.183546, 55.955047], [-3.183408, 55.955046],
             [-3.183408, 55.955018], [-3.183364, 55.955018], [-3.183365, 55.95494], [-3.18341, 55.954941],
             [-3.18341, 55.954913], [-3.18355, 55.954914], [-3.18355, 55.95494], [-3.1836, 55.95494],
             [-3.183598, 55.955019]]
    p.append(part(cross, 0, 6.5))
    # The porticos: each arm's end, a pedimented front to 8 m.
    porticos = [
        [[-3.183598, 55.955019], [-3.183626, 55.955019], [-3.183627, 55.954941], [-3.1836, 55.95494], [-3.183598, 55.955019]],
        [[-3.183408, 55.955062], [-3.183546, 55.955063], [-3.183546, 55.955047], [-3.183408, 55.955046], [-3.183408, 55.955062]],
        [[-3.183333, 55.955017], [-3.183364, 55.955018], [-3.183365, 55.95494], [-3.183334, 55.95494], [-3.183333, 55.955017]],
        [[-3.18341, 55.954913], [-3.18355, 55.954914], [-3.18355, 55.954898], [-3.183411, 55.954897], [-3.18341, 55.954913]],
    ]
    for r in porticos:
        p.append(part(r, 0, 6.0))
        p.append(part(r, 6.0, 8.0, 2.0, 'gabled'))
    # The square drum under the dome.
    p.append(part(box(0.0, 6.0, -5.5, 1.0), 6.5, 8.5))
    p.append(part(circle(3.0, -2.3, 2.6, 24), 8.5, 11.0, 2.5, 'dome'))

    # The City Dome, north-east corner: a round drum under a copper dome, with two low annexes on its east side.
    p.append(part(circle(26.5, 20.2, 6.3), 0, 7.0))
    p.append(part(circle(26.5, 20.2, 5.9), 7.0, 13.0, 6.0, 'dome'))
    p.append(part(box(30.5, 33.2, 14.0, 18.0), 0, 3.5))
    p.append(part(box(29.5, 33.2, 22.0, 26.5), 0, 3.5))

    # The Hillside (2018): dug into the ground north of the observatory, its flat roof a terrace.
    p.append(part(box(-6.0, 12.0, 10.0, 19.0), 0, 3.5))

    # The Lookout (2018): two storeys in the north-west corner, glazed end over the wall, a lopsided roof.
    p.append(part(box(-24.0, -14.0, 17.0, 27.0), 0, 6.5))
    p.append(part(box(-24.0, -14.0, 17.0, 27.0), 6.5, 8.5, 2.0, 'skillion'))

    # Transit House, west side: a small single-storey house with a hipped roof.
    transit = ring([(-23, -6), (-23, -10), (-29, -10), (-29, -6), (-27, -6), (-27, -4), (-25, -4), (-25, -6)])
    p.append(part(transit, 0, 5.0, 1.8, 'hipped'))

    # Observatory House (Craig, 1776), south-west corner: a three-storey block and its castellated round tower.
    p.append(part(box(-36.0, -30.0, -21.0, -13.0), 0, 9.0))
    p.append(part(box(-37.0, -28.0, -26.0, -20.5), 0, 10.0))
    p.append(part(circle(-39.0, -24.0, 3.2, 20), 0, 13.0))

    # The Playfair Monument, south-east corner: plinth, a colonnaded block and a low pyramid.
    p.append(part(box(28.0, 35.0, -26.0, -19.0), 0, 1.0))
    p.append(part(box(29.0, 34.0, -25.0, -20.0), 1.0, 8.5))
    p.append(part(box(29.0, 34.0, -25.0, -20.0), 8.5, 10.0, 1.5, 'pyramidal'))

    # The gate lodge in the middle of the south wall, and the kiosk by the east wall.
    p.append(part(box(-1.0, 6.0, -30.0, -28.0), 0, 4.0))
    p.append(part(box(27.0, 30.0, 0.0, 5.0), 0, 3.0))

    # The enclosure wall, 2.5 m, along OpenStreetMap's line.
    wall = [(-30, -15), (-29, -6), (-27, 11), (-26, 21), (-24, 27), (-20, 29), (20, 26.5), (33, 26), (33, -1)]
    for (e0, n0), (e1, n1) in zip(wall, wall[1:]):
        p.append(part(_strip(ring, e0, n0, e1, n1), 0, 2.5))
    for (e0, n0), (e1, n1) in [((-28, -27), (-1, -29)), ((6, -29), (29, -25)), ((33, -1), (33, -19))]:
        p.append(part(_strip(ring, e0, n0, e1, n1), 0, 2.5))

    outline = [cross, box(-6.0, 12.0, 10.0, 19.0), circle(26.5, 20.2, 6.3), box(-24.0, -14.0, 17.0, 27.0), transit,
               box(-37.0, -28.0, -26.0, -13.0)] + porticos
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the south-west, as from Princes Street and the hill's path: the observatory's south portico and dome,
    # with Craig's tower on the left and the City Dome behind on the right.
    return {'o': outline, 'p': p, 'v': 30, 'g': mark}


def _strip(ring, e0, n0, e1, n1, t=0.6):
    import math
    d = math.hypot(e1 - e0, n1 - n0)
    ue, un = (e1 - e0) / d, (n1 - n0) / d
    oe, on = -un * t / 2, ue * t / 2
    return ring([(e0 + oe, n0 + on), (e1 + oe, n1 + on), (e1 - oe, n1 - on), (e0 - oe, n0 - on)])
