"""Busan Cinema Center, Centum City, Busan: the home of the Busan International Film Festival (Coop Himmelb(l)au,
competition 2005, built 2008 to 2011, opened 29 September 2011).

The festival has no building of its own apart from this one: its office and its screens are in the Cinema Center
(record address "BIFF Hill, Busan Cinema Center"), and the pin lies on the complex. Sources: the English Wikipedia
article (Big Roof 163 m by 60 m with an 85 m cantilever; Small Roof 66 m by 100 to 120 m), the architects' project page
(footprint 10,005 m2, its competition plans and sections, and Duccio Malagamba's photographs from APEC Naru Park and
from Suyeonggangbyeon-daero), Commons photographs from the street corners, Esri aerial imagery, and OpenStreetMap,
which outlines the Big Roof (163 by 61 m, matching the published size), the Small Roof, the Double Cone, Cinemountain
and BIFF Hill but gives no heights. Positions come from those outlines. All heights are estimates: the competition
section's levels (+37.10 m and up) and the photographs give the Big Roof's flat top at about 33 m with a belly sagging
to about 19 m round the Double Cone; the stone-clad Cinemountain at about 45 m (nine storeys); the tilted Small Roof
rising from about 28 m over BIFF Hill to about 53 m over Cinemountain; BIFF Hill about 22 m, stepping down as tribunes
towards the outdoor theatre.

`along` runs south-south-east (bearing 146.8) down the long axis of the roofs, from Cinemountain towards BIFF Hill;
`out` runs south-west, towards Suyeonggangbyeon-daero and the river. The Big Roof covers out 0 to 61 and along -94 to
69; the Small Roof, Cinemountain and BIFF Hill lie on the north-east side, out 0 to -74.
"""
import math


def draw(h):
    s = h.site(146.8)
    part = h.part
    p = []

    def poly(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    # The Big Roof, with its round opening over the Double Cone (centre ca, co, radius 18).
    ca, co, hole, half = 1.6, 31.2, 18.0, 19.1
    a0, a1, o0, o1 = ca - half, ca + half, co - half, co + half
    p.append(part(s.box(-94, a0, 0, 61), 25, 33))
    p.append(part(s.box(a1, 50, 0, 61), 25, 33))
    p.append(part(s.box(50, 69, 0, 61), 29, 33))          # the thin pointed end
    p.append(part(s.box(a0, a1, 0, o0), 25, 33))
    p.append(part(s.box(a0, a1, o1, 61), 25, 33))
    for q in range(4):                                     # the four corners round the opening
        t0 = q * 90
        pts = [(ca + half * math.cos(math.radians(t0)), co + half * math.sin(math.radians(t0))),
               (ca + half * math.sqrt(2) * math.cos(math.radians(t0 + 45)), co + half * math.sqrt(2) * math.sin(math.radians(t0 + 45))),
               (ca + half * math.cos(math.radians(t0 + 90)), co + half * math.sin(math.radians(t0 + 90)))]
        pts += [(ca + hole * math.cos(math.radians(t0 + 90 - 10 * i)), co + hole * math.sin(math.radians(t0 + 90 - 10 * i))) for i in range(10)]
        poly(pts, 25, 33)
    # The belly under the roof round the cone, deepest beside it.
    for r_out, base in ((29, 21.5), (23.5, 19)):
        for q in range(4):
            p.append(part(s.arc(ca, co, hole, r_out, q * 90, q * 90 + 90, 9), base, 25))

    # The Double Cone: a glazed lower cone, the elliptic disc of the entrance level, and the lattice cone that widens
    # up into the roof's opening.
    p.append(part(s.circle(ca, co, 13.0), 0, 3))
    p.append(part(s.circle(ca, co, 11.5), 3, 6.5))
    disc = [(ca + 3 + 25 * math.cos(2 * math.pi * i / 36), co + 18 * math.sin(2 * math.pi * i / 36)) for i in range(36)]
    poly(disc, 6.5, 10)
    for r, lo, hi in ((9.0, 10, 14), (11.5, 14, 18), (14.0, 18, 22), (16.3, 22, 27), (17.5, 27, 31)):
        p.append(part(s.circle(ca, co, r), lo, hi))
    # The ramp that swings from the disc across the plaza to Cinemountain.
    p.append(part(s.box(-62, -16, 19, 26), 7.5, 9.5))
    # A stone core under the roof by Cinemountain.
    p.append(part(s.box(-56, -44, 14, 26), 0, 25))

    # Cinemountain: the stone-clad block of the theatre and cinemas, with its glazed lobby under the Big Roof.
    cine = [(-75.5, -5.8), (-75.6, -49.4), (-91.5, -49.4), (-91.6, -62.7), (-75.6, -62.7), (-75.6, -74.0), (-30.5, -74.1), (-30.2, -5.9)]
    poly(cine, 0, 45)
    p.append(part(s.box(-91.6, -75.6, -49.4, -5.8), 0, 31))
    for out0, out1, top in ((-6, 4, 25), (4, 12, 17), (12, 20, 8)):
        p.append(part(s.box(-94, -60, out0, out1), 0, top))

    # The Small Roof over the outdoor theatre, tilted: high over Cinemountain, low over BIFF Hill.
    for i in range(10):
        top = 53 - 2.5 * i
        p.append(part(s.box(-51 + 10 * i, -41 + 10 * i, -4.3, -71), top - 4.5, top))
    poly([(49, -5.6), (71.9, -6.6), (51.9, -72.4), (49, -72.3)], 24, 28)

    # BIFF Hill at the south-east end, its tribunes stepping down to the outdoor theatre.
    def edge(a):
        return -10.9 + (a - 23) * 0.6705
    for b0, b1, top in ((22.5, 35, 5), (35, 48, 10), (48, 61, 15), (61, 83, 22)):
        poly([(b0, -66.5), (b1, -67.0), (b1, edge(b1)), (b0, edge(b0))], 0, top)

    outline = [(-94, 61), (69, 61), (69, 29.6), (83.4, 29.6), (82.0, -67.2), (51.9, -72.4), (-75.6, -74.0),
               (-75.6, -62.7), (-91.6, -62.7), (-91.6, -49.4), (-94, -49.4)]
    o = s.ring(outline)
    # Its mark: seen from the park, the tilted Small Roof over Cinemountain, the flat Big Roof with its belly, and the
    # Double Cone beneath it.
    mark = ['.######....',
            '#######....',
            '###...###..',
            '###########',
            '###########',
            '#.#.######.',
            '#.#..###...',
            '#.....#....',
            '#...#####..',
            '#.....#....',
            '###########']
    # Seen from APEC Naru Park, across the road: the camera looks north-east at the Big Roof's long side.
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
