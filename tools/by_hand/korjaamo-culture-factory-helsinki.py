"""Kulttuuritehdas Korjaamo, Töölönkatu 51 B, Töölö, Helsinki: the Korjaamohalli, the former tram workshop.

Only this hall is drawn. It holds Korjaamo's bar and kitchen, cinema, gallery, halls and offices (myhelsinki.fi).
The older gabled hall beside it, 51 A, is shared with the city's Tram Museum and a restaurant, and is left out.
Listed building of 1909 (the city's building register), converted for Korjaamo by fatkoehl Architekten, 2009 to 2012.

One rendered hall, 53 by 26 m, with shallow wall piers all round and one low roof hipped at both ends, each hip cut
short under a small gable at the end of the ridge.
Sources: the architects' own cross section, two long sections and ground plan (fatkoehl.com), which give the eaves at
6.0 m and the ridge at 10.0 m when scaled to the hall's mapped width; the city's measured 8.0 m for the building
(EUBUCCO set), half way between the two; the outline of OpenStreetMap (way 687186203), the same as the city's own;
dated Esri aerials of 2020 to 2024 for the ridge and hips (they lie up to 6 m south-west of the outline); photographs of
the south and west sides. Estimated from the aerials, to about 1 m: how far the hips run, and so the small gables.
The passage roof between the halls, the terrace and the glass porches are left out.

`along` runs north-east (bearing 55.1) down the hall from the end on Töölönkatu; `out` runs south-east to the courtyard.
"""

B = 55.1
A0, A1, O0, O1 = -20.4, 32.7, -10.8, 15.6      # wall faces
EAVE, RIDGE, MID = 6.0, 10.0, 2.4
OUT = [(32.6, 15.6), (32.6, 15.3)] + [q for a in (28.2, 23.4, 18.7, 14.1, 9.4, 4.7, -.1, -4.6, -9.3, -13.9) for q in (
    (a + .4, 15.4), (a + .4, 15.8), (a - .4, 15.8), (a - .4, 15.4))] + [(-19.4, 15.8), (-19.4, 16.2), (-20.8, 16.2), (-20.8, 15.0), (-20.4, 15.0)] + [
    q for o in (9.1, 2.7, -3.6) for q in ((-20.4, o + .4), (-20.8, o + .4), (-20.8, o - .4), (-20.4, o - .4))] + [
    (-20.4, -9.8), (-20.8, -9.8), (-20.8, -11.1), (-19.7, -11.1), (-19.7, -10.7)] + [q for a in (-14.5, -9.8, -5.1, -.4, 4.4, 9.1, 13.6, 18.2, 23.1, 27.8) for q in (
        (a - .4, -10.8), (a - .4, -11.2), (a + .4, -11.2), (a + .4, -10.8))] + [(32.7, -10.8), (32.8, 15.6)]


def draw(h):
    import math
    s = h.site(B, 60.18435, 24.91985)
    p = [h.part(s.ring(OUT), 0, EAVE)]

    def plane(pts):
        """A roof slope over corners (along, out, height); the first three set the plane."""
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = pts[:3]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        gx = ((z1 - z0) * (y2 - y0) - (z2 - z0) * (y1 - y0)) / d
        gy = ((x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0)) / d
        lo, hi = min(c[2] for c in pts), max(c[2] for c in pts)
        q = h.part(s.ring([c[:2] for c in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        p.append(q)

    a0, a1, o0, o1 = A0 - .4, A1 + .3, O0 - .5, O1 + .5     # roof edge
    run, half = 9.7, MID - o0
    w = half - run                                          # half the small gable's width
    z = round(EAVE + (RIDGE - EAVE) * run / half, 2)        # the top of the hips
    r0, r1 = a0 + run, a1 - run
    for e, t in ((o0, -1), (o1, 1)):
        plane([(a0, e, EAVE), (a1, e, EAVE), (r1, MID + t * w, z), (r1, MID, RIDGE), (r0, MID, RIDGE),
               (r0, MID + t * w, z)])
    for a, r in ((a0, r0), (a1, r1)):
        plane([(a, o0, EAVE), (a, o1, EAVE), (r, MID + w, z), (r, MID - w, z)])
    return {'o': [s.ring(OUT)], 'p': p, 'v': 15,
            'g': ['...........',
                  '...#####...',
                  '..#######..',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
