"""Kunsten Museum of Modern Art, Kong Christians Allé 50, Aalborg (Alvar and Elissa Aalto with Jean-Jacques Baruël,
competition 1958, built 1968-72, opened 1972).

From OpenStreetMap way 91629774 (name "Kunsten", architect Alvar Aalto, Wikidata Q1802939), whose outline is kept as
`o`; Esri aerial imagery, from which every plan position below is measured; and two photographs on Wikimedia Commons
("KUNSTEN Aalborg 2006.jpg", the stepped central hall from the sculpture park on the west; "KUNSTEN Aalborg
aerial.jpg", the entrance side from across Kong Christians Allé to the east). The pin stands on the building.
The plan, square to the street grid at 45 degrees: on the north-west half the central exhibition hall, which rises
in setbacks (the "ziggurat") from the sculpture park toward its clerestory-lit top; a low gallery strip along the
park side; on the north-east, by the road, the flat-roofed entrance and office block, with a pointed glazed lantern
over the entrance hall at its south end; on the south-east half the galleries under five long two-sided skylights
running square to the street. Published: the plan is square and the museum covers over 6,000 m2 (floor area, with
the basement that the falling ground exposes on the park side). No heights are published: all are estimated from
the photographs (marble walls of the galleries about 6.5 m; the hall's setbacks at about 9, 12, 14 and 16.5 m;
the skylights rising about 2 m over the gallery roof).
`along` runs north-east (bearing 45, toward the road), from the pin; `out` runs south-east, from the hall toward the
skylit galleries.
"""


def draw(h):
    s = h.site(45)
    part = h.part
    p = []
    # The low gallery strip along the sculpture park (north-west and south-west sides).
    p.append(part(s.box(-26.0, -19.0, -33.0, 18.0), 0, 6.5))
    # The central exhibition hall, in setbacks rising from the park toward the clerestory top.
    p.append(part(s.box(-19.0, 10.6, -31.7, 4.0), 0, 9.0))
    p.append(part(s.box(-15.8, 0.8, -28.4, 0.5), 9.0, 12.0))
    p.append(part(s.box(-11.4, 0.8, -26.0, 0.2), 12.0, 14.2))
    p.append(part(s.box(-8.1, 0.8, -25.6, -0.4), 14.2, 16.5))
    # The entrance and office block by the road, flat-roofed, with a raised strip at its north end.
    p.append(part(s.ring([(11.4, -32.5), (29.2, -32.5), (29.2, -21.0), (27.0, -21.0), (27.0, -7.5), (29.2, -7.5),
                          (29.2, 3.2), (11.4, 3.2)]), 0, 8.0))
    p.append(part(s.box(13.5, 26.5, -31.0, -21.5), 8.0, 9.2))
    # The entrance hall's pointed glazed lantern.
    p.append(part(s.box(20.0, 31.5, -7.5, 2.5), 0, 6.0))
    p.append(part(s.box(22.0, 29.0, -5.5, 0.5), 6.0, 9.0, 3.0, 'pyramidal'))
    # The skylit galleries on the south-east half.
    p.append(part(s.box(-24.4, 29.2, 3.2, 28.0), 0, 6.5))
    p.append(part(s.box(-6.0, 21.0, 28.0, 36.0), 0, 6.5))
    p.append(part(s.box(-26.0, -15.0, 18.0, 28.5), 0, 4.0))
    # The five long two-sided skylights, running square to the street.
    for a0, a1 in [(-14.6, -8.1), (-5.7, 0.0), (2.4, 8.1), (11.4, 16.2), (19.5, 24.4)]:
        p.append([[s.box(a0, a1, 4.5, 32.5)], 6.5, 8.6, 2.1, 'gabled', None, 0])
    mark = ['...........',
            '...........',
            '.....###...',
            '.....###...',
            '...######..',
            '...######..',
            '.#########.',
            '.#########.',
            '###########',
            '###########',
            '...........']
    # From the sculpture park on the west, as the Commons photograph shows it: the hall's setbacks toward the viewer.
    return {'o': [MAPPED_RING], 'p': p, 'v': 110, 'g': mark}


# OpenStreetMap way 91629774 ("Kunsten"), [lon, lat].
MAPPED_RING = [[9.9051256, 57.0425458], [9.9050674, 57.0425773], [9.9054393, 57.0427802], [9.905537, 57.0428335],
               [9.9055612, 57.0428204], [9.9057417, 57.0429189], [9.9057966, 57.0428891], [9.9058515, 57.0428593],
               [9.905824, 57.0428443], [9.9059916, 57.0427534], [9.906069, 57.0427667], [9.906085, 57.0427694],
               [9.9061035, 57.0427726], [9.9061572, 57.0427434], [9.9061436, 57.042736], [9.9061642, 57.0427248],
               [9.9061794, 57.0427165], [9.9061654, 57.0427089], [9.9064493, 57.0425549], [9.9063406, 57.0424956],
               [9.9064367, 57.0424435], [9.906382, 57.0424136], [9.9060875, 57.0422531], [9.9059927, 57.0423045],
               [9.9057821, 57.0421897], [9.905741, 57.0422119], [9.9053809, 57.0424073], [9.9052916, 57.0423586],
               [9.9052523, 57.0424317], [9.9052257, 57.0424462], [9.9051069, 57.0424677], [9.9051606, 57.042497],
               [9.9050633, 57.0425118], [9.9051256, 57.0425458]]
