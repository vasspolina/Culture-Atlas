"""Kumu, Art Museum of Estonia, Weizenbergi 34 / Valge 1, Kadriorg, Tallinn.

Pekka Vapaavuori (Finland), winner of the 1994 competition with "Circulos"; built 2002 to 2006, opened 17 February
2006. Set into the limestone bank (klint) between Kadriorg park below and the Lasnamae plateau above; seven floors
counting technical ones, 23,900 m2 gross (both published). Copper, limestone and glass outside.

The plan is a circle about 160 m across, of which only the southern half is built. Its main body is a circular
segment, a curved block clad in green-patinated copper whose sharp copper prow points north-west at the park, with
the segment's straight chord on its inner side; on the plateau side of the chord a lower gallery wedge lies under
a grass roof carrying rows of triangular skylights; and the semicircular staff and conservation wing runs on round
the outer edge of the circle, its roof level with the terraced courtyard it encloses, to a small pavilion at its
north-east end.

Sources: the Estonian Land Board orthophoto (EESTIFOTO) and its normalised surface model (nDSM, 1 m cells, surveyed
2020 to 2023), read from the Land Board WMS, with point values queried across the roof; EU-DEM 25 m ground heights
(park about 34 m above sea level, courtyard about 44 to 45 m); OpenStreetMap way 26882906 (Kumu kunstimuuseum,
height 23, 3 levels plus 4 underground), whose outer curve and chord match the orthophoto; Commons photographs: the
aerial "Ohuvaade Kumule ja Kadrioru pargile" from the south, the copper prow from below ("KUMU Eesti Kunstimuuseum
01" and "05") and the skylight rows on the grass roof ("Kumu (museum) 08" and "09"); finnisharchitecture.fi for the
semicircular wing round the courtyard.

Heights are taken from the park ground at the prow, as the building is seen from Kadriorg. Measured from the surface
model (good to a metre or two, but the model's ground under a building set into a slope is interpolated): the
copper block's roof about 20 m above the courtyard at its inner edge and 25 m above the ground at the prow, so about
29 m above the park; its south-east end about 26 m above the courtyard, about 5 m higher than the rest; the
courtyard about 10 m above the park (EU-DEM). Estimated: the lower outer strip of the copper block (the roof falls
outward in the photographs), the skylight rows (about 3 m, from the photographs), the ring wing's 10 m (its roof
level with the courtyard, kept at 10 m along the copper block where the ground outside falls toward the park, and
drawn at 5 m round the courtyard to the north-east, where the grass outside stands nearly as high as its roof), the
pavilion (7 m).

The pin (59.436337, 24.79583) is on the building, in the gallery wedge near the copper block.

`along` runs north (grid north of the Estonian L-EST97 frame, 0.64 degrees east of true north) and `out` east,
both from the pin; the circle's centre lies 32.5 m north and 56.8 m east of it.
"""
import math


def draw(h):
    s = h.site(0.64)
    part = h.part
    C = (56.8, 32.5)   # centre of the circle, (east, north) from the pin

    def pt(e, n):
        return (n, e)   # (along, out)

    def polar(r, deg):
        t = math.radians(deg)
        return (C[0] + r * math.cos(t), C[1] + r * math.sin(t))

    def band(r0, r1, d0, d1, n=30):
        outer = [polar(r1, d0 + (d1 - d0) * i / n) for i in range(n + 1)]
        inner = [polar(r0, d1 - (d1 - d0) * i / n) for i in range(n + 1)]
        return s.ring([pt(*p) for p in outer + inner])

    def oriented(e, n, bearing, length, width):
        b = math.radians(bearing)
        u = (math.sin(b), math.cos(b)); v = (math.cos(b), -math.sin(b))
        cs = [(e + a * u[0] + o * v[0], n + a * u[1] + o * v[1])
              for a, o in [(-length / 2, -width / 2), (length / 2, -width / 2), (length / 2, width / 2), (-length / 2, width / 2)]]
        return s.ring([pt(*c) for c in cs])

    # The chord: the copper block's straight inner side, from the prow to the south-east end.
    P1, P2 = polar(75, -175), polar(75, -80)
    def on_chord(e):
        return (e, P1[1] + (e - P1[0]) / (P2[0] - P1[0]) * (P2[1] - P1[1]))
    # Where the chord crosses the inner edge of the outer strip (r = 72).
    d = 75 * math.cos(math.radians(47.5))
    half = math.degrees(math.acos(d / 72))
    a0, a1 = -127.5 - half, -127.5 + half

    def segment(r, d0, d1, e_cut=None, east=False, n=30):
        arc = [polar(r, d0 + (d1 - d0) * i / n) for i in range(n + 1)]
        if e_cut is not None:
            arc = [p for p in arc if (p[0] >= e_cut) == east]
            edge = polar(r, -90 - math.degrees(math.asin((C[0] - e_cut) / r)))
            arc = ([edge] + arc) if east else (arc + [edge])
            ring = (arc + [P2, on_chord(e_cut)]) if east else ([P1] + arc + [on_chord(e_cut)])
            return s.ring([pt(*p) for p in ring])
        return s.ring([pt(*p) for p in [P1] + arc + [P2]])

    p = []
    # The semicircular wing round the outer edge, its roof level with the courtyard: under the copper block on the
    # south-west, then on round the courtyard to the north-east.
    p.append(part(band(72, 79.5, -173, -82), 0, 10))
    p.append(part(band(74.5, 79.5, -82, -6), 0, 5))
    # The small pavilion at the wing's north-east end.
    p.append(part(oriented(133.3, 29.9, 0.64, 14, 6.5), 0, 7))
    # The copper block: the circular segment between the chord and the outer strip, up to the cut at 54 m east.
    p.append(part(segment(72, a0, a1, e_cut=54, east=False), 0, 26))
    # Its roof falls outward: the inner two thirds stand higher.
    h66 = math.degrees(math.acos(d / 66))
    p.append(part(segment(66, -127.5 - h66, -127.5 + h66, e_cut=54, east=False), 0, 29))
    # The higher south-east end.
    p.append(part(segment(72, a0, a1, e_cut=54, east=True), 0, 34))
    # The gallery wedge on the plateau side of the chord, under a grass roof at courtyard level.
    wedge = [P1, (3.2, 43.6), (27, 38.6), (52, 19.9), on_chord(32)]
    p.append(part(s.ring([pt(*q) for q in wedge]), 0, 10))
    # The long bar along its north side, by the path up from the park.
    p.append(part(oriented(39.5, 29.25, 126.8, 31.5, 3), 0, 12.5))
    # Four rows of triangular skylights on the grass roof.
    for e, n, ln in [(20, 5.6, 26), (26.3, 14.4, 28), (30.8, 20.6, 27), (33.8, 26.9, 24)]:
        p.append(part(oriented(e, n, 124.4, ln, 3.5), 10, 13, 3, 'gabled'))

    ring = [polar(79.5, -173 + 167 * i / 60) for i in range(61)]
    ring = ring + [polar(74.5, -6), (52, 19.9), (27, 38.6), (3.2, 43.6), P1]
    outline = s.ring([pt(*q) for q in ring])
    # Its mark: the copper prow from the park, rising to its point at the left, the curved wall running away right.
    mark = ['...........',
            '#..........',
            '##.........',
            '###........',
            '####.......',
            '#####......',
            '######.....',
            '########...',
            '###########',
            '###########',
            '###########']
    # Looking east-south-east from Kadriorg park at the prow, the curved copper wall sweeping away to the right.
    return {'o': [outline], 'p': p, 'v': 112, 'g': mark}
