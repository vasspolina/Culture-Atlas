"""MAMbo, Museo d'Arte Moderna di Bologna, Via Don Giovanni Minzoni 14: the former Forno del Pane, the municipal bakery
built in 1915 under mayor Francesco Zanardi and enlarged in the 1940s, converted into the museum (opened 2007) by Studio
Arassociati after a project by Aldo Rossi. The porticoed front on Via Don Minzoni is part of the Porticoes of Bologna
World Heritage listing ("Edificio porticato del MAMbo").

OpenStreetMap maps the museum grounds (way 161697861, tourism=museum, name MAMbo) and, untagged and without heights, the
buildings inside them: the long front range on Via Don Minzoni with its return at the west end (148747138), the wide
block behind its eastern half (148747423, the Sala delle Ciminiere), a low wing round a terrace at the west (148747116)
and two low strips along the south side (148747208, and 148747317 under glass). Their rectangles are taken as they are.
The parts come from the photograph "Bologna Mambo.jpg" on Wikimedia Commons (the front from across Via Don Minzoni: a
ground-floor portico of square piers with two wider arches, then a storey of tall arched windows and a storey of square
windows under a cornice, with a raised gable and ball finials over one bay) and from Esri aerial imagery (hipped tile
roofs over the front range and its west return, one big hipped roof over the hall behind with two brick chimneys of the
old ovens standing through its south slope, the flat terrace roof with skylights to the west, low roofs to the south).
No heights are published. Estimated from the photograph, scaled by the cars and the piers: the portico about 6.5 m, the
cornice of the front range about 17.5 m, its ridge about 21 m. Estimated from the aerial view only: the hall behind
(eaves 17.5 m, ridge 24 m), the two chimneys (to about 27 m, from the length of their shadows), the west wing round the
terrace (6 m) and the south strips (5 to 6 m).
`along` runs east-south-east along the front on Via Don Minzoni, from the west corner (0) to the Via Fratelli Rosselli
corner (106); `out` runs south-south-west from the street front into the block, to the south side at about out = 38.
"""


def draw(h):
    s = h.site(106.5, 44.50287, 11.3362318)
    part = h.part
    p = []
    # The front range on Via Don Minzoni: the deeper western half, then the shallower eastern half in front of the hall.
    p.append(part(s.box(0, 45.8, 0, 12.9), 0, 21.5, 4.0, 'hipped'))
    p.append(part(s.box(45.8, 105.9, 0, 8.0), 0, 20.5, 3.0, 'hipped'))
    # The return at the west end, down to the angled corner on the garden side.
    p.append(part(s.box(0, 8.4, 12.9, 23.0), 0, 20.5, 3.0, 'hipped'))
    p.append(part(s.ring([(8.4, 18.3), (15.8, 19.6), (14.2, 25.7), (8.4, 24.3)]), 0, 17.5))
    # The Sala delle Ciminiere behind the eastern half, under one big hipped roof, and the strip at its east end.
    p.append(part(s.box(45.8, 105.6, 8.0, 30.7), 0, 24.0, 6.5, 'hipped'))
    # The two chimneys of the bakery ovens, through the south slope of the hall's roof.
    for a in (61.0, 85.0):
        p.append(part(s.box(a - 0.9, a + 0.9, 21.1, 22.9), 0, 27.0))
    # The low wing round the terrace at the west (foyer and conference hall towards the Cavaticcio garden).
    p.append(part(s.ring([(8.5, 18.3), (8.4, 12.9), (45.8, 12.9), (45.7, 32.5), (31.4, 30.9), (14.2, 25.7), (15.8, 19.6)]), 0, 6.0))
    # The low strips along the south side; the eastern one roofed in glass.
    p.append(part(s.ring([(45.7, 30.7), (89.8, 30.7), (89.6, 37.6), (55.4, 33.5), (45.7, 32.5)]), 0, 6.0))
    p.append(part(s.ring([(89.6, 37.6), (89.8, 30.7), (104.9, 30.8), (104.8, 36.7), (102.5, 38.8), (101.2, 38.7)]), 0, 5.0))
    outline = s.ring([(0, 0), (105.9, 0.1), (105.9, 2.2), (105.6, 12.2), (105.5, 25.7), (104.9, 25.7), (104.8, 36.7),
                      (102.5, 38.8), (101.2, 38.7), (89.6, 37.6), (55.4, 33.5), (45.7, 32.5), (31.4, 30.9), (14.2, 25.7),
                      (-0.2, 21.8)])
    # Its mark: the front on Via Don Minzoni, the cornice, the two storeys of windows and the portico of square piers.
    mark = ['#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from Via Don Minzoni: the front faces north-north-east, so the camera looks south-south-west.
    return {'o': [outline], 'p': p, 'v': 196, 'g': mark}
