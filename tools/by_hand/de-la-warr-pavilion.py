"""De La Warr Pavilion, Marina, Bexhill-on-Sea (Erich Mendelsohn and Serge Chermayeff, 1935; restored 2005).

From the south view from the sea terrace (Wikimedia Commons, "De La Warr Pavilion, Bexhill.jpg") and OpenStreetMap's
outline, which is right and is kept: a long white block on the seafront, the auditorium with its stage house at the west
end, a two-storey east wing of restaurant and lounge with a cantilevered balcony along its whole sea front, and between
them the three-storey centre with the two glazed stair drums, the half-round one to the sea (two balconies wrapped round
it and a thin canopy over its open top floor) and the round one to the Marina on the north. Positions are OpenStreetMap's.
Heights are estimates read from the photograph against a storey of about 4 m (published: two storeys with a three-storey
centre): east wing roof 8.4 m, drum canopy 12.2 m, auditorium 11 m, stage house 13.5 m. The western service parts and the
low wings at the auditorium's corners are OpenStreetMap's own, as mapped.
`e` and `n` are metres east and north of the pin (the frame's `along` runs east, `out` runs south).
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part

    def P(pts):
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return P([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    def half(ce, cn, rx, ry, k=18):
        # half an ellipse bulging south from the line n = cn
        return P([(ce + rx * math.cos(math.pi + math.pi * i / k), cn + ry * math.sin(math.pi + math.pi * i / k)) for i in range(k + 1)])

    def oval(ce, cn, rx, ry, k=24):
        return P([(ce + rx * math.cos(2 * math.pi * i / k), cn + ry * math.sin(2 * math.pi * i / k)) for i in range(k)])

    p = []
    # West: the auditorium, its stage house, and the low service and corner parts, as OpenStreetMap has them.
    p.append(part(box(-42.8, -4.7, -5.4, 18.8), 0, 11.0))
    p.append(part(box(-52.4, -42.7, -1.9, 13.2), 0, 13.5))
    p.append(part(box(-52.4, -42.8, -5.1, -1.9), 0, 9.6))
    p.append(part(box(-52.3, -42.7, 13.1, 18.9), 0, 9.6))
    p.append(part(box(-57.9, -52.3, -5.0, 18.9), 0, 6.4))
    p.append(part(P([(-52.4, -5.1), (-41.7, -5.2), (-41.8, -26.8), (-65.0, -26.6), (-65.0, -21.4), (-52.6, -21.5)]), 0, 3.2))
    p.append(part(box(-52.3, -41.9, 18.9, 35.3), 0, 3.2))
    p.append(part(box(-40.2, 3.4, 18.6, 20.7), 0, 3.4))          # the low entrance range on the Marina
    # The centre: three storeys between the auditorium and the east wing.
    p.append(part(box(-7.5, 9.4, -5.5, 18.6), 0, 12.0))
    # The south stair: a glazed half-drum, two balconies round it, an open top floor under a thin canopy.
    ce, cn = -0.75, -5.5
    p.append(part(half(ce, cn, 4.4, 5.8), 0, 11.6))
    for z in (4.2, 8.2):
        p.append(part(half(ce, cn, 6.75, 8.5), z, z + 0.6))
        p.append(part(half(ce, cn, 6.6, 8.35), z + 0.6, z + 1.6))   # the rail
    p.append(part(half(ce, cn - 0.3, 7.2, 8.9), 11.6, 12.2))
    # The north stair: a full-height glazed drum standing out on the Marina side.
    p.append(part(oval(6.8, 19.5, 3.5, 4.0), 0, 12.4))
    # The east wing: glazed ground floor, first-floor lounge, roof terrace; the balcony and roof slab run out to the sea.
    p.append(part(box(6.0, 57.9, -7.0, 5.0), 0, 4.2))
    p.append(part(box(6.0, 57.9, -5.9, 5.0), 4.2, 8.4))
    p.append(part(box(5.5, 57.9, -7.7, -5.9), 4.2, 4.8))
    p.append(part(box(5.5, 57.9, -7.6, -6.9), 4.8, 5.8))          # the balcony rail
    p.append(part(box(5.5, 57.9, -7.7, 5.0), 8.4, 8.9))
    p.append(part(box(6.0, 57.9, -7.6, -7.2), 8.9, 9.9))          # the roof rail
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [list(map(float, q)) for q in [
        (-57.9, -5.0), (-52.4, -5.1), (-52.6, -21.5), (-65.0, -21.4), (-65.0, -26.6), (-41.8, -26.8), (-41.7, -5.2),
        (-7.5, -5.5), (-7.5, -8.3), (-7.0, -10.5), (-5.3, -12.5), (-3.2, -13.9), (1.2, -13.9), (3.0, -13.0), (4.6, -11.1),
        (5.3, -9.7), (6.0, -7.2), (57.9, -7.7), (57.9, 5.0), (9.4, 5.3), (9.4, 18.5), (10.2, 18.5), (10.1, 21.9),
        (8.9, 23.0), (7.2, 23.5), (5.3, 23.0), (4.4, 22.3), (3.4, 20.4), (-40.1, 20.7), (-40.2, 18.8), (-42.0, 18.9),
        (-41.9, 35.2), (-52.2, 35.3), (-52.3, 18.9), (-57.7, 18.9)]]
    # The mark: the sea front, the half-drum with its canopy at the left, the long balconied wing running right.
    mark = ['#####......',
            '.#..#......',
            '###########',
            '.#.#..#..#.',
            '###########',
            '.#.#..#..#.',
            '###########']
    # Seen from the sea terrace, as in the photographs: the camera looks a little east of north.
    return {'o': [P(o)], 'p': p, 'v': 15, 'g': mark}
