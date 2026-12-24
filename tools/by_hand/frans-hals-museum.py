"""Frans Hals Museum, Groot Heiligland 62, Haarlem: the former Oudemannenhuis (old men's almshouse), built 1607 to
1610 (design attributed to Lieven de Key), a museum since 1913.

The almshouse is a closed court. On the street (Groot Heiligland, east) a long one-storey range of the old men's rooms
under one steep tiled roof, cut by brick stepped gables that rise through the roof, with the entrance gate and its
statue on a pier in the middle; low ranges with dormers close the court on the north and the south; across the garden
court, on the west, the two-storey regents' wing with a central gable (fronton, clock) and an open cupola with a
weather vane on the ridge. Behind it lie later service buildings to Klein Heiligland.

Sources: the outlines OpenStreetMap takes from the Dutch BAG register (ways 265269331 the C-shaped street, north and
south ranges, 265269196 the west wing, 265269293 the buildings behind it, 265269391 a small gatehouse at the south
end, all dated 1608); photographs on Wikimedia Commons (category "Oude Mannenhuis, Haarlem": the street front looking
north and south, "Haarlem - Groot Heiligland 62.jpg", the RCE views "Overzicht - Haarlem - 20097179" and the court
"Overzicht binnenplaats ... 20406951", "Haarlem, Frans Hals Museum with his garden.jpg", "Overzicht achterzijde met
binnentuin ... 20099023"). No heights are published; all are estimated from the photographs: street range eaves 4.5 m,
ridge 10.5 m, stepped gables to about 11.8 m; north and south ranges eaves 5 m, ridge 10.5 m; west wing eaves 9 m,
ridge 15 m, central gable 13.5 m, cupola to about 20.5 m; the gate pier with its statue about 12 m. The depth of the
roofed street range (10 m of the BAG's 13.7 m, the rest a low gallery on the court side) is estimated; the buildings
west of the west wing (way 265269293) were not seen in any photograph and stand as a plain 7 m block.

Positions are in metres east (e) and north (n) of the pin, read from the BAG outlines. The street range is laid out
with `s` running north along Groot Heiligland from its south corner and `d` running inward (west) from the street
front; the west wing with `s` running north along its court front and `d` running west from it. The pin stands on the
street range, inside the building.
"""
import math


def draw(h):
    base = h.site(0)                     # at(along=north, out=east)

    def ll(e, n):
        return base.at(n, e)

    def ring(pts):
        r = [ll(e, n) for e, n in pts]
        return r + [r[0]]

    def part(pts, b, t, roof=0, shape=''):
        return h.part(ring(pts), b, t, roof, shape)

    # street range frame: south corner A, s north along the street, d inward
    A = (-2.0, -24.6)
    L = math.hypot(9.0, 45.1)
    u = (9.0 / L, 45.1 / L)
    w = (-u[1], u[0])

    def S(s, d):
        return (A[0] + s * u[0] + d * w[0], A[1] + s * u[1] + d * w[1])

    def sbox(s0, s1, d0, d1):
        return [S(s0, d0), S(s1, d0), S(s1, d1), S(s0, d1)]

    # west wing frame: south corner B of the court front, s north, d west
    B = (-44.4, -10.8)
    L2 = math.hypot(7.3, 34.7)
    u2 = (7.3 / L2, 34.7 / L2)
    w2 = (-u2[1], u2[0])

    def W(s, d):
        return (B[0] + s * u2[0] + d * w2[0], B[1] + s * u2[1] + d * w2[1])

    def wbox(s0, s1, d0, d1):
        return [W(s0, d0), W(s1, d0), W(s1, d1), W(s0, d1)]

    parts = []
    # the street range, one storey under a steep roof, and the low gallery on its court side
    parts.append(part(sbox(0, L, 0, 10), 0, 10.5, 6.0, 'gabled'))
    parts.append(part(sbox(7, 41, 10, 13.7), 0, 4.0))
    # stepped gables rising through the roof (ends and partition walls)
    for s in (0.0, 5.5, 14.0, 22.5, 37.5, L - 0.8):
        for d0, d1, top in ((0, 10, 7.0), (1.5, 8.5, 8.8), (3.0, 7.0, 10.3), (4.2, 5.8, 11.8)):
            parts.append(part(sbox(s, s + 0.8, d0, d1), 0, top))
    # the gate on Groot Heiligland, on the court's axis, with the statue on its pier
    parts.append(part(sbox(28.7, 31.7, -0.4, 1.6), 0, 10.0, 1.5, 'pyramidal'))
    gs = S(30.2, 0.6)
    gate = h.site(0, *reversed(ll(*gs)))
    parts.append(h.part(gate.circle(0, 0, 0.5, 8), 10.0, 12.0))

    # north range, with dormers in the photographs: eaves 5 m, ridge 10.5 m
    parts.append(part([(-43.6, 25.0), (-7.3, 18.2), (-8.9, 26.7), (-42.3, 33.0)], 0, 10.5, 5.5, 'gabled'))
    parts.append(part([(-7.3, 18.2), (-3.4, 17.5), (-2.8, 22.4), (-10.2, 23.1)], 0, 7.0, 2.5, 'hipped'))
    # south range
    parts.append(part([(-11.5, -14.8), (-44.4, -10.8), (-47.5, -22.1), (-13.7, -26.0)], 0, 10.5, 5.5, 'gabled'))
    # small gatehouse at the south end of the street front
    parts.append(part([(-11.7, -28.5), (-11.4, -26.2), (-5.1, -26.9), (-5.4, -29.3)], 0, 4.5))

    # west wing (regents' wing): two storeys, eaves 9 m, ridge 15 m
    parts.append(part(wbox(0, L2, 0, 9.5), 0, 15.0, 6.0, 'hipped'))
    # central gable (fronton with the clock) on the court front
    mid = L2 / 2
    parts.append(part(wbox(mid - 3.5, mid + 3.5, -0.4, 3.0), 0, 13.5, 2.0, 'gabled'))
    # the open cupola on the ridge, with its small dome and vane
    cx, cy = W(mid, 4.75)
    c = h.site(0, *reversed(ll(cx, cy)))
    parts.append(h.part(c.circle(0, 0, 1.6, 8), 13.0, 16.0))
    parts.append(h.part(c.circle(0, 0, 1.4, 8), 16.0, 18.8, 1.8, 'dome'))
    parts.append(h.part(c.circle(0, 0, 0.15, 6), 18.8, 20.5, 1.7, 'cone'))
    # rear of the west wing (the wider north half of the BAG outline)
    parts.append(part([(-51.1, 3.4), (-46.7, 24.4), (-51.9, 24.5), (-56.7, 3.5)], 0, 9.0, 3.0, 'hipped'))
    parts.append(part([(-53.7, -8.8), (-55.6, -20.2), (-47.5, -21.5), (-44.4, -10.8)], 0, 7.0, 3.0, 'hipped'))
    # buildings behind, towards Klein Heiligland (not seen in photographs)
    back = [(-73.0, 3.5), (-67.0, 21.1), (-63.9, 20.3), (-62.6, 23.8), (-59.6, 22.8), (-59.9, 21.6), (-55.1, 20.1),
            (-54.0, 25.0), (-51.9, 24.5), (-56.7, 3.5), (-50.9, 2.1), (-53.2, -9.2), (-56.9, -8.6), (-56.0, -3.9),
            (-64.5, -1.7), (-63.6, 0.3)]
    parts.append(part(back, 0, 7.0))

    court = [(-42.3, 33.0), (-28.3, 30.2), (-13.8, 27.4), (-9.6, 26.6), (-10.2, 23.1), (-1.4, 21.5), (-1.3, 21.9),
             (4.1, 21.0), (7.0, 20.5), (3.2, 1.9), (3.4, 1.9), (3.0, -0.2), (2.5, -2.6), (2.3, -2.5), (-2.0, -24.6),
             (-2.4, -24.7), (-13.3, -22.9), (-13.7, -26.0), (-47.5, -22.1), (-47.5, -21.5), (-55.6, -20.2),
             (-53.2, -9.2), (-44.7, -11.4), (-44.4, -10.8), (-14.2, -14.5), (-7.3, 18.2), (-37.1, 23.9),
             (-36.9, 24.5), (-43.6, 25.9)]
    west = [(-37.1, 23.9), (-44.4, -10.8), (-44.7, -11.4), (-53.2, -9.2), (-50.9, 2.1), (-56.7, 3.5), (-51.9, 24.5),
            (-45.8, 23.4), (-45.4, 25.8), (-45.9, 25.9), (-45.3, 28.6), (-43.2, 28.3), (-43.6, 25.9), (-36.9, 24.5)]
    gatehouse = [(-11.7, -28.5), (-11.4, -26.2), (-5.1, -26.9), (-5.4, -29.3)]

    return {
        'o': [ring(court), ring(west), ring(back), ring(gatehouse)],
        'p': parts,
        'v': 282,
        'g': [
            '.....#.....',
            '....###....',
            '.....#.....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
