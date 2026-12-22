"""Musée d'art de Joliette, 145 rue du Père-Wilfrid-Corbeil (Père Wilfrid Corbeil, 1976; enlarged 1992; renovated and
extended by Les architectes FABG, reopened 2015).

OpenStreetMap maps only a museum node here, no building. The footprint is read from current satellite imagery
(Google, 2026, about 0.1 m a pixel), where the pin falls on the east arm's roof. Massing from two Wikimedia Commons
photographs: "MuseedartdeJoliette 2019.jpg" (the east side from across the L'Assomption, after FABG) and
"Édifice du musée d'art de Joliette.JPG" (the brick entrance front before 2015), and from FABG's description: the
1976 cruciform block, its brick stripped, with three new volumes added. What stands: the original block in the middle
and west with a rooftop plant room; on the east, a two-storey glazed arm with a white band between the floors; north of
it a one-storey white glass wing with a green roof and a terrace; behind them a dark two-storey volume clad in
perforated panels with a black box on top; and a glass emergency stair tower with a lantern. No heights are published:
all of them are estimated from the 2019 photograph (the ground storey of the glass arm taken as 4.5 m), the plan from
the imagery (corners good to about 2 m; the dark volume's north edge less sure, as the image leans).
`along` runs east (bearing 86, with the building's grid), `out` runs south; the origin is the pin.
"""

S = 0.0518   # metres per pixel of the 2x crop the plan was read from; the pin sits at pixel (571, 783)


def draw(h):
    s = h.site(86)
    part = h.part

    def box(x0, x1, y0, y1):
        return s.box((x0 - 571) * S, (x1 - 571) * S, (y0 - 783) * S, (y1 - 783) * S)

    p = []
    # The 1976 block: the west wing (two tall storeys) and the long south body with its plant room.
    p.append(part(box(100, 530, 400, 700), 0, 10.0))
    p.append(part(box(130, 530, 700, 1150), 0, 8.0))
    p.append(part(box(205, 370, 760, 1090), 8.0, 10.5))
    p.append(part(box(500, 600, 1010, 1120), 0, 5.0))
    # The east arm, glazed on two storeys toward the river, with the white band at the first floor.
    p.append(part(box(530, 1000, 600, 880), 0, 4.5))
    p.append(part(box(530, 1010, 595, 885), 4.5, 5.3))
    p.append(part(box(530, 1000, 600, 880), 5.3, 10.0))
    # The glass emergency stair at the south end of the arm, its lantern above the roofs.
    p.append(part(box(500, 590, 870, 1005), 0, 15.7))
    # The dark volume to the northwest: two storeys of perforated panels over a high ground storey.
    p.append(part(box(70, 430, 110, 400), 0, 13.5))
    # The black box on top, beside the terrace.
    p.append(part(box(430, 600, 140, 310), 0, 15.5))
    # The roof terrace between the dark volume and the white wing.
    p.append(part(box(430, 650, 310, 600), 0, 5.0))
    # The one-storey white glass wing with its green roof, on the lawn toward the river.
    p.append(part(box(610, 940, 120, 480), 0, 5.0))

    o = [s.at((x - 571) * S, (y - 783) * S) for x, y in
         ((70, 110), (430, 110), (430, 140), (610, 140), (610, 120), (940, 120), (940, 480), (1000, 480), (1000, 600),
          (1010, 600), (1010, 885), (600, 885), (600, 1120), (500, 1120), (500, 1150), (130, 1150), (130, 700),
          (100, 700), (100, 400), (70, 400))]
    # The mark: the river side, glass arm and stair lantern on the left, the black box and low wing to the right.
    mark = [
        '...##......',
        '...##.###..',
        '...##.###..',
        '.####.#####',
        '.##########',
        '.##########',
        '...........',
        '.#####.....',
        '.##########',
        '.##########',
    ]
    return {'o': [o + [o[0]]], 'p': p, 'v': 250, 'g': mark}
