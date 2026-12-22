"""Japan Folk Crafts Museum (日本民藝館), 4-3-33 Komaba, Meguro, Tokyo: the main building (本館) designed by Yanagi
Soetsu and opened in 1936; behind it the reinforced-concrete new wing (新館, 1982-83, on the site of the old reception
hall); across the road to the west the stone-roofed nagayamon (長屋門), a Meiji farmhouse gatehouse from northern Kanto
that Hamada Shoji had moved here, the street front of the West Building (Yanagi's former house).

The main building is a two-storey timber kura-style house under tiled roofs: Oya stone below, white plaster above, a
central stair hall with two rooms either side on each floor. To the street it shows two forward wings under
hip-and-gable roofs, their gables to the road, and between them a recessed centre with a lower hipped roof whose ridge
runs along the street and a pent roof over the entrance. Sources: OpenStreetMap way 133340564 (日本民藝館), whose outline
has the recess (8.8 m wide, 4.3 m deep) and the new wing behind, and way 133339481 (日本民芸館 西館), whose narrow street
part is the gatehouse; ja.wikipedia (structure, plan, 685 m2 main / 754 m2 new floor areas); photographs on Wikimedia
Commons ("Nihon mingeikan meguro 2009.JPG", "Japan Folk Crafts Museum 2026 Aug 30 various 01/02/03.jpg" of the main
front; "Mingeikan-1.jpg" and "Nihon mingeikan meguro 2009-2.JPG" of the gatehouse). Plan sizes are from the mapped
outlines; no heights are published: eaves at 7 m, the wing ridges at 10.8 m, the centre's at 9.6 m, the gatehouse's
eaves at 4 m and ridge at 6.6 m are scaled from the photographs; the new wing (not seen in any photograph used) is
an estimate, two storeys under a hipped roof.
`along` runs along the main front from its south-west corner to the north; `out` runs east, from the street into the
building (negative out lies across the road, to the west).
"""


def draw(h):
    s = h.site(357, 35.660694, 139.6791199)
    part = h.part
    p = []
    # The two forward wings, gables to the street.
    for a0, a1 in ((0.0, 8.7), (17.5, 26.4)):
        p.append(part(s.box(a0, a1, 0.0, 15.6), 0, 7.0))
        p.append(part(s.box(a0 - 0.7, a1 + 0.7, -0.7, 15.6), 7.0, 10.8, 3.8, 'half-hipped'))
    # The recessed centre with the stair hall, its hipped roof running along the street.
    p.append(part(s.box(8.7, 17.5, 4.3, 15.6), 0, 6.8))
    p.append(part(s.box(7.0, 19.2, 3.7, 12.5), 6.8, 9.6, 2.8, 'hipped'))
    # The pent roof over the entrance.
    p.append(part(s.box(8.7, 17.5, 2.9, 4.3), 3.0, 3.5))
    # The new wing behind (estimate).
    p.append(part(s.box(0.4, 23.5, 15.6, 31.0), 0, 8.0))
    p.append(part(s.box(0.1, 23.8, 15.6, 31.3), 8.0, 10.5, 2.5, 'hipped'))
    # The stone-roofed nagayamon across the road.
    p.append(part(s.box(17.9, 37.3, -20.0, -13.2), 0, 4.0))
    p.append(part(s.box(17.3, 37.9, -20.6, -12.6), 4.0, 6.6, 2.6, 'half-hipped'))
    o_main = s.ring([(0.0, 0.0), (8.7, -0.3), (8.8, 4.3), (17.3, 4.3), (17.6, 0.1), (26.4, -0.1), (25.9, 15.6),
                     (23.7, 15.7), (23.3, 31.3), (7.9, 31.0), (0.4, 30.8)])
    o_gate = s.box(17.9, 37.3, -20.0, -13.2)
    # Its mark: the front, two gabled wings either side of the lower centre and its entrance.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '###.....###',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    # The front faces west to the road; the camera looks east at it.
    return {'o': [o_main, o_gate], 'p': p, 'v': 87, 'g': mark}
