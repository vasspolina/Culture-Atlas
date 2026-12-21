"""The Noguchi Museum, 9-01 33rd Road, Long Island City, Queens (a 1920s photo-engraving plant bought by Isamu Noguchi
in 1974, with his cinder-block building on the site of a gas station; opened 1985; renovated 2004 and 2008-10).

The block is a wedge between Vernon Boulevard (north-north-west), 10th Street (east) and 33rd Road (south). The two
buildings are OpenStreetMap's outlines, which fit the roofs on aerial imagery (Esri World Imagery): the brick plant
along Vernon Boulevard to the sharp corner on 10th Street, and the cinder-block building at the west end, where the
visitors' entrance opens on 33rd Road (Wikimedia Commons, "Noguchi Museum.JPG"). The garden fills the rest of the
wedge behind a wall. Published: two storeys, 24,000 sq ft (Wikipedia). The heights are estimates: the brick building
about 9.5 m to its parapet, from the view of the corner of Vernon Boulevard and 10th Street ("Noguchi museum017.JPG":
a raised ground floor, two tall storeys of windows); the cinder-block building 11.1 m, the height New York's survey gives
it in OpenStreetMap; the rooftop plant, the skylight along the cinder-block roof and the garden wall (3 m) from the
aerial view. `along` runs with Vernon Boulevard, east-north-east from the west corner of the brick building to the
corner on 10th Street (about 63 m); `out` runs from the Vernon Boulevard frontage into the block, toward 33rd Road.
"""


def draw(h):
    s = h.site(64.7, 40.7669142, -73.9380032)
    part = h.part
    # The two buildings, as OpenStreetMap outlines them ([lon, lat]).
    brick = [(-73.9376713, 40.7668848), (-73.9379272, 40.7667917), (-73.9380032, 40.7669142), (-73.9373287, 40.7671561),
             (-73.9373221, 40.7671453), (-73.9375246, 40.7668328), (-73.9376125, 40.766864)]
    block = [(-73.9380946, 40.7667355), (-73.9381037, 40.766723), (-73.9381836, 40.766751), (-73.9382581, 40.766779),
             (-73.9382247, 40.7668348), (-73.9380032, 40.7669142), (-73.9379272, 40.7667917), (-73.937959, 40.766781)]
    # The lot: both buildings and the garden.
    lot = [(-73.9382247, 40.7668348), (-73.9373287, 40.7671561), (-73.9373221, 40.7671453), (-73.9375246, 40.7668328),
           (-73.9376894, 40.7665784), (-73.9378455, 40.7666326), (-73.9381037, 40.766723), (-73.9381836, 40.766751),
           (-73.9382581, 40.766779)]

    def ring(pts):
        r = [list(q) for q in pts]
        return r + [r[0]]
    p = []
    # The brick plant: one flat mass to its parapet, the sharp corner on 10th Street.
    p.append(part(ring(brick), 0, 9.5))
    # Its roof plant: the air-handling housings in the middle of the roof, seen from above.
    p.append(part(s.box(22, 40, 3, 11), 9.5, 11.3))
    p.append(part(s.box(10, 20, 5, 10), 9.5, 10.8))
    p.append(part(s.box(42, 50, 3, 8), 9.5, 10.8))
    # The cinder-block building at the west end, a storey's parapet higher, with a long skylight down its roof.
    p.append(part(ring(block), 0, 11.1))
    sa = [s.of(q) for q in block]
    a_mid = sum(a for a, o in sa) / len(sa)
    o_mid = sum(o for a, o in sa) / len(sa)
    p.append(part(s.box(a_mid - 9, a_mid + 9, o_mid - 1.6, o_mid + 1.6), 11.1, 12.1, 1.0, 'round'))
    # The garden wall along 33rd Road and 10th Street, from the cinder-block building round to the brick one.
    wall = [s.of(q) for q in [(-73.9381037, 40.766723), (-73.9378455, 40.7666326), (-73.9376894, 40.7665784),
                              (-73.9375246, 40.7668328)]]
    sl = [s.of(q) for q in lot]
    ca, co = sum(a for a, o in sl) / len(sl), sum(o for a, o in sl) / len(sl)
    for (a0, o0), (a1, o1) in zip(wall, wall[1:]):
        da, do = a1 - a0, o1 - o0
        n = (da * da + do * do) ** 0.5
        ia, io = -do / n * 0.45, da / n * 0.45      # the wall's thickness, turned into the garden
        if ia * (ca - a0) + io * (co - o0) < 0:
            ia, io = -ia, -io
        p.append(part(s.ring([(a0, o0), (a1, o1), (a1 + ia, o1 + io), (a0 + ia, o0 + io)]), 0, 3.0))
    # Its mark: the brick corner on Vernon Boulevard and 10th Street, its long front of tall windows running away.
    mark = ['.........##',
            '......#####',
            '...########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner of Vernon Boulevard and 10th Street, the camera looking south-west down the long front.
    return {'o': [ring(lot)], 'p': p, 'v': 225, 'g': mark}
