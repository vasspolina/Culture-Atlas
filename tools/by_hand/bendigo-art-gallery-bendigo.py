"""Bendigo Art Gallery, 42 View Street, Bendigo: the parts that stand while the gallery is rebuilt.

The gallery is a row of top-lit courts set back from View Street behind a lawn: Bolton Court in front (the former
Bendigo Volunteer Rifles' Orderly Room, made a gallery by W. C. Vahland in 1890, its red-brick front with a
pediment and an arched door bared to the street in 1998), and behind it Drury Court (William Beebe, 1897) and Abbott
Court (1905), with a low sculpture annex at the back. Fender Katsalidis added an entrance wing and link galleries on
the Capital Theatre side (1998 to 2001) and a large gallery block at the rear (2014).

The gallery closed in December 2025 for a redevelopment that runs until early 2028 (construction from February 2026).
The City of Greater Bendigo's demolition plan, reproduced in the National Trust Bendigo branch newsletter of May
2025, keeps the three courts and the 2014 block and takes down everything between them and the Capital Theatre,
where the new building now goes up. That ground is a building site, so it is left empty here: what is drawn is the
courts, the sculpture annex, the 2014 block and the loading dock beside it.

Sources: OpenStreetMap's outline of the whole gallery (way 37555667), the Esri aerial view, the demolition plan for
the split between courts and the parts removed, and the photograph "Bendigo Art Gallery 2012.jpg" (Wikimedia Commons)
of Bolton Court from the View Street lawn. Nothing here is a published height: Bolton Court's eaves (7 m), ridge
(10.5 m) and pediment (8.4 m) are read from that photograph against its 26 m front; the rear courts' heights are
estimated (no part of them shows above Bolton Court's ridge in the photograph); the 2014 block (8 m) and the dock
(5 m) are estimates. Widths and depths come from the OpenStreetMap outline and the plan.

`along` runs south-east along Bolton Court's front, parallel to View Street, from the corner of the old entrance
wing (along = 0); `out` runs from that front towards View Street, so the building lies at negative `out` (the rear,
towards Rosalind Park, is out = -63).
"""


def draw(h):
    s = h.site(137, -36.7574219, 144.2765912)
    part = h.part
    p = []
    # Bolton Court: one tall hall across the front, hipped roof, a small pediment over the arched door in the middle.
    p.append(part(s.box(25.4, 51.3, 0, -11), 0, 10.5, 3.5, 'hipped'))
    p.append(part(s.box(35.3, 41.4, 0.4, -6), 0, 8.4, 1.4, 'gabled'))
    # Drury Court and Abbott Court behind it, side by side, each top-lit, with a raised skylight along its ridge.
    for a0, a1 in ((25.4, 38.3), (38.3, 51.3)):
        p.append(part(s.box(a0, a1, -11, -31.5), 0, 10.2, 2.8, 'hipped'))
        m = (a0 + a1) / 2
        p.append(part(s.box(m - 2.5, m + 2.5, -14.5, -28), 9.4, 10.6))
    # The sculpture annex across the back of the courts.
    p.append(part(s.box(25.4, 51.3, -31.5, -37.3), 0, 5.0))
    # The 2014 gallery block at the rear, flat-roofed, and the loading dock in front of it.
    p.append(part(s.box(-21.2, 1.0, -37.3, -62.9), 0, 8.0))
    p.append(part(s.box(-21.2, -9.7, -25.3, -37.3), 0, 5.0))
    o = [s.box(25.4, 51.3, 0, -37.3), s.ring([(-21.2, -25.3), (-9.7, -25.3), (-9.7, -37.3), (1.0, -37.3), (1.0, -62.9), (-21.2, -62.9)])]
    # Bolton Court's front: the hipped roof, the pediment, pilasters and the arched door.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '###########',
            '#.#..#..#.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the View Street lawn: the front faces south-west, so the camera looks north-east.
    return {'o': o, 'p': p, 'v': 47, 'g': mark}
