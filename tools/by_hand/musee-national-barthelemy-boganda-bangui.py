"""Musee national Barthelemy Boganda, Bangui, at the corner of the rue du Languedoc and the rue de l'Industrie.

From an old colour view and a recent one of the front, the view from the street in 2019 in the article "Passages
coloniaux" on politika.io, which also describes the house (two levels, a veranda below, a balcony above), and Esri's
imagery. A colonial house on a Z-shaped plan: two long wings joined by a short one. The upper floor of the front wing
stands out over a veranda on thin posts; at its right end is a taller bay with an open balcony, and on it a short clock
tower. The metal roofs behind the parapets are low.
The front wing in the photographs is the northern one: its parts have the lengths of that wing in the imagery, and
the clock tower shows on its north edge. The plan is OpenStreetMap's outline. Heights are estimates from the front's
width and a person in the photograph. The back of the house is known only from above. `along` runs west, `out` runs
north, to the street corner, from the pin.
"""


def draw(h):
    s = h.site(270)
    part = h.part
    p = []
    # The front (north-east) wing: along from -18 (its left end as seen from the street) to 4.2.
    p.append(part(s.box(-17.4, 4.2, 3.1, 10.2), 0, 4.2))
    p.append(part(s.box(-18.0, -3.8, 3.1, 12.5), 4.0, 8.5))
    p.append(part(s.box(-17.6, -3.8, 3.4, 11.6), 8.5, 9.5, 0.9, 'gabled'))
    for a in (-17.7, -13.2, -8.6, -4.0, 0.0, 3.9):
        p.append(part(s.box(a - 0.15, a + 0.15, 12.1, 12.4), 0, 4.0))
    # The taller bay: the balcony cut into it, its slab, rail, side walls and head.
    p.append(part(s.box(-3.8, 4.2, 3.1, 10.0), 4.0, 9.4))
    p.append(part(s.box(-3.8, 4.2, 10.0, 12.8), 4.0, 4.5))
    p.append(part(s.box(-3.8, 4.2, 12.7, 12.8), 4.5, 5.5))
    p.append(part(s.box(-3.8, -3.4, 10.0, 12.6), 4.5, 7.6))
    p.append(part(s.box(3.8, 4.2, 10.0, 12.6), 4.5, 7.6))
    p.append(part(s.box(-3.8, 4.2, 10.0, 12.8), 7.6, 9.4))
    # The clock tower.
    p.append(part(s.box(-0.9, 0.9, 11.2, 12.4), 9.4, 12.4))
    # The joining wing and the back (south-west) wing, with their low roofs.
    p.append(part(s.box(-4.2, 4.2, -9.8, 3.1), 0, 8.5))
    p.append(part(s.box(-3.8, 3.8, -9.4, 3.1), 8.5, 9.4, 0.8, 'gabled'))
    p.append(part(s.box(4.2, 21.6, -9.4, -3.6), 0, 4.2))
    p.append(part(s.box(4.2, 21.7, -9.8, -3.1), 4.2, 8.5))
    p.append(part(s.box(4.2, 21.3, -9.4, -3.5), 8.5, 9.4, 0.8, 'gabled'))
    mark = ['.......##..',
            '.......##..',
            '......#####',
            '###########',
            '#.#.#.#...#',
            '#.#.#.#...#',
            '###########',
            '#..#..#...#',
            '#..#..#...#']
    o = [s.ring([(-18.0, 12.5), (4.2, 12.8), (4.2, -3.1), (21.7, -3.1), (21.7, -9.8), (-4.2, -9.8), (-4.2, 3.1), (-18.0, 3.1)])]
    # From the street corner on the north, a little from the right.
    return {'o': o, 'p': p, 'v': 172, 'g': mark}
