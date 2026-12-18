"""Theatro Municipal do Rio de Janeiro (Francisco de Oliveira Passos with Albert Guilbert, 1905 to 1909).

OpenStreetMap outlines the theatre well (way 107748847, "Theatro Municipal", Wikidata Q1968538) and maps its central
dome, lantern and stage house as parts, but stands the whole outline as one hipped block of 20.6 m and leaves out the
two domed rotundas at the front corners. The outline is kept here and the parts redrawn from three photographs
(Wikimedia Commons: the front from the Praca Floriano, a view looking north-west from Cinelandia, and Marc Ferrez's
1909 view up the Avenida Central). No heights are published; all are estimates scaled from the 1909 photograph against
the mapped facade width of 36 m: the attic of the front about 21 m, the rotunda domes springing at about 23 m and their
finials near 30 m, the central dome to about 29.5 m with its lantern, sphere and gilded eagle (published span about
6 m) to about 35 m. The stage house follows the mapped part (ridge 32.4 to 33 m). The annex tower behind the stage
(OpenStreetMap "Anexo Theatro Municipal") is a separate building and is left out. `along` runs with the main front
(bearing 56), from the rotunda on the Avenida Treze de Maio side to the one on the Avenida Rio Branco side; `out`
runs south-south-east, towards the Praca Floriano: the front stands at out = 49, the back of the stage block at -39.
"""

OUTLINE = [[-43.1765383, -22.9086135], [-43.1766580, -22.9086587], [-43.1766690, -22.9086367],
           [-43.1769774, -22.9087502], [-43.1769694, -22.9087757], [-43.1770924, -22.9088225],
           [-43.1771021, -22.9088656], [-43.1770083, -22.9089580], [-43.1770140, -22.9089629],
           [-43.1769485, -22.9090300], [-43.1769272, -22.9090206], [-43.1768844, -22.9090859],
           [-43.1768451, -22.9090694], [-43.1767276, -22.9092548], [-43.1766968, -22.9092411],
           [-43.1766091, -22.9093748], [-43.1765893, -22.9093674], [-43.1765829, -22.9093811],
           [-43.1765653, -22.9093968], [-43.1765434, -22.9094015], [-43.1765244, -22.9093993],
           [-43.1765067, -22.9093891], [-43.1764954, -22.9093746], [-43.1764827, -22.9093907],
           [-43.1764585, -22.9093807], [-43.1764606, -22.9093760], [-43.1764315, -22.9093596],
           [-43.1764287, -22.9093649], [-43.1763721, -22.9093334], [-43.1763742, -22.9093279],
           [-43.1763475, -22.9093134], [-43.1763429, -22.9093160], [-43.1763237, -22.9093041],
           [-43.1763355, -22.9092857], [-43.1762981, -22.9092779], [-43.1762826, -22.9092608],
           [-43.1762766, -22.9092466], [-43.1762781, -22.9092243], [-43.1762903, -22.9092081],
           [-43.1763009, -22.9092015], [-43.1762792, -22.9091931], [-43.1763655, -22.9090552],
           [-43.1763388, -22.9090399], [-43.1764589, -22.9088435], [-43.1764215, -22.9088307],
           [-43.1764632, -22.9087560], [-43.1764447, -22.9087516], [-43.1764924, -22.9086254],
           [-43.1765383, -22.9086135]]


def draw(h):
    s = h.site(56, -22.90899, -43.17668)
    part = h.part
    ring = OUTLINE
    p = [part(ring, 0, 18.0)]
    # The front: the foyer block behind the colonnade, its attic at about 21 m, and the curved pediment over the
    # middle bays, with the foyer roof running back from it.
    p.append(part(s.box(-9, 12, 24, 48.5), 18.0, 21.0))
    p.append(part(s.box(-4.5, 7.5, 30, 49), 18.0, 25.0, 4.0, 'gabled'))
    # The two rotundas at the front corners: drums to 23 m, green domes, finial lanterns.
    for a in (-11.8, 14.8):
        p.append(part(s.circle(a, 43, 5.0, 24), 0, 23.0))
        p.append(part(s.circle(a, 43, 4.6, 24), 23.0, 28.5, 5.5, 'dome'))
        p.append(part(s.circle(a, 43, 1.1, 12), 28.5, 30.0, 1.5, 'cone'))
    # The side wings along the two avenues, under low hipped roofs.
    p.append(part(s.box(-20, -8, -2, 24), 18.0, 21.0, 3.0, 'hipped'))
    p.append(part(s.box(15, 26, -2, 24), 18.0, 21.0, 3.0, 'hipped'))
    # The auditorium: its drum, the great dome over it, the lantern, and the sphere with the gilded eagle.
    p.append(part(s.circle(4, 9.5, 12.5, 36), 18.0, 22.5))
    p.append(part(s.circle(4, 9.5, 11.5, 36), 22.5, 29.5, 7.0, 'dome'))
    p.append(part(s.circle(4, 9.5, 3.4, 16), 29.5, 31.8, 1.2, 'round'))
    p.append(part(s.circle(4, 9.5, 0.9, 12), 31.8, 33.6, 1.8, 'dome'))
    p.append(part(s.box(1, 7, 9, 10), 33.6, 35.0))
    # The stage house behind it, gabled towards the front, with its lower side bays; and the rear block.
    p.append(part(s.box(-5, 15, -30, -2), 18.0, 32.5, 5.0, 'gabled'))
    p.append(part(s.box(-12.5, 24, -30, -2), 18.0, 26.0))
    p.append(part(s.box(-26, 36, -38, -24), 18.0, 21.0, 3.0, 'hipped'))
    mark = ['.....#.....',
            '....###....',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Praca Floriano (Cinelandia), looking north-north-west at the front.
    return {'o': [ring], 'p': p, 'v': 326, 'g': mark}
