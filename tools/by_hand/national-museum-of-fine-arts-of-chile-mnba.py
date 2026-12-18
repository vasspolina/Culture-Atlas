"""Palacio de Bellas Artes, Parque Forestal, Santiago: Museo Nacional de Bellas Artes (MNBA), and behind it the Museo de
Arte Contemporaneo (Emile Jequier, opened 21 September 1910; cast-iron and glass roof of the central hall from the
Compagnie Centrale, Belgium).

OpenStreetMap outlines the whole palace well (way 944936374, "Palacio Museo de Bellas Artes", 105 corners; checked
against Esri satellite imagery) but gives it no height. The outline is kept here and set square to a frame at bearing
15, along which every wall of it runs. Sources: the frontal view of the facade on Jose Miguel de la Barra (Commons,
"Museo Nacional de Bellas Artes, Santiago 20230311.jpg"), a drone view looking west over the whole palace ("Museo de
Bellas Artes desde arriba.jpg"), a side view from the Parque Forestal, and the satellite image. Two parts: the MNBA in
front (67 m of facade, 43 m deep) round a hall under a low hipped glass roof, with a central pavilion under a tall
squared dome and four corner pavilions under small domes; a tall gabled hall joining it to the rear block (the MAC),
44 by 52 m, a storey and a mansard round a roofed court, with a squared dome over its west entrance. Plan sizes are from
the outline; no heights are published, so all are estimates scaled from the frontal photograph (people and the 67 m
facade): cornice balustrade 19 m, central dome about 28.5 m to its top and 30 m to the finial base, corner domes 23.5 m.
`along` runs north-north-east along the main facade, from its south corner (along = -58) to its north corner (9);
`out` runs east-south-east toward the street: the MAC's west front at out = -45, the MNBA's facade at out = 68 to 71.
The pin lies a few metres off the north wall of the MAC block, in the park.
"""

OUTLINE = [
    (-70.6445388, -33.4351008), (-70.6445209, -33.4350471), (-70.6445174, -33.4350364), (-70.6444873, -33.4350433),
    (-70.6444834, -33.4350317), (-70.6444813, -33.4350253), (-70.6444665, -33.4350287), (-70.6444564, -33.4349984),
    (-70.6444421, -33.4349554), (-70.6444377, -33.4349564), (-70.6444059, -33.4349409), (-70.6444045, -33.4349367),
    (-70.6440289, -33.4350236), (-70.6440259, -33.4350148), (-70.6439388, -33.4350349), (-70.6439417, -33.4350437),
    (-70.6439302, -33.4350464), (-70.6439635, -33.4351467), (-70.6437546, -33.4351950), (-70.6437213, -33.4350947),
    (-70.6437187, -33.4350869), (-70.6437229, -33.4350859), (-70.6437072, -33.4350386), (-70.6436938, -33.4350209),
    (-70.6436833, -33.4350114), (-70.6436808, -33.4350154), (-70.6436643, -33.4350081), (-70.6436669, -33.4350041),
    (-70.6436508, -33.4349990), (-70.6436368, -33.4349978), (-70.6435703, -33.4350132), (-70.6435711, -33.4350155),
    (-70.6433817, -33.4350593), (-70.6433809, -33.4350570), (-70.6433144, -33.4350723), (-70.6433032, -33.4350794),
    (-70.6432925, -33.4350907), (-70.6432972, -33.4350930), (-70.6432876, -33.4351063), (-70.6432829, -33.4351040),
    (-70.6432798, -33.4351166), (-70.6432792, -33.4351376), (-70.6432949, -33.4351848), (-70.6432997, -33.4351837),
    (-70.6433364, -33.4352941), (-70.6433253, -33.4352966), (-70.6433276, -33.4353036), (-70.6433217, -33.4353123),
    (-70.6433098, -33.4353150), (-70.6433221, -33.4353520), (-70.6433307, -33.4353500), (-70.6433400, -33.4353779),
    (-70.6433492, -33.4354058), (-70.6433407, -33.4354078), (-70.6433529, -33.4354448), (-70.6433647, -33.4354420),
    (-70.6433752, -33.4354469), (-70.6433775, -33.4354539), (-70.6433886, -33.4354513), (-70.6434252, -33.4355617),
    (-70.6434204, -33.4355628), (-70.6434361, -33.4356101), (-70.6434495, -33.4356278), (-70.6434600, -33.4356373),
    (-70.6434625, -33.4356333), (-70.6434789, -33.4356406), (-70.6434764, -33.4356446), (-70.6434925, -33.4356497),
    (-70.6435065, -33.4356509), (-70.6435730, -33.4356355), (-70.6435722, -33.4356332), (-70.6437616, -33.4355894),
    (-70.6437624, -33.4355917), (-70.6438289, -33.4355763), (-70.6438401, -33.4355693), (-70.6438508, -33.4355580),
    (-70.6438461, -33.4355557), (-70.6438557, -33.4355424), (-70.6438603, -33.4355447), (-70.6438635, -33.4355320),
    (-70.6438641, -33.4355111), (-70.6438484, -33.4354639), (-70.6438441, -33.4354648), (-70.6438415, -33.4354570),
    (-70.6438304, -33.4354236), (-70.6438082, -33.4353567), (-70.6440172, -33.4353084), (-70.6440394, -33.4353753),
    (-70.6440505, -33.4354087), (-70.6440620, -33.4354061), (-70.6440649, -33.4354148), (-70.6441520, -33.4353947),
    (-70.6441491, -33.4353859), (-70.6445248, -33.4352991), (-70.6445234, -33.4352949), (-70.6445411, -33.4352680),
    (-70.6445456, -33.4352669), (-70.6445303, -33.4352209), (-70.6445212, -33.4351936), (-70.6445360, -33.4351902),
    (-70.6445339, -33.4351838), (-70.6445300, -33.4351721), (-70.6445601, -33.4351652), (-70.6445566, -33.4351544),
    (-70.6445388, -33.4351008),
]


def draw(h):
    s = h.site(15, -33.435, -70.644)
    part = h.part
    o = [list(p) for p in OUTLINE]
    p = []
    # The MNBA in front (corners 18 to 85 of the outline) and the MAC behind (86 to 17), split on the line out = 7.5 to 27.5.
    front = o[18:86] + [o[18]]
    rear = o[86:104] + o[0:18] + [o[86]]
    p.append([[front], 0, 19.0, 0, '', None, 0])
    # The central hall: its glass roof, low and hipped, rising behind the balustrade.
    p.append(part(s.box(-47, -3, 36, 62), 17.0, 21.5, 4.5, 'hipped'))
    p.append(part(s.box(-40, -10, 42, 56), 21.5, 23.5, 2.0, 'hipped'))
    # The central pavilion on the facade: its attic and broken pediment, the squared dome, the finial.
    p.append(part(s.box(-33.8, -15.7, 61, 71), 0, 20.5))
    p.append(part(s.box(-28.5, -21.0, 69.5, 71), 20.5, 23.0, 2.5, 'gabled'))
    p.append(part(s.box(-32.5, -17.0, 59, 70), 20.5, 28.5, 7.5, 'dome'))
    p.append(part(s.box(-25.6, -23.9, 63.6, 65.4), 28.5, 30.0, 1.5, 'pyramidal'))
    # The four corner pavilions, each under a small square dome with a lantern.
    for a0, a1 in ((-58, -48), (-1, 9)):
        for o0, o1 in ((58, 68.5), (27.5, 37.5)):
            p.append(part(s.box(a0, a1, o0, o1), 0, 20.0))
            p.append(part(s.box(a0 + 1.2, a1 - 1.2, o0 + 1.2, o1 - 1.2), 20.0, 23.5, 3.5, 'dome'))
            am, om = (a0 + a1) / 2, (o0 + o1) / 2
            p.append(part(s.box(am - 0.8, am + 0.8, om - 0.8, om + 0.8), 23.5, 24.5, 1.0, 'pyramidal'))
    # The hall that joins the two blocks, its gabled roof running back to the glass hall.
    p.append(part(s.box(-33.6, -15.0, 7.5, 36), 0, 20.0, 4.5, 'gabled'))
    # The MAC: a storey to the cornice, then a mansard set in round a flat roof, and the roofed court in the middle.
    p.append([[rear], 0, 15.5, 0, '', None, 0])
    p.append(part(s.box(-44.0, -4.0, -43.0, 5.5), 15.5, 18.5))
    p.append(part(s.box(-36, -12, -29, -9), 16.0, 20.0, 3.0, 'hipped'))
    # Its west entrance pavilion and squared dome, facing the park.
    p.append(part(s.box(-31.2, -16.4, -45.5, -35), 0, 18.5))
    p.append(part(s.box(-29.5, -18.0, -44.5, -36), 18.5, 25.0, 6.5, 'dome'))
    # Its mark: the facade, the squared dome over the arched door between the two corner domes.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '#.#..#..#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Jose Miguel de la Barra: the camera looks west-north-west at the facade.
    return {'o': [o], 'p': p, 'v': 285, 'g': mark}
