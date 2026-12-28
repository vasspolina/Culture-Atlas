"""Lonnstrom Art Museum, Syvaraumankatu 41, Rauma: the villa of Teresia and Rafael Lonnstrom (finished 1942), a home museum since 1988.

A white plastered house under a steep green-tiled saddle roof, a lower wing towards the entrance court, a long dormer on the garden side and a
small one over the court; to the east, behind a low link, a square pavilion under a hipped roof.

Measured: all roofs and the plan, from the National Land Survey of Finland's open laser scan (2019), above the entrance court (5.5 m above sea):
main ridge 10.7 m, eaves 4.2; court wing 8.2 and 4.4; link 5.9; pavilion 8.2 and 3.3; dormers 7.3. OpenStreetMap's outline misses the court wing
and draws the pavilion too small, so it is not used. The ground falls 1 to 2 m to the north, west and east (a garage door stands under the west
gable); that drop is not drawn. Photographs show the main house and the court wing; the pavilion is known only from the scan and the satellite
picture. Estimated: its walls under the eaves. Year from Visit Finland; architect not found. Chimneys are left out.

`along` runs east with the main ridge (bearing 84.6), `out` south, towards the entrance court.
"""


def draw(h):
    s = h.site(84.6, 61.141107, 21.48649)
    n, e = 354.6, 84.6                      # the way the roofs fall
    p = [[[s.box(-12.7, 8.6, -4.0, 9.5)], 0, 10.7, 6.5, 'gabled', n, 0],
         # the wing on the entrance court
         [[s.box(-1.4, 7.2, 5.0, 19.0)], 0, 8.2, 3.8, 'gabled', e, 0],
         # dormers: garden side, court side
         h.part(s.box(-4.8, 0.4, -3.2, 0.0), 3.5, 7.3),
         h.part(s.box(-6.0, -1.4, 5.4, 7.5), 5.0, 7.3),
         # the low link and the square pavilion
         [[s.box(8.6, 14.0, -4.3, 5.4)], 0, 5.9, 2.4, 'gabled', n, 0],
         [[s.box(12.0, 28.4, -9.2, 6.4)], 0, 8.2, 4.9, 'hipped', n, 0]]
    ring = s.ring([(-12.7, -4.0), (12.0, -4.0), (12.0, -9.2), (28.4, -9.2), (28.4, 6.4), (12.0, 6.4), (12.0, 5.4), (8.6, 5.4),
                   (8.6, 9.5), (7.2, 9.5), (7.2, 19.0), (-1.4, 19.0), (-1.4, 9.5), (-12.7, 9.5)])
    mark = ['.#######...', '#########..', '##########.', '####.###.#.', '##########.', '#.##.#####.', '#.##.##.##.', '####.##.##.']
    return {'o': [ring], 'p': p, 'v': 25, 'g': mark}
