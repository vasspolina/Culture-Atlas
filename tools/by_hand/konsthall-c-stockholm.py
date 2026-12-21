"""Konsthall C, Stockholm: the former Centraltvättstugan (central laundry) of Hökarängen, Cigarrvägen 14.

David Helldén designed it for the Tobaksområdet estate; it was built in 1949 as the estate's central laundry and as a
meeting place for its tenants (sv.wikipedia, Hökarängen; the Hälsans stig walk guide). Konsthall C has used part of it
since 2004; a laundry, artists' studios and meeting rooms share the house. It is one long block: a pale rendered body
of three storeys, its street floor at the south-east end set back behind a row of piers, under a steep black sheet-metal
mansard on the street (north-east) side with large studio windows, the far side a low slope. The north-west half stands
about 3.5 m further out towards the street than the south-east half, with a narrow link between them.

Sources: the OpenStreetMap outline, way 23522806 (tagged commercial, with a note that it is laundry and flats in one;
the gallery node "Konsthall C" lies inside it), used as it is for the footprint and every wall line; Esri World Imagery
over the site (a dark roof running the whole length, the steep street-side face showing as a strip with the studio
windows); and two photographs of the street front from the e-flux directory page of Konsthall C (the whole front seen
from the east, and a close view of the mansard over two storeys of windows). Published: architect, date, the
footprint. Estimated from the photographs (storeys counted): street floor 3.8 m, upper storeys 3.5 m, eaves 10.8 m,
mansard top 14.6 m; the roof is drawn as three steps, steep on the street side. The far (south-west) side and
the ends were seen only from above.

Frame: origin at the mapped south corner; `along` runs north-west (bearing 326.65) with the street front, `out` runs
north-east, towards Cigarrvägen.
"""


def draw(h):
    s = h.site(326.65, 59.2532792, 18.0784501)
    P = h.part
    o = s.ring([(0, 0), (65.6, 0), (65.6, 19.3), (34.2, 19.3), (34.2, 10.4), (31.7, 10.4), (31.7, 15.8), (0, 15.8)])
    eave, top = 10.8, 14.6
    parts = [
        # south-east half: street floor set back behind piers, two storeys above, mansard
        P(s.box(0, 31.7, 0, 13.6), 0, 3.8),
        P(s.box(0, 31.7, 0, 15.8), 3.8, eave),
        # the narrow link
        P(s.box(31.7, 34.2, 0, 10.4), 0, eave),
        # north-west half, standing out further towards the street
        P(s.box(34.2, 65.6, 0, 19.3), 0, eave),
    ]
    # the roof, stepped: a steep street-side face (the studio windows) and a low slope to the south-west, open ends
    for a0, a1, depth in ((0, 31.7, 15.8), (31.7, 34.2, 10.4), (34.2, 65.6, 19.3)):
        for k in range(3):
            z = eave + (top - eave) * k / 3
            parts.append(P(s.box(a0, a1, 2.6 * k, depth - 0.6 * k), z, z + (top - eave) / 3))
    # the piers along the set-back street floor of the south-east half
    for i in range(8):
        a = 2 + i * 4
        parts.append(P(s.box(a - 0.3, a + 0.3, 15.1, 15.7), 0, 3.8))
    g = ['...........',
         '.#########.',
         '.#.#.#.#.#.',
         '###########',
         '#.#.#.#.###',
         '###########',
         '#.#.#.#.###',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#']
    return {'o': [o], 'p': parts, 'v': 236, 'g': g}
