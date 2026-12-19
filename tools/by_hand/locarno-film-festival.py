"""Locarno Film Festival: its seat, the PalaCinema (Palazzo del Cinema), Piazzetta Remo Rossi 1 / Via Franchino Rusca 1,
Locarno: the former Palazzo Scolastico (later nineteenth century, reworked 1932), converted by AZPML with DFN
(competition won 2012, building licence 2013, opened August 2017) into three cinema halls, the festival's offices and
press office, the CISA film school and other tenants.

The festival itself is held on the Piazza Grande, an open square with a temporary screen, where the record's pin lies;
its one building of its own is this, where its offices are (festival accessibility and press pages, press kit:
Via F. Rusca 1, PalaCinema). The pin is about 190 m north-north-east of it; the building's centre is at about 46.16817,
8.79464. Drawn from OpenStreetMap's outline of 'Palazzo del Cinema' (a clean rectangle of 52.4 by 35.7 m with the
central bay of the south-west front standing forward 1.8 m over 31.4 m), the architects' drawings published on
HiBERatlas (axonometric, site plan, long section A-A, east elevation) and Giorgio Marafioti's frontal photograph of the
south-west front on Piazza Castello. The old school, two wings and a centre round a court, keeps its plastered
facades; the court is filled by the cinema halls, the tiled roof was replaced by a new upper storey wrapped in a gold
perforated stainless-steel skin over the whole plan, with a flat photovoltaic roof. No heights are published: the
old eaves at about 13 m, the top of the gold box at about 20 m and the centre bay's cornice at about 18.5 m are
estimates measured off the photograph and the section, scaled by the mapped 52 m front.

`along` runs east-south-east (bearing 119.2) along the main front, from its west corner; `out` runs south-south-west,
towards the square: the front is at out 0 (centre bay out 0 to 1.8), the back at out -35.7.
"""


def draw(h):
    s = h.site(119.2, 46.1681408, 8.7942254)
    part = h.part
    L, D = 52.4, -35.7          # front length, depth (out)
    a0, a1, fwd = 10.4, 41.8, 1.8   # centre bay and how far it stands forward
    p = []

    # The old school: wings and back range at three storeys, eaves about 13 m; the court is filled by the halls.
    p.append(part(s.box(0, L, D, 0), 0, 12.6))
    p.append(part(s.box(-0.3, L + 0.3, D - 0.3, 0.3), 12.6, 13.2))          # the eaves cornice
    # The gold box: the added storey, over the whole plan, flat roof.
    p.append(part(s.box(0, L, D, 0), 13.2, 20.0))
    p.append(part(s.box(0.4, L - 0.4, D + 0.4, -0.4), 20.0, 20.3))          # its roof edge and photovoltaic deck
    # The photovoltaic rows over the hall (section A-A), low ridged sheds.
    for i in range(7):
        a = 9 + i * 5.2
        p.append(part(s.box(a, a + 3.6, D + 6, -5), 20.3, 21.0, 0.7, 'gabled'))

    # The centre bay of the front: stone ground floor, two storeys and an attic, standing before the gold box.
    p.append(part(s.box(a0, a1, -1.0, fwd), 0, 4.6))                        # rusticated ground floor
    p.append(part(s.box(a0, a1, -1.0, fwd), 4.6, 18.0))
    p.append(part(s.box(a0 - 0.5, a1 + 0.5, -1.0, fwd + 0.6), 18.0, 18.6))  # its deep cornice
    p.append(part(s.box(a0 + 1.0, a1 - 1.0, -1.0, fwd + 0.3), 12.6, 13.0))  # string course under the attic
    # The balcony over the arched door.
    c = (a0 + a1) / 2
    p.append(part(s.box(c - 2.5, c + 2.5, fwd, fwd + 0.9), 6.0, 6.4))

    outline = s.ring([(0, 0), (a0, 0), (a0, fwd), (a1, fwd), (a1, 0), (L, 0), (L, D), (0, D)])
    return {
        'o': [outline],
        'p': p,
        'v': 29.2,
        'g': [
            '###########',
            '#..#####..#',
            '#..#.#.#..#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
