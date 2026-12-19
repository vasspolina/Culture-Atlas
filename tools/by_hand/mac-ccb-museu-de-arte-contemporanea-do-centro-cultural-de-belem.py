"""MAC/CCB, Museu de Arte Contemporânea do Centro Cultural de Belém, Lisbon (Vittorio Gregotti and Manuel Salgado,
built 1988 to 1993; the museum, opened as the Museu Coleção Berardo in 2007, fills the Exhibition Centre).

The Centro Cultural de Belém has three built modules side by side along the river: the Conference Centre at the Praça
do Império end, the Performing Arts Centre in the middle (its stage tower stands at the north end), and the
Exhibition Centre at the west end. Only that west module is drawn here. Which module it is comes from OpenStreetMap
(the museum's node, Garagem Sul under its south terrace) and from Esri aerial imagery, where the stage tower's long
shadow marks the middle module. The plan is OpenStreetMap's (relations 11329391 and 11329248): a stone block of four
wings round a centre, about 103 m by 106 m, on a podium that carries the Jardim das Oliveiras on the river side and
the Jardim da Água on the north. Two planted courts open in the centre and a lower hall roof sits between them and
the south wing.
Seen in photographs from the Padrão dos Descobrimentos (Wikimedia Commons, "View from Padrão dos Descobrimentos -
Centro Cultural de Belém (2015).jpg", "CentroCulturalBelem-CCBY.jpg") and at the entrance. No heights are published:
all of them are estimates from those views and from OpenStreetMap's 9 to 15 m. Podium about 6 m over the avenue,
wings about 17 m, the north bar and its corner about 20 m, the centre hall 9 m.
The empty plot to the west is the site of modules 4 and 5, under construction, and is left out.
`along` runs east-north-east (bearing 72) along the river front from the podium's south-west corner; `out` runs
south-south-east toward the river, so the building lies at negative `out`: the south face of the podium at 0, the
north edge of the north garden at -180.
"""


def draw(h):
    s = h.site(72, 38.694451, -9.2094276)
    part = h.part
    box = s.box
    p = []
    # The podium: the Jardim das Oliveiras over Garagem Sul on the river side, the Jardim da Água on the north.
    p.append(part(box(0, 103, -33, 0), 0, 6.0))
    p.append(part(box(16.4, 103, -180, -139), 0, 3.0))
    # The four wings round the centre.
    p.append(part(box(16.3, 85, -63.8, -32.8), 0, 17.0))      # south wing, over the olive garden
    p.append(part(box(7.6, 16.3, -47.8, -32.9), 0, 10.0))     # the low south-west corner
    p.append(part(box(0.5, 16.4, -124, -47.8), 0, 17.0))      # west wing
    p.append(part(box(32.5, 85, -124, -108), 0, 17.0))        # north wing, gallery side
    p.append(part(box(32.5, 85, -139, -124), 0, 20.0))        # the higher bar along the north garden
    p.append(part(box(16.4, 32.5, -139, -108), 0, 20.0))      # north-west corner block
    p.append(part(box(85, 102.7, -139, -32.8), 0, 18.0))      # east wing on the street between the modules
    p.append(part(box(86, 101, -93, -72), 18.0, 19.5))        # its raised middle
    # The centre: a low hall behind the south wing, and the link between the two planted courts.
    p.append(part(box(16.4, 85, -93.6, -63.8), 0, 9.0))
    p.append(part(box(46.8, 54.6, -108, -93.6), 0, 9.0))
    # The stone pavilion with a pyramid roof at the north-east corner of the garden.
    p.append(part(box(93.7, 103, -179.9, -170.3), 0, 9.0, 3.0, 'pyramidal'))
    o = s.ring([(0, 0), (103, 0), (103, -180), (16.4, -180), (16.4, -124), (0.5, -124), (0.5, -47.8), (0, -33)])
    # Its mark: the stone blocks above the podium wall and its garden, as seen from the river.
    mark = ['...........',
            '........##.',
            '.##.....##.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '...........',
            '###########',
            '#.###.###.#']
    # From the river side, as from the Padrão dos Descobrimentos: the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
