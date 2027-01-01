"""Museu Nacional de Sao Tome e Principe: the Forte de Sao Sebastiao (1566-75) on the point at the east end of Ana Chaves bay.

A square fort of battered, yellow-washed walls with a pointed bastion at each corner and a small round sentry turret on each
bastion tip. Inside, on the level of the wall walk, stands a square house of four tiled, hipped ranges round a court, its
upper storey showing over the walls. A small white lighthouse with a red lantern (1928) stands on the wall walk in the
middle of the seaward, east side.

Sources: the outline, the house and its court from OpenStreetMap (relation 15094487, "Museu Nacional Forte Sao Sebastiao",
ways 1127980389 to 1127980392); Esri's aerial view; drone and ground photographs captioned as the fort and national museum
(arquipelagos.pt, a David Stanley photograph on Flickr, travel pages) showing it from the south, the west and from above.
Published: the lighthouse tower 6 m, its light 14 m above the sea (lighthouse lists). Read from photographs: the walls about
6.5 m (a parked car and people at the gate against the west wall), the house's upper storey 2.6 m above the wall walk to the
eaves, ridge 1.7 m more; the turrets; the 1.3 m masonry stand under the lighthouse. The bastions are simplified to OpenStreetMap's four-cornered shapes; the parapet is
not drawn apart from the wall walk.

`along` runs east (bearing 92.2, with the house's north wall), `out` runs south; the origin is the pin, in the court.
"""


def draw(h):
    s0 = h.site(90)             # OpenStreetMap's corners were read in this frame
    s = h.site(92.2)
    part, box = h.part, s.box
    WALL, EAVE, RIDGE = 6.5, 9.1, 10.8
    nw, ne, se, sw = (-11.8, -13.5), (13.7, -12.5), (12.6, 13.1), (-12.9, 12.2)      # the house's corners
    north = [(-21.9, -25.2), (-8.3, -22.1), (-8.3, -18.8), (1.0, -18.4), (10.2, -18.1), (10.6, -21.3), (24.5, -22.9), ne, nw]
    east = [(24.5, -22.9), (21.7, -7.3), (18.5, -7.5), (17.6, 1.2), (17.6, 9.9), (20.8, 10.0), (22.1, 25.8), se, ne]
    south = [(22.1, 25.8), (8.5, 22.9), (8.4, 19.7), (-0.9, 19.1), (-10.1, 18.6), (-10.5, 21.9), (-24.3, 23.7), sw, se]
    west = [(-24.3, 23.7), (-21.8, 8.1), (-18.6, 8.2), (-17.9, -0.5), (-17.8, -9.3), (-21.0, -9.4), (-21.9, -25.2), nw, sw]
    p = [part(s0.ring(r), 0, WALL) for r in (north, east, south, west)]
    outline = north[:7] + east[1:7] + south[1:7] + west[1:6]
    # The house: four hipped ranges round the court.
    A0, A1, O0, O1 = -12.3, 13.1, -13.0, 12.6
    C0, C1, D0, D1 = -4.8, 5.6, -5.6, 5.3
    for r in (box(A0, A1, O0, D0), box(A0, A1, D1, O1), box(A0, C0, O0, O1), box(C1, A1, O0, O1)):
        p.append(part(r, 0, RIDGE, RIDGE - EAVE, 'hipped'))
    # Sentry turrets on the bastion tips.
    for a, o in ((23.3, -21.9), (-20.8, -24.0), (-23.1, 22.6), (21.0, 24.6)):
        p.append(part(s0.circle(a, o, 0.9, 12), WALL, WALL + 2.8, 0.7, 'dome'))
    # The lighthouse on the east wall walk: a tapering white tower, gallery and lantern, 6 m in all, on a masonry stand.
    la, lo = 15.6, 1.0
    L = WALL + 1.3
    p += [part(s0.ring([(la - 1.9, lo - 1.9), (la + 1.9, lo - 1.9), (la + 1.9, lo + 1.9), (la - 1.9, lo + 1.9)]), WALL, L),
          part(s0.circle(la, lo, 1.3, 16), L, L + 2.0),
          part(s0.circle(la, lo, 1.05, 16), L + 2.0, L + 4.0),
          part(s0.circle(la, lo, 1.5, 16), L + 4.0, L + 4.3),
          part(s0.circle(la, lo, 0.85, 16), L + 4.3, L + 6.0, 0.6, 'dome')]
    mark = ['........#..',
            '.......###.',
            '........#..',
            '..####..#..',
            '.######.#..',
            '.######.#.#',
            '#.........#',
            '###########',
            '###########',
            '###########']
    return {'o': [s0.ring(outline)], 'p': p, 'v': 20, 'g': mark}
