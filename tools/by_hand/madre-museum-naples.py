"""Madre, museo d'arte contemporanea Donnaregina, Via Settembrini 79, Naples (Palazzo Donnaregina: a 17th-century core,
Palazzo Capano, with 18th- and 19th-century wings; restored for the museum by Alvaro Siza, 2003 to 2007).

OpenStreetMap maps the museum only as a point (node 13789450954, "Museo Madre", where the record's pin is) and draws no
building over the block, so everything here is drawn by hand. Sources: Siza's upper-floor plan published on Divisare
(the block and its central court, scaled by the court's published size), the project text there (the court is 16.55 by
33.0 m and lies 5.44 m above Via Settembrini; plant boxes on the roof), Google and Esri aerial views (the block between
Via Settembrini to the north, Vico Donnaregina to the west and Via Loffredi to the east, green roofs on the side wings,
the plant enclosure on the north wing), and the courtyard photograph on Wikimedia Commons ("Museo Madre,.jpg": three
storeys of about 6.5 m and an attic above the court floor).
Published: the court's size and level. Estimated: the plan outline (from the drawing, about 74.7 m long on the west side,
67.3 m on the east, 33 m across at the south end, 27.5 m along the slanting front), the height (27 m above Via
Settembrini, from the court photograph), the plant enclosure. The aerial views lean north by about 4 m at the roof;
the footprint is set back by that much, between the street lines. `along` runs north-north-west up the Via Loffredi
side from the south-east corner; `out` runs east-north-east, so the block lies at negative out. The front on Via
Settembrini, with the entrance, is the slanting north end; the court lies at along 17.4 to 50.4, out -24.4 to -7.9.
"""


def draw(h):
    s = h.site(337.2, 40.854665, 14.259016)
    part = h.part
    # The block: straight on Via Loffredi, slanting on Via Settembrini, slightly bent on Vico Donnaregina.
    body = s.ring([(0, 0), (67.3, 0), (74.7, -27.5), (60.6, -30.6), (48.9, -31.8), (0, -33.0)])
    court = s.box(17.4, 50.4, -24.4, -7.9)
    p = [[[body, court], 0, 27.0, 0, '', None, 0]]
    # The court floor, raised 5.44 m above the street, over Siza's hall.
    p.append(part(court, 0, 5.44))
    # The sound-proofed plant enclosure on the roof of the north wing.
    p.append(part(s.box(57.5, 65.5, -25.0, -5.0), 27.0, 29.5))
    # Its mark: the palazzo's rows of windows and the arched door, with Paladino's horse on the roof.
    mark = ['......#....',
            '......####.',
            '......#..#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '####...####']
    # Seen from Via Settembrini, looking south-south-east at the front.
    return {'o': [body, court], 'p': p, 'v': 173, 'g': mark}
