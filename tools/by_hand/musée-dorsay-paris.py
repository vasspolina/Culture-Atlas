"""Musée d'Orsay, Paris: the former Gare d'Orsay and its hotel (Victor Laloux, 1900; museum by ACT and Gae Aulenti, 1986).

OpenStreetMap maps the station as one outline, 173 m by 78 m, tagged 35 m, with no parts, so it stood as a slab. The
outline is right and is kept; the volumes on it are drawn from photographs on Wikimedia Commons (the Seine front from
the river, "Musée d'Orsay seen from the River Seine.jpg"; the roofs from the south-east, "Campus-St-Germain - Vue de
Paris - Musée Orsay.jpg"; the hotel's entrance front on the west) and from the train shed's published size (Wikipedia,
"Gare d'Orsay"): 138 m long, a span of 40 m, 32 m high inside. Published: that size, and so the barrel's place and its
top (35 m outside, which is also the mapped tag). Estimated from the photographs: the Seine front's cornice (21 m),
the pavilions (walls 30 m, roofs to 40 m, finials to 45 m), the hotel (24 m to the cornice, roofs to 31 m) and the
range along the rue de Lille. `along` runs east-south-east down the Seine front from the hotel's south-west corner;
`out` runs south, so the river front is at out = -77.5 and the rue de Lille at out = -2 or so. The pavilions with the
clocks stand at along = 28 to 50 and 148 to 172; the seven arches fill the 98 m between them.
"""


def draw(h):
    s = h.site(115.4, 48.859926, 2.325293)
    part = h.part
    outline = h.mapped['o']
    p = []
    # The Seine front: the vestibule behind the seven arches, under one long slate roof.
    p.append(part(s.box(50, 148, -77.5, -57), 0, 28.0, 7.0, 'mansard'))
    # The two end pavilions that carry the clocks: taller, a step forward, under square domed roofs with a finial.
    for a0, a1 in ((28, 50), (148, 172.3)):
        p.append(part(s.box(a0, a1, -79.6, -55), 0, 40.0, 10.0, 'mansard'))
        m = (a0 + a1) / 2
        p.append(part(s.box(m - 3, m + 3, -70.3, -64.3), 40.0, 45.0, 5.0, 'pyramidal'))
    # The train shed: a barrel 138 m long and 40 m across, from the hotel to the glazed gable at the east end.
    p.append(part(s.box(34, 172.3, -57, -17), 0, 21.0))
    for half, z0, z1 in ((20.0, 21.0, 25.0), (18.3, 25.0, 28.5), (15.6, 28.5, 31.5), (11.6, 31.5, 33.7), (6.2, 33.7, 35.0)):
        p.append(part(s.box(34, 172.3, -37 - half, -37 + half), z0, z1))
    # The range along the rue de Lille, lower than the shed.
    p.append(part(s.box(34, 173, -17, -3.2), 0, 23.0, 5.0, 'mansard'))
    # The hotel at the west end: a block across the whole width, its entrance front a step forward, two lanterns on it.
    p.append(part(s.box(0, 34, -76, -0.5), 0, 31.0, 7.0, 'mansard'))
    p.append(part(s.box(-15, 4, -48.2, -11.8), 0, 31.0, 7.0, 'mansard'))
    for o in (-45, -15):
        p.append(part(s.circle(-6, o, 2.6, 16), 31.0, 37.0, 2.5, 'dome'))
    # Its mark: the river front, the two clock pavilions with the arcade between them.
    mark = ['.#.......#.',
            '###.....###',
            '###.....###',
            '#.#######.#',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from across the Seine: the front faces north-north-east, so the camera looks south-south-west.
    return {'o': outline, 'p': p, 'v': 205, 'g': mark}
