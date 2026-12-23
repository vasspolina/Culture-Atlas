"""CCA Derry~Londonderry (Centre for Contemporary Art), 10-12 Artillery Street, Derry: a three-storey rendered
Georgian-style terrace building inside the city walls, facing the walls across Artillery Street; fitted out for the
centre by Michael Carr Architects, opened in autumn 2012 (Photoireland wiki).

Organisation rule: the centre is the building's occupant (its name runs across the front over the ground floor; its
address and charity register give 10-12 Artillery Street), so the building it occupies is drawn. OpenStreetMap maps
it as way 333673459 'Center for Contemporary Art' (addr:street Artillery Street): about 22 m of front on the street
and 14 to 24 m deep, with jogs at the back; No 8 Artillery Street (way 439071280) adjoins it to the north-east and
the former Synod Hall to the south-west. The outline is taken as mapped.

Sources: the geograph photograph 'Centre for Contemporary Arts' (Commons, 7098039), taken from the wall walk: nine
bays over three storeys, round-arched windows on the ground floor, a slate roof pitched to a ridge with three brick
chimney stacks; the geograph photograph 'Synod Hall' (7098042), which shows the CCA's plain gable end with its
chimney to the south-west; Esri World Imagery (zoom 19), which shows the slate front range along the street and
behind it a large pale flat roof over the rest of the plot.

No heights are published. Estimated from the front photograph against the 22 m front: eaves 9.5 m, ridge 12.7 m
over a front range about 9 m deep, chimneys to 14.2 m. The rear block's height (8.5 m, flat) is an estimate: its
shadow shows it stands above the yards behind it, and it is lower than the front eaves in the street photograph.

`along` runs north-east along Artillery Street (bearing 47) from the south-west corner of the front; `out` runs
south-east towards the street and the walls, so the front is at out = 0 and the building lies at negative out.
The pin is on Artillery Street about 35 m north-east of the building's middle; the building's middle is at about
54.99420, -7.32143.
"""

OUTLINE = [[-7.3214187, 54.9940883], [-7.3211651, 54.9942238], [-7.3213182, 54.9943163], [-7.3213861, 54.9942808],
           [-7.3214182, 54.9943008], [-7.3215492, 54.9942316], [-7.321524, 54.9942159], [-7.3215481, 54.9942031],
           [-7.321498, 54.9941719], [-7.3215145, 54.9941632], [-7.3214867, 54.9941459], [-7.3215, 54.9941389],
           [-7.3214187, 54.9940883]]

EAVES = 9.5        # front range eaves (estimate)
RIDGE = 12.7       # front range ridge (estimate)
DEPTH = 9.0        # front range depth (estimate)
BACK = 8.5         # rear block, flat (estimate)
STACK = 14.2       # chimney tops (estimate)


def draw(h):
    s = h.site(47, OUTLINE[0][1], OUTLINE[0][0])
    part = h.part
    a_end = s.of(OUTLINE[1])[0]
    p = []
    # The rear block over the whole plot.
    p.append(part(OUTLINE, 0, BACK))
    # The front range on Artillery Street: three storeys under a slate roof pitched to a ridge along the street.
    p.append(part(s.box(0.0, a_end, -DEPTH, 0.0), 0, RIDGE, RIDGE - EAVES, 'gabled'))
    # Three brick chimney stacks on the ridge: one on the south-west gable, two measured on the front photograph.
    for a in (0.8, 6.7, 14.3):
        p.append(part(s.box(a - 0.5, a + 0.5, -DEPTH / 2 - 0.4, -DEPTH / 2 + 0.4), RIDGE - 1.0, STACK))
    # Its mark: the nine-bay front, roof and stacks, arched windows below.
    mark = ['.#...#...#.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the city wall walk, looking north-west at the front.
    return {'o': [OUTLINE], 'p': p, 'v': 317, 'g': mark}
