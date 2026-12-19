"""Vizcaya Museum and Gardens: the Main House of James Deering's villa on Biscayne Bay, 3251 South Miami Avenue
(F. Burrall Hoffman, architect, with Paul Chalfin, design director; built 1914-1916, finished 1922; courtyard roofed in
glass in the 1980s, the canopy renewed since).

Sources: the photograph of the garden front in the Wikipedia article ("Villa Vizcaya 20110228.jpg"), the panorama of
the bay front with the Stone Barge ("Coco Grove FL Vizcaya mansion and barge pano01.jpg"), the entrance front
("VizcayaMansion.JPG"), the view from the Mound, and Esri World Imagery from straight above. The museum names the fronts
by nominal compass: east to the bay (the only symmetrical front), south to the formal gardens, west the entrance, north
the swimming pool. In truth the house is turned about 37 degrees: the bay front faces south-east, the garden front
south-west.

What the aerial shows: a block about 40 by 47 m round a courtyard of about 17 by 14 m (now under a glass hipped roof),
four corner pavilions with their own hipped tile roofs, the two on the bay side (the south and east corners) carried up
as towers, a recessed entrance range on the north-west between the two lower pavilions. OpenStreetMap's outline (way
301895039, "Villa Vizcaya", height 21.5 m) matches the aerial and is kept as the footprint; its corners give every
position here. No heights are published but OpenStreetMap's 21.5 m, taken as the towers' tops; the rest is estimated
from the garden-front photograph by storeys: ranges with eaves at 14 m and ridges at 17 m, towers with eaves at
18.5 m, the entrance range lower, about 12 m.

`along` runs down the garden front from the west corner (along 0) to the south corner by the bay (along 40.4), on
bearing 142.5; `out` runs square to it, negative into the house, from the garden front (out 0) to the pool front
(out -49). The bay front is at along 37-40, the entrance front at along 0-8.
"""


def draw(h):
    s = h.site(142.5, 25.744390, -80.210804)    # the west corner of the house, on OpenStreetMap's outline
    part = h.part
    p = []
    # The four ranges round the courtyard, hipped tile roofs.
    p.append(part(s.box(10.7, 28.5, -2.2, -18.0), 0, 17.0, 3.0, 'hipped'))     # garden range, loggias on both floors
    p.append(part(s.box(26.5, 37.1, -13.2, -36.0), 0, 17.0, 3.0, 'hipped'))    # bay range, between the towers
    p.append(part(s.box(11.0, 28.5, -32.0, -46.8), 0, 17.0, 3.0, 'hipped'))    # pool range
    p.append(part(s.box(7.7, 10.5, -18.0, -31.2), 0, 12.0, 1.5, 'hipped'))     # entrance range, the three arches
    # The courtyard under its glass hipped roof, standing above the entrance range.
    p.append(part(s.box(10.5, 26.5, -18.0, -32.0), 0, 17.8, 3.8, 'hipped'))
    # The raised centre of the bay front (the gable over the three arches).
    p.append(part(s.box(35.0, 37.1, -21.0, -28.2), 0, 16.2))
    # The two lower pavilions on the entrance side.
    p.append(part(s.box(-0.2, 10.7, -0.1, -18.0), 0, 17.5, 3.0, 'hipped'))     # west corner
    p.append(part(s.box(0.7, 11.0, -31.2, -49.0), 0, 17.5, 3.0, 'hipped'))     # north corner
    # The two towers on the bay side.
    p.append(part(s.box(28.5, 40.4, -2.2, -13.2), 0, 21.5, 3.0, 'hipped'))     # south corner, seen from the gardens
    p.append(part(s.box(28.5, 40.3, -36.0, -46.8), 0, 21.5, 3.0, 'hipped'))    # east corner
    # Chimneys that stand above the roofs in the photographs.
    for a, o, top in ((30.0, -4.0, 23.2), (30.0, -45.0, 23.2), (14.0, -3.5, 18.8), (24.0, -3.5, 18.8), (5.0, -2.0, 19.0)):
        p.append(part(s.box(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 0, top))
    # The ground the house covers, as OpenStreetMap outlines it.
    o = [[-80.2108042, 25.7443918], [-80.2106628, 25.7444895], [-80.210615, 25.7444334], [-80.2105103, 25.7445057],
         [-80.210553, 25.7445559], [-80.2104122, 25.7446531], [-80.2103497, 25.7445797], [-80.2103672, 25.7445676],
         [-80.2101988, 25.7443698], [-80.2101892, 25.7443586], [-80.2102742, 25.7442999], [-80.2102937, 25.7443228],
         [-80.2104745, 25.7441979], [-80.2104544, 25.7441742], [-80.2105411, 25.7441143], [-80.2107215, 25.7443262],
         [-80.2107384, 25.7443145], [-80.2108042, 25.7443918]]
    # Its mark: the garden front, the tower on the right above the long hipped roof, the three arches below.
    mark = ['.......###.',
            '......#####',
            '......#.#.#',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.##.#',
            '###########']
    # Seen from the formal gardens, as in the article's photograph: the camera looks north-east at the garden front.
    return {'o': [o], 'p': p, 'v': 52, 'g': mark}
