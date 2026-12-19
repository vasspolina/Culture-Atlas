"""Ny Carlsberg Glyptotek, Dantes Plads 7, Copenhagen (Vilhelm Dahlerup, 1897; Winter Garden and its dome, Dahlerup,
1906; rear building Hack Kampmann, 1906; infill wing Henning Larsen, 1996).

OpenStreetMap outlines the whole block well (relation 1322262, with three open courts as inner rings) but gives it no
parts and no height. The outline is kept as it is mapped. The parts follow Esri World Imagery (zoom 19, resampled into
this frame) and these Wikimedia Commons pictures: "Main entrance, Ny Carlsberg Glyptotek.jpg" (the front on Dantes
Plads), "Ny Carlsberg Glyptotek aerial.jpg" (front and the northwest side, with the dome, from the City Hall tower),
"Tivoli taarn 06.jpg" (the dome on its square base above the glazed court), "Kampmann bygningen, facade.JPG" (the
southwest front with the stepped pyramid and Athena), "Ny Carlsberg Glyptotek facade laterale.jpg" (the side wall), and
Dahlerup's coloured elevation of the front (1890). The published facts are the layout: Dahlerup's three-winged red
brick front building, the glazed Winter Garden between the two buildings with its dome of iron and glass, Kampmann's
two-storey building of four wings round the extended axis, with the stepped pyramid over its southwest front, and
Larsen's three-storey wing in a former courtyard (Danish and English Wikipedia). No heights are published: every
height here is estimated from the photographs and from the elevation scaled to the mapped front, 65 m wide. The front
arcades about 9 m to the cornice, 13 m to their glazed roofs; the entrance block 17.5 m to its attic; the side walls
12.5 m; the dome a drum 15 m across, from about 17 m to 20.5 m, its glass dome to 28.5 m and lantern to about 33 m;
the Kampmann walls 12.5 m, its middle block 15.5 m, the pyramid to 22.5 m.

`along` runs along the front on Dantes Plads from its northwest corner to its southeast corner (bearing 131.4); `out`
runs into the block, southwest, from the front (out = 0) to Kampmann's southwest front (out = 117). The building's
middle axis is along = 32.65; the pin stands on the entrance block (along 32.6, out 3.3).
"""


def draw(h):
    s = h.site(131.4, 55.673155, 12.572225)
    part = h.part
    box = s.box
    ax = 32.65
    p = []
    # Dahlerup's front range on Dantes Plads: arcades with lunettes, under long glazed roofs.
    p.append(part(box(0, 65.3, 0, 11), 0, 13.0, 4.0, 'hipped'))
    # The entrance block in the middle, to its attic, with the sculpture group on top, and the copper roof behind it.
    p.append(part(box(ax - 6.2, ax + 6.2, -1.0, 10.0), 0, 17.5))
    p.append(part(box(ax - 2.5, ax + 2.5, 2.5, 4.5), 17.5, 20.0))
    p.append(part(box(ax - 5.5, ax + 5.5, 10.0, 24.0), 0, 15.5, 3.5, 'hipped'))
    # The pavilions where the side wings meet the front range, under pyramid roofs.
    p.append(part(box(-1.3, 9.5, 9, 21), 0, 15.5, 3.5, 'pyramidal'))
    p.append(part(box(55.8, 67.5, 9, 21), 0, 15.5, 3.5, 'pyramidal'))
    # The second row of top-lit rooms behind the front range.
    p.append(part(box(9.5, ax - 5.5, 11, 20), 0, 12.0, 2.0, 'gabled'))
    p.append(part(box(ax + 5.5, 55.8, 11, 20), 0, 12.0, 2.0, 'gabled'))
    # The two side wings, tall brick walls with arched windows and glazed roofs, and the lower rooms on their court side.
    p.append(part(box(-1.3, 10.0, 21, 51.8), 0, 14.5, 2.0, 'gabled'))
    p.append(part(box(55.3, 67.5, 21, 52.1), 0, 14.5, 2.0, 'gabled'))
    p.append(part(box(10.0, 15.0, 20, 50.0), 0, 10.0))
    p.append(part(box(50.3, 55.3, 20, 50.0), 0, 10.0))
    # The Winter Garden: the glazed court between the wings, and on it the dome on its square latticed base.
    p.append(part(box(15.0, 50.3, 20, 50.0), 0, 13.0, 3.0, 'hipped'))
    dc = 36.0
    p.append(part(box(ax - 9, ax + 9, dc - 9, dc + 9), 10.0, 17.0))
    p.append(part(s.circle(ax, dc, 7.5), 17.0, 20.5))
    p.append(part(s.circle(ax, dc, 7.8), 20.5, 28.5, 8.0, 'dome'))
    p.append(part(s.circle(ax, dc, 1.8, 16), 28.5, 31.5))
    p.append(part(s.circle(ax, dc, 1.8, 16), 31.5, 33.0, 1.5, 'dome'))
    # Between the two buildings: the passage on the axis and the links at the outer corners, beside the open courts.
    p.append(part(box(29.6, 37.1, 50.0, 61.5), 0, 12.0))
    p.append(part(box(0.1, 8.6, 51.8, 61.5), 0, 12.0))
    p.append(part(box(57.6, 65.8, 52.1, 61.5), 0, 12.0))
    # Kampmann's building: four outer wings of top-lit galleries round two courts and a middle range on the axis.
    p.append(part(box(-11.7, 77.5, 61.5, 74.0), 0, 13.0, 1.5, 'gabled'))
    p.append(part(box(-11.7, 77.5, 104.0, 117.3), 0, 13.0, 1.5, 'gabled'))
    p.append(part(box(-11.7, 1.0, 74.0, 104.0), 0, 13.0, 1.5, 'gabled'))
    p.append(part(box(63.0, 77.5, 74.0, 104.0), 0, 13.0, 1.5, 'gabled'))
    p.append(part(box(22.0, 43.0, 74.0, 104.0), 0, 13.5, 2.0, 'gabled'))
    # Lower rooms round the northwest court (the court itself is open).
    p.append(part(box(1.0, 22.0, 74.0, 82.3), 0, 10.0))
    p.append(part(box(1.0, 22.0, 97.0, 104.0), 0, 10.0))
    p.append(part(box(1.0, 5.9, 82.3, 97.0), 0, 10.0))
    p.append(part(box(15.0, 22.0, 82.3, 97.0), 0, 10.0))
    # Henning Larsen's wing in the southeast court, with its roof terrace.
    p.append(part(box(45.0, 60.0, 77.0, 101.0), 0, 11.5))
    # The corner pavilions with their small copper domes.
    for a0, o0 in ((-11.7, 61.5), (68.5, 61.5), (-11.7, 108.3), (68.5, 108.3)):
        p.append(part(box(a0, a0 + 9, o0, o0 + 9), 0, 14.0))
        p.append(part(s.circle(a0 + 4.5, o0 + 4.5, 3.6, 24), 14.0, 18.0, 4.0, 'dome'))
    # The middle of the southwest front: the temple-like block, the stepped pyramid and the Athena on top.
    p.append(part(box(ax - 6.7, ax + 6.7, 103.0, 117.8), 0, 15.5))
    for half, z0, z1 in ((5.6, 15.5, 17.5), (4.4, 17.5, 19.5), (3.0, 19.5, 21.3), (1.6, 21.3, 22.5)):
        p.append(part(box(ax - half, ax + half, 110.4 - half, 110.4 + half), z0, z1))
    p.append(part(box(ax - 0.5, ax + 0.5, 109.9, 110.9), 22.5, 25.0))
    # Its mark: the entrance block before the dome, the arcades either side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Dantes Plads: the camera looks southwest at the front, the dome rising behind it.
    return {'o': OUTLINE, 'p': p, 'v': 221, 'g': mark}


# The block as OpenStreetMap outlines it (relation 1322262): the outer ring and the three open courts.
OUTLINE = [
    [[12.5721079, 55.6730799], [12.5722246, 55.6731546], [12.5730057, 55.6727666], [12.5728831, 55.6726881], [12.572909, 55.6726753], [12.5724831, 55.6724026], [12.572463, 55.6724126], [12.572404, 55.6723748], [12.5723642, 55.6723493], [12.5725033, 55.6722802], [12.572153, 55.6720559], [12.5720423, 55.671985], [12.5719156, 55.6719039], [12.5708492, 55.6724335], [12.5709803, 55.6725175], [12.5714373, 55.67281], [12.5715781, 55.6727401], [12.5716208, 55.6727675], [12.5716799, 55.6728053], [12.5716638, 55.6728133], [12.5720923, 55.6730876], [12.5721079, 55.6730799]],
    [[12.5712751, 55.6724666], [12.5713845, 55.6724127], [12.5715367, 55.6725108], [12.5714273, 55.6725648], [12.5712751, 55.6724666]],
    [[12.572021, 55.6725207], [12.5720983, 55.6725701], [12.5721434, 55.6725477], [12.5721856, 55.6725747], [12.5723676, 55.6724844], [12.5723465, 55.6724709], [12.5723654, 55.6724616], [12.5722669, 55.6723985], [12.572021, 55.6725207]],
    [[12.5716781, 55.6726878], [12.5717906, 55.6727598], [12.5719993, 55.6726561], [12.5719673, 55.6726356], [12.5720095, 55.6726146], [12.5719291, 55.6725631], [12.5716781, 55.6726878]],
]
