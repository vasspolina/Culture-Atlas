"""Masterworks Museum of Bermuda Art, Botanical Gardens, Paget: the former Arrowroot Factory beside Camden House,
rebuilt and enlarged for the Masterworks Foundation and opened in 2008. A long gallery under one white Bermuda roof;
on the court side the entrance bay, two floors under a gable with the arched door below, and south of it the taller
two-floor wing with a parapet (the Fraser Family Wing); a low wing closes the court on the north.

The ground is OpenStreetMap's way 834197246, which carries the museum's name and which Esri World Imagery bears out;
its corners are squared here. The court front comes from photographs with "masterworks" over the door (bermuda.com,
gotobermuda.com, foreverbermuda.com, fathomaway.com). Nothing is published for the heights. Read from the
photographs: the entrance bay, two floors, 5.6 m to the eaves and 6.8 m to the gable (the door and its arch); the
wing beside it 7.2 m to the parapet; the gallery's eaves on the court 3.2 m and its ridge level with the entrance
gable; the north wing one floor. Estimated: the roof behind the wing's parapet and the small annex on the east
side (3 m), which no photograph shows.

`along` runs with the gallery (bearing 153, south-south-east), `out` runs to the court, west-south-west; both from the
corner where the north wing meets the gallery.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(153, lat - 3.2 / 111320, lon - 3.9 / 94100)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    body = [(-14, -14.5), (-14, -4.7), (-8.7, -4.7), (-8.7, -2), (-5.7, -2), (-5.7, 0), (22, 0), (22, -14.5)]
    p.append(h.part(s.ring(body), 0, 3.2))
    add(-8.7, 22, -14.5, 0, 3.2, 6.8, 3.6, 'hipped')
    add(-14, -8.7, -14.5, -4.7, 3.2, 5.6, 2.4, 'hipped')
    # The north wing of the court.
    add(-5.7, 0, -2, 9.4, 0, 3)
    add(-5.7, 0, -2, 9.4, 3, 4.8, 1.8, 'hipped')
    # The entrance bay under its gable, and the two-floor wing south of it.
    add(10.4, 14.2, -3.7, 1.3, 0, 6.8, 1.2, 'gabled')
    add(14.2, 26.5, -6.3, 0, 0, 7.2)
    add(14.8, 25.9, -5.7, -.6, 7.2, 8.4, 1.2, 'hipped')
    # The annex on the east side.
    add(13.6, 21.2, -17.4, -14.5, 0, 3)

    outline = [s.ring([(-14, -14.5), (-14, -4.7), (-8.7, -4.7), (-8.7, -2), (-5.7, -2), (-5.7, 9.4), (0, 9.4), (0, 0),
                       (10.4, 0), (10.4, 1.3), (14.2, 1.3), (14.2, 0), (26.5, 0), (26.5, -6.3), (22, -6.3),
                       (22, -14.5), (21.2, -14.5), (21.2, -17.4), (13.6, -17.4), (13.6, -14.5)])]
    # The long white roof, the gabled entrance bay with its arched door, the taller wing on the right.
    mark = ['.......####',
            '.....#.####',
            '..########.',
            '.######.###',
            '####.##.#.#',
            '#######.###',
            '####.#.####',
            '####.#.####']
    return {'o': outline, 'p': p, 'v': 63, 'g': mark}
