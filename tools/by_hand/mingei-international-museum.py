"""Mingei International Museum, in the House of Charm, 1439 El Prado, Balboa Park, San Diego (built 1915 for the
Panama-California Exposition as the Mining, later Indian Arts, Building, after Bertram Goodhue's plan with Carleton
Winslow; renamed the House of Charm in 1935; taken down and rebuilt to the old design in 1996; the museum's interior
reworked by LUCE et studio, reopened 2021). The building also holds ICA Central (the former San Diego Art Institute)
and rehearsal rooms of the Old Globe.

The famous side faces east onto the Plaza de Panama: a mission frontispiece with two belfries (the north one with a
second stage and a small cupola), a curved gable between them, and two round corbelled turrets with conical caps
flanking the arched entrance. Behind it the building is a plain two-storey block with flat roofs; on its west side,
over the Alcazar Garden, stands a square tower with an open belfry stage and a tiled cupola. Along the plaza, north
and south of the frontispiece, are open patios behind an arcaded wall (the Craft Cafe's terrace to the north).
Sources: OpenStreetMap's outline of the House of Charm (way 31240063), which matches Esri aerial imagery and is kept as
the outline (the patios are inside it); that imagery for the place of the frontispiece (its turrets at y = 7 and 15,
a red-tiled roof behind it), the west tower (its cupola seen from above), the open patios (umbrellas seen from above)
and a hipped roof over the south-east block; Wikimedia Commons photographs "Mingei International Museum 2013-10-20
13-40.jpg" and "Exterior of Mingei International Museum.jpg" (the frontispiece, head on), "Balboa Park, Mingi
Museum.JPG" and "Balboa Park, San Diego, California 14 2014-03-12.jpg" (the west tower), and
"PlazadePanamaWestViewPanamaCaliforniaExpo1915.jpg" (the plaza front in 1915). No heights are published: all are
estimated from the head-on photograph, scaled by the turrets' spacing measured on the aerial view (8.1 m): parapet
about 12.5 m, belfries to about 15.5 m with crowns to 17 and 18.5 m, turrets corbelled out from about 6.4 m with
cones to 12.8 m; the west tower's shaft about 16 m, its belfry 21 m, its cupola about 24 m. The patio arcade's height
(6 m), the hipped roof's height and the low corner blocks (7 m) are guesses.
The frame is plain east and north of the pin, in metres: `x` east, `y` north; the plaza front is at x = 18.7.
"""


def draw(h):
    s = h.site(90)                    # along = east, out = south
    part = h.part

    def box(x0, x1, y0, y1):
        return s.box(x0, x1, -y1, -y0)

    def ring(pts):
        return s.ring([(x, -y) for x, y in pts])

    p = []
    # The main two-storey block behind the plaza front, flat-roofed, as the outline gives it less the patios.
    main = [(-16.0, 36.8), (-15.8, 10.2), (-19.7, 10.2), (-19.6, -7.7), (-30.8, -7.7), (-30.8, -20.3), (-19.2, -20.2),
            (-19.2, -21.4), (-15.5, -21.4), (-15.5, -20.8), (-0.7, -20.7), (-0.7, -8.6), (12.8, -8.6), (12.8, 36.9)]
    p.append(part(ring(main), 0, 12.5))
    # The south-east block under a hipped roof.
    p.append(part(box(-0.7, 12.0, -22.7, -8.6), 0, 14.0, 1.8, 'hipped'))
    # The west tower over the Alcazar Garden: shaft, open belfry stage, tiled cupola.
    p.append(part(box(-22.3, -15.8, 3.6, 10.2), 0, 16.0))
    p.append(part(box(-21.9, -16.2, 4.0, 9.8), 16.0, 21.0))
    p.append(part(s.circle(-19.05, -6.9, 2.3), 21.0, 24.0, 3.0, 'dome'))
    # The frontispiece on the plaza: its block, the curved gable, two belfries, two corbelled turrets with cones.
    p.append(part(box(12.8, 18.7, 4.0, 17.7), 0, 12.5))
    p.append(part(box(17.6, 18.7, 8.8, 12.5), 12.5, 14.0, 1.0, 'round'))
    p.append(part(box(15.7, 18.7, 4.7, 8.8), 12.5, 17.0, 1.5, 'round'))
    p.append(part(box(15.7, 18.7, 12.5, 17.0), 12.5, 15.5))
    p.append(part(box(16.3, 18.3, 13.3, 16.2), 15.5, 17.3))
    p.append(part(s.circle(17.3, -14.75, 1.1), 17.3, 18.5, 1.2, 'dome'))
    for y in (7.1, 15.2):
        p.append(part(s.circle(19.2, -y, 1.9), 6.4, 12.8, 2.3, 'cone'))
    # The arcaded walls closing the open patios along the plaza, north and south of the frontispiece.
    p.append(part(box(18.0, 18.7, 17.7, 36.9), 0, 6.0))
    p.append(part(box(18.0, 18.8, -12.4, 4.0), 0, 6.0))
    # Low blocks at the plaza corners: by El Prado, and at the south end by the gateway.
    p.append(part(box(12.8, 18.6, 36.9, 40.4), 0, 7.0))
    p.append(part(box(12.0, 18.8, -18.1, -12.4), 0, 7.0))
    # The ground the building covers, as OpenStreetMap outlines it (x east, y north of the pin, metres).
    outline = [(-16.0, 36.8), (-15.8, 10.2), (-22.3, 10.2), (-22.2, 3.6), (-19.7, 3.6), (-19.6, -7.7), (-30.8, -7.7),
               (-30.8, -20.3), (-19.2, -20.2), (-19.2, -21.4), (-15.5, -21.4), (-15.5, -20.8), (-0.7, -20.7),
               (-0.7, -22.7), (12.1, -22.7), (12.0, -8.6), (13.2, -8.5), (13.3, -18.1), (18.8, -18.1), (18.7, 10.8),
               (18.6, 40.5), (12.8, 40.4), (12.8, 36.9)]
    o = [s.at(x, -y) for x, y in outline]
    # Its mark: the plaza front, two belfries with their bells, the curved gable, the turrets and the arched door.
    mark = ['.........#.',
            '.###....###',
            '.#.#....#.#',
            '.###.##.###',
            '###########',
            '#.#.....#.#',
            '###.....###',
            '#.#..#..#.#',
            '#...###...#',
            '#...#.#...#',
            '#...#.#...#']
    # Seen from the Plaza de Panama: the camera looks west at the frontispiece.
    return {'o': [o + [o[0]]], 'p': p, 'v': 270, 'g': mark}
