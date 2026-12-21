"""La Loge, Brussels: the former Masonic temple of Le Droit Humain, rue de l'Ermitage / Kluisstraat 86, Ixelles.

Fernand Bodson with Louis Van Hooveld built it in 1934-1935 (inaugurated 3 March 1935) as one of a group of four Bodson
buildings at the corner of rue de l'Ermitage and rue Paul Spaak (a garage and a house of 1927, a studio of 1930). It
was raised in 1955 for a second temple and offices, in the same brick. The record is the art organisation La Loge
(since 2012); this is the building it occupies, before that the Archives d'Architecture Moderne museum (1984-2011).

Where it stands: OpenStreetMap way 137313614 (name La Loge, tourism=museum), its outline used here as it is: a narrow,
skewed town plot about 10 m wide on the street and 21 m deep, between no. 84 and the corner building on rue Paul Spaak.
The record's pin lies on it.

Sources: the OpenStreetMap outline; the photographs and drawings in La Loge's own history leaflet
(la-loge-history_fr.pdf: the 1935 street front, the brick front with six bays of piers under the "Le Droit Humain"
frieze, Bodson's elevation "Plan No 4"); La Loge's interior photographs (ground-floor hall, the white grand temple, the
second-floor rooms with wide windows, the roof terrace with a small brick room on it, looking down the street); the
Heritage Days and screen.brussels pages for dates and the 1955 raising. No aerial or recent full street view was seen.
Published: architects, dates, the 1955 raising, about 300 m2 of rooms. Estimated from the photographs (storeys
counted, door heights): street front 13.5 m (ground floor, temple storey, the 1955 floor), rear hall block 12 m, roof
room 3 m above the terrace, set back from the street. The piers stand out about 0.3 m from the brick.

Frame: origin at the mapped north corner of the street front; `along` runs north-east with rue de l'Ermitage (bearing
58.5), `out` runs south-east, from the street into the plot.
"""


def draw(h):
    s = h.site(58.5, 50.8284706, 4.3655367)
    P = h.part
    o = s.ring([(-1.95, 1.1), (0, 0), (9.33, 0), (13.24, 14.18), (14.79, 19.73), (9.6, 21.64), (2.95, 10.38)])
    parts = [
        # the street block: ground floor, temple storey and the 1955 floor, flat roof with a terrace
        P(s.ring([(-1.95, 1.1), (0, 0), (9.33, 0), (11.54, 8), (1.69, 8)]), 0, 13.5),
        # the rear block round the halls, a little lower
        P(s.ring([(1.69, 8), (11.54, 8), (13.24, 14.18), (14.79, 19.73), (9.6, 21.64), (2.95, 10.38)]), 0, 12),
        # the small brick room on the roof, behind the terrace over the street
        P(s.ring([(2.6, 4), (9.0, 4), (10.0, 8.2), (2.6, 8.2)]), 13.5, 16.5),
        # the frieze band along the top of the street front
        P(s.box(0, 9.33, -0.35, 0.3), 12.2, 13.8),
        # the band of the inscription over the ground floor
        P(s.box(0, 9.33, -0.3, 0.3), 3.6, 4.4),
        # the low base
        P(s.box(0, 9.33, -0.2, 0.3), 0, 0.6),
    ]
    # the seven piers that frame the six bays of the upper front
    for i in range(7):
        a = 0.35 + i * (8.63 / 6)
        parts.append(P(s.box(a - 0.25, a + 0.25, -0.3, 0.3), 4.4, 12.2))
    g = ['...........',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '###########',
         '#..########',
         '#..########',
         '#..########']
    return {'o': [o], 'p': parts, 'v': 148.5, 'g': g}
