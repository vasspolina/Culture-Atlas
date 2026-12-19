"""Mole Antonelliana, Via Montebello 20, Turin, home of the Museo Nazionale del Cinema since 2000 (Alessandro
Antonelli, 1863 to 1889; the top of the spire felled by a storm in 1953 and rebuilt in 1960 to 1961).

The ground is OpenStreetMap's outline (way 83111423, named Mole Antonelliana, Wikidata Q201902), which fits the
satellite image and the streets: the body about 39 m along Via Montebello by 42 m deep, the pronao jutting about 4 m
into Via Montebello, two short bays at the back corners on Via Riberi. That outline is kept for the body. OpenStreetMap
also stacks the tower as twelve plain boxes (26, 33, 45, 54, 62.5, 71, 80, 86, 96, 110, 140 and 167.5 m); their plan
centre and the lower heights are reused here. Sources for the rest: the Italian and English Wikipedia articles and the
photographs on Wikimedia Commons "2026-06-10-Mole-Antonelliana.jpg" (from the corner of Via Montebello, the pronao's
pediment on the left), "Mole_Antonelliana_01.jpg" (the body and dome from the Via Riberi side) and
"Mole_Antonelliana_(Torino)_01.jpg" (the loggia and dome from below). Published: the total height 167.5 m to the star,
the panoramic terrace at the foot of the tempietto at 85 m, the spire starting at 113 m on an octagonal base, the square
plan of the dome. Estimated: the body's cornice at 26 m and the low lead roof over it; the podium to 34 m, the loggia's
twenty columns per side to 44 m, the attic with its arched windows to 54 m (all near OpenStreetMap's own figures); the
dome's convex, bullet-like profile from 55.5 m to 85 m, its base about 30 m square, read from the photographs; the
tempietto's two orders (85 to 95 m and 95 to 103 m, about 12 m and 10 m square) and the round lantern (about 6.5 m
across) measured against the dome in the first photograph; the spire's taper. `along` runs north-north-east along Via
Montebello; `out` runs east-south-east away from it, so the pronao's front is at out = -21.8 and Via Riberi lies
beyond out = 21.5; the tower stands at along 3, out 1.5.
"""
import math


def draw(h):
    s = h.site(28.0, 45.06899, 7.69319)
    part = h.part
    p = []
    o = [s.at(a, b) for a, b in [
        (22.9, -18.4), (17.6, -17.6), (17.5, -22.2), (-11.4, -21.8), (-11.2, -17.5), (-16.8, -18.1), (-16.2, 9.1),
        (-22.1, 8.7), (-22.0, 21.6), (28.3, 21.3), (28.5, 8.5), (22.5, 8.5)]]
    o = o + [o[0]]
    ca, co = 3.0, 1.5             # the tower's middle

    def sq(half, n=4):
        return s.box(ca - half, ca + half, co - half, co + half) if n == 4 else s.circle(ca, co, half, n)

    # The body: two orders of pilasters and tall windows round the hall, to its cornice at 26 m.
    p.append(part(o, 0, 26.0))
    # Its low lead roof, sloping up from the cornice to the podium, and the pronao's pediment towards Via Montebello.
    p.append(part(s.box(-16.2, 22.4, -21.3, 20.8), 26.0, 30.0, 4.0, 'hipped'))
    p.append(part(s.box(-11.2, 17.5, -21.8, 11.0), 26.0, 31.0, 5.0, 'gabled'))
    # The podium the loggia stands on.
    p.append(part(sq(17.0), 26.0, 34.0))
    # The loggia: twenty columns a side before a set-back wall, the entablature, the attic of arched windows, its cornice.
    p.append(part(sq(14.6), 34.0, 44.0))
    p.append(part(sq(16.0), 44.0, 46.5))
    p.append(part(sq(15.2), 46.5, 54.0))
    p.append(part(sq(15.8), 54.0, 55.5))
    # The dome: square, its four faces swelling out at the foot and drawing in to a near-straight point, stacked in bands.
    z0, z1, w0, w1 = 55.5, 85.0, 15.0, 6.6
    n = 10
    for i in range(n):
        t = (i + 0.5) / n
        w = w1 + (w0 - w1) * (1 - t ** 1.7) ** 0.75
        p.append(part(sq(w), z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n))
    # The panoramic terrace at 85 m and the tempietto's two orders of columns, the upper one set back.
    p.append(part(sq(6.6), 85.0, 86.0))
    p.append(part(sq(6.0), 86.0, 95.0))
    p.append(part(sq(5.4), 95.0, 96.0))
    p.append(part(sq(4.9), 96.0, 103.0))
    p.append(part(sq(4.9), 103.0, 105.5, 2.5, 'pyramidal'))
    # The round lantern with its gallery.
    p.append(part(sq(3.3, 24), 104.0, 113.0))
    p.append(part(sq(3.9, 24), 107.0, 108.0))
    # The spire: octagonal, rising in rings that narrow to the rod and the twelve-pointed star.
    rings = [(113.0, 120.0, 2.9), (120.0, 127.0, 2.5), (127.0, 134.0, 2.1), (134.0, 141.0, 1.8), (141.0, 148.0, 1.5),
             (148.0, 154.0, 1.2), (154.0, 159.0, 0.9), (159.0, 163.0, 0.6)]
    for lo, hi, r in rings:
        p.append(part(sq(r, 8), lo, hi))
        p.append(part(sq(r + 0.5, 8), lo, lo + 0.6))
    p.append(part(sq(0.25, 8), 163.0, 166.3))
    p.append(part(sq(1.2, 8), 166.3, 167.5))
    # Its mark on the map: the spire on the tempietto, the tall dome, the loggia and the body.
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '.#########.',
            '###########']
    # Seen from Via Montebello, as in the photographs: the camera looks east-south-east at the pronao's front.
    return {'o': [o], 'p': p, 'v': 118, 'g': mark}
