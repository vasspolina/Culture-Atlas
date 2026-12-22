"""Centro León (Centro Cultural Eduardo León Jimenes), Avenida 27 de Febrero, Santiago de los Caballeros
(Pedro José Borrell, Arquitectura del Sol; opened October 2003).

Sources: OpenStreetMap way 191565997 ("Centro Cultural Eduardo León Jimenes", tourism=museum), whose outline is a cluster
of square pavilions turned 45 degrees to the compass, all square to one another; Esri World Imagery over the site, which
shows the same cluster with flat roofs (most covered in rows of solar panels), two darker-roofed blocks on the north-west
side, white service roofs on the south-east and a small round raised skylight near the middle; the front photograph on
Wikimedia Commons ("Centro Leon Santiago.JPG"): a tall plain block with a full-height glazed bay, a framed doorway and
a deep cornice, over a pool with fountains. Published: a building of two levels and about 9,000 m2 on a 20,000 m2 site
(inmobiliario.do). Estimated: every height (entrance and the two dark blocks 12 m, the galleries 10 m, the service wing
7 m, the skylight to 13.5 m), the entrance's projection and the skylight's size.

`along` runs north-east (bearing 45) from the pin, `out` runs south-east; the north-west front, with the entrance bay,
lies at out = -39 to -49. Positions are OpenStreetMap's corners, rounded.
"""


def draw(h):
    s = h.site(45, 19.4632769, -70.6706827)
    part = h.part
    p = []
    # The entrance: the bay that stands forward on the north-west front, its cornice a little proud.
    p.append(part(s.box(-9.6, 10.0, -48.7, -30.0), 0, 11.5))
    p.append(part(s.box(-10.4, 10.8, -49.4, -38.0), 10.5, 12.3))
    # The two darker-roofed blocks either side of it.
    p.append(part(s.box(-32.0, -9.5, -38.7, -20.8), 0, 12.0))
    p.append(part(s.box(10.0, 32.7, -39.2, -21.3), 0, 12.0))
    # The middle of the cluster and the galleries round it, flat roofs under solar panels.
    p.append(part(s.box(-16.3, 16.4, -30.0, 16.9), 0, 10.0))
    p.append(part(s.box(12.8, 37.0, -17.4, 10.7), 0, 10.0))
    p.append(part(s.box(-31.7, -16.2, -12.4, 6.6), 0, 10.0))
    p.append(part(s.box(-32.3, -10.4, 6.6, 29.0), 0, 10.0))
    p.append(part(s.box(-10.4, 24.7, 16.9, 34.0), 0, 8.5))
    # The service wing on the south-east, lower, with white roofs.
    p.append(part(s.box(-16.0, 25.0, 34.0, 56.6), 0, 7.0))
    # The small round skylight near the middle.
    p.append(part(s.circle(-1.6, -3.6, 4.5, 24), 10.0, 11.5))
    p.append(part(s.circle(-1.6, -3.6, 4.5, 24), 11.5, 13.5, 2.0, 'cone'))
    # The ground the building covers, as OpenStreetMap outlines it, in (along, out).
    outline = [(12.8, -21.2), (12.8, -17.2), (36.8, -17.5), (37.1, 10.6), (16.3, 10.8), (16.4, 16.9), (24.5, 16.8),
               (25.1, 56.3), (-15.9, 56.8), (-16.2, 34.3), (-10.4, 34.2), (-10.4, 28.8), (-32.2, 29.0), (-32.4, 11.1),
               (-16.1, 11.0), (-16.1, 6.5), (-31.6, 6.7), (-31.8, -12.3), (-16.3, -12.5), (-16.4, -16.9), (-5.5, -17.0),
               (-5.6, -21.0), (-31.8, -20.7), (-32.0, -38.6), (-9.5, -38.9), (-9.6, -48.6), (9.9, -48.8), (10.0, -39.1),
               (32.6, -39.4), (32.8, -21.4)]
    # Its mark: the front as in the photograph, the cornice, the plain piers and the tall glazed bay with its doorway.
    mark = ['###########',
            '#.........#',
            '#..#####..#',
            '#..#...#..#',
            '#..#...#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    # The camera looks south-east at the north-west front and its entrance.
    return {'o': [s.ring(outline)], 'p': p, 'v': 135, 'g': mark}
