"""Arena di Verona, Piazza Bra (Roman amphitheatre, about AD 30; the outer ring fell in the earthquake of 1117).

From the aerial view over Piazza Bra (Wikimedia Commons, "Italy - Verona - Arena aerial view.jpg"), the view of the
cavea from its rim ("Arena di Verona Vr.jpg"), the view of the Ala from the street ("Ala dell'Arena AB.jpg"), and
the dimensions in the Wikipedia articles (English and Italian). Published: the arena floor 75.68 by 44.43 m; the
lost outer ring 152.43 by 123.23 m; the Ala's three orders of arches (7.10, 6.30 and 4.50 m high), four bays wide;
the Ala about 30 m high (Veronissima; the Italian article gives 31 m for the monument) and the body of the building
about 24-25 m. The ring that now forms the outside (two orders of arches) is OpenStreetMap's outline, which is a
clean ellipse of 139 by 111 m on an axis that runs 144.5 degrees; it is kept as it is. Estimated: the ring wall's
top at 22 m (its two orders line up with the Ala's lower two in the street photograph, and the top seats sit at
its crown in the aerial view), the cavea as seven straight terraces down to a podium of 2.2 m (Maffei: 1.53 m over
the floor), the Ala 3 m thick, its bays at a 72nd of the outer ring's perimeter each, and the vaults that still
join it to the ring up to the cornice of its first order (10.5 m). Where the Ala stands (on the north side, a
little east of north, behind the cavea as seen from the piazza) is read from the aerial photograph.
OpenStreetMap maps the arena floor 88.6 m long, longer than the published 75.7 m; the published figure is used.
`along` runs along the long axis from the centre towards the southeast (Via Leoncino); `out` runs square to it
towards the southwest (Piazza Bra). The ellipses are centred on the outline's centre.
"""
import math


def draw(h):
    s = h.site(144.5, 45.438987, 10.994403)
    part = h.part
    A, B = 69.54, 55.50           # the ring that stands now (OpenStreetMap's outline)
    FA, FB = 37.84, 22.22         # the arena floor
    OA, OB = 76.22, 61.62         # the lost outer ring, on which the Ala stands

    def ell(a, b, d0, d1, n=12):
        return [(a * math.cos(math.radians(d0 + (d1 - d0) * i / n)), b * math.sin(math.radians(d0 + (d1 - d0) * i / n)))
                for i in range(n + 1)]

    def band(a0, b0, a1, b1, d0, d1, n=12):
        """A piece of an elliptical ring, outer semi-axes a0, b0, inner a1, b1, from angle d0 to d1."""
        return s.ring(ell(a0, b0, d0, d1, n) + list(reversed(ell(a1, b1, d0, d1, n))))

    def at(t):
        """Semi-axes at a fraction t of the way in from the outer wall to the arena floor."""
        return A + (FA - A) * t, B + (FB - B) * t

    p = []
    quarters = [(0, 90), (90, 180), (180, 270), (270, 360)]
    # The ring wall, two orders of arches, its crown the top of the cavea.
    a1, b1 = at(0.1)
    for d0, d1 in quarters:
        p.append(part(band(A, B, a1, b1, d0, d1), 0, 22.0))
    # The cavea: seven terraces, each a little lower than the one outside it, down to the podium round the floor.
    steps = 7
    for k in range(steps):
        t0, t1 = 0.1 + 0.9 * k / steps, 0.1 + 0.9 * (k + 1) / steps
        (ao, bo), (ai, bi) = at(t0), at(t1)
        top = round(20.5 - (20.5 - 2.2) * k / (steps - 1), 2)
        for d0, d1 in quarters:
            p.append(part(band(ao, bo, ai, bi, d0, d1), 0, top))
    # The Ala: four bays of the outer ring on the north side, 30 m high, joined to the ring by vaults up to 10.5 m.
    phi, span = 235.4, 19.5
    p.append(part(band(OA, OB, OA - 3.0, OB - 3.0, phi - span / 2, phi + span / 2, 8), 0, 30.0))
    p.append(part(band(OA - 3.0, OB - 3.0, A - 0.5, B - 0.5, phi - span / 2, phi + span / 2, 8), 0, 10.5))
    # The ground it covers: the ellipse of the ring (OpenStreetMap's outline, redrawn on the fitted ellipse).
    o = s.ring(ell(A, B, 0, 360, 72)[:-1])
    # Its mark on the map: the Ala standing over the two orders of arches of the ring.
    mark = ['.###.......',
            '.#.#.......',
            '.###.......',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Piazza Bra, as in the photographs: the camera looks northeast across the short axis, the Ala behind.
    return {'o': [o], 'p': p, 'v': 55, 'g': mark}
