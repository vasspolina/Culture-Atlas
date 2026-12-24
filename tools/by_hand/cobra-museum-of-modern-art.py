"""Cobra Museum voor Moderne Kunst, Sandbergplein 1, Amstelveen (Wim Quist, opened 1995): a flat-roofed brick
building on the north side of the Sandbergplein, between the square and the Amstelveen canal. Seen from above it is a
long bar with rows of skylights, a triangular wing towards the water and a round open patio where the two meet; the
front on the square bends once, at the entrance, with a glazed ground floor (the entrance under a recess at the bend,
the cafe with its awnings to the east) and closed brick above, the name in letters on the western half.

Sources: OpenStreetMap way 55155725 ("Cobra Museum", wikidata Q2161858, 3 levels, flat roof, BAG), whose outline is
kept and matches the aerial; Esri World Imagery at zoom 19 and 20 (the skylight strips, all running square to the
bar; the round patio about 10.5 m across; a plant housing on the wing's roof beside the patio; three roof units on
the flat grey roof behind the cafe; a dark band along the bar's north edge on the wing's roof, read as the bar's
shadow, so the wing is the lower); Wikimedia Commons photographs of the front ("2020 Cobramuseum voor moderne
kunst.jpg", "Amstelveen Cobra museum032.JPG", "Cobra Museum - panoramio - Rokus C (2).jpg", "Cobra museum 1.jpg",
"Cobra Museum Amstelveen DSCF7128.JPG", "Cobra-Museum-voor-Moderne-Kunst-liztnl-1-1017x800.jpg"), which show the two
halves of the front at one height (the western half only looks taller because of the bend). The canal side was not
seen in any photograph.

Published: the plan (the mapped outline). No height is published. Estimates: the front and the bar 13 m (a glazed
ground floor of about 3.5 m is a little over a quarter of the wall in the photographs), the wing towards the canal
10.5 m, the skylight lanterns 1.2 m, the plant housing to 13.5 m, the roof units 1.8 m. The small skylights on the
wing's roof are left out.

`along` runs east-north-east (bearing 68) with the bar, from the pin, which lies on the patio's eastern rim; `out`
runs square to it, to the south-south-east, towards the square. The bar's north edge is out -4 from along -32.8 to
50; the western front is out 17.1, from along -32.9 to the bend at -12.4; the eastern front runs from the bend to
(8.2, 37.7), and the east side back to (50, -4). The wing is the triangle (-32.8, -3.9), (-32.6, -44.9), (8.6, -4.2).
"""
import math

OUTLINE = [
    [4.8573864, 52.3039352], [4.8573835, 52.3039396], [4.8573774, 52.303949], [4.8571639, 52.3042769],
    [4.8571729, 52.3042788], [4.8579489, 52.3040765], [4.8580815, 52.304109], [4.8580822, 52.3041081],
    [4.8585151, 52.3042142], [4.8581747, 52.303726], [4.8577821, 52.3038269], [4.8575009, 52.3037594],
    [4.8573864, 52.3039352]]

PATIO = (-3.9, -2.4, 5.3)     # centre (along, out) and radius of the round patio
EDGE = -4.0                   # the bar's north edge


def patio_arc(a0, a1, south, n=16):
    """Points on the patio's rim between where it crosses the bar's edge, on the bar's side (south) or the wing's."""
    ca, co, r = PATIO
    t0 = math.atan2(EDGE - co, a0 - ca)
    t1 = math.atan2(EDGE - co, a1 - ca)
    # going from the western crossing to the eastern one; south of the edge is out > EDGE
    if south:
        if t1 > t0:
            t1 -= 2 * math.pi
    else:
        if t1 < t0:
            t1 += 2 * math.pi
    return [(ca + r * math.cos(t0 + (t1 - t0) * i / n), co + r * math.sin(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]


def draw(h):
    s = h.site(68)
    part = h.part
    p = []
    ca, co, r = PATIO
    d = math.sqrt(r * r - (EDGE - co) ** 2)
    w, e = ca - d, ca + d           # where the patio's rim crosses the bar's north edge

    # the bar and the front block, with the patio cut from its north edge (clockwise from the north-west corner)
    south_rim = patio_arc(w, e, True)
    if south_rim[len(south_rim) // 2][1] < EDGE:
        south_rim = patio_arc(w, e, False)
    bar = [(-32.8, -3.9), (w, EDGE)] + south_rim[1:-1] + [(e, EDGE), (8.6, -4.2), (50.0, -4.0), (8.2, 37.7),
                                                         (-12.4, 17.3), (-32.9, 17.1)]
    p.append(part(s.ring(bar), 0, 13))

    # the wing towards the canal, lower, with the patio's northern cap cut out
    north_rim = [q for q in (patio_arc(w, e, False), patio_arc(w, e, True)) if q[len(q) // 2][1] < EDGE][0]
    wing = [(-32.8, -3.9), (-32.6, -44.9), (8.6, -4.2), (e, EDGE)] + list(reversed(north_rim))[1:-1] + [(w, EDGE)]
    p.append(part(s.ring(wing), 0, 10.5))

    # the plant housing on the wing's roof beside the patio
    p.append(part(s.ring([(-2.6, -15.9), (3.4, -13.5), (0.8, -7.2), (-5.1, -9.6)]), 10.5, 13.5))

    # skylight lanterns over the bar's galleries, running square to it: four long ones west of the patio,
    # four short ones south of it, five over the eastern galleries
    for i in range(8):
        a = -29.6 + 5.0 * i
        o0 = -3.4 if i < 4 else 4.6
        p.append(part(s.box(a - 1.3, a + 1.3, o0, 13.9), 13, 14.2, 1.2, 'gabled'))
    for i in range(5):
        a = 11.3 + 3.85 * i
        p.append(part(s.box(a - 1.2, a + 1.2, -3.4, 13.7 - 0.62 * i), 13, 14.2, 1.2, 'gabled'))

    # roof units on the grey roof behind the cafe
    p.append(part(s.box(9.8, 19.3, 15.8, 20.8), 13, 14.8))

    return {
        'o': [OUTLINE],
        'p': p,
        'v': 350,
        'g': ["###########",
              "#...#######",
              "#.......###",
              "#....##...#",
              "###########",
              "#.#.#.#.#.#",
              "###########"],
    }
