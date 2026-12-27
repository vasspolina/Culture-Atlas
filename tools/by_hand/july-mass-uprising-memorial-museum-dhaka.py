"""July Mass Uprising Memorial Museum, Ganabhaban, Sher-e-Bangla Nagar, Dhaka: the former prime minister's residence.

A two-storey brick house of flat-roofed blocks set corner to corner: a long south range, a north-west block, a
north-east wing with an arcade of wide arches, and an eight-sided hall between them. On the west, facing the oval lawn,
a tall blank front carries the museum's name over a low porch.

Measured: the plan of every block, off an Esri satellite image, laid on OpenStreetMap's outline (way 867638565).
Estimated: the heights, from the museum's own photograph of the west front, scaled on the mapped width of its blocks,
and an AFP aerial photograph of 2025 from the north-west. The arches are drawn as square openings, their number
read off that aerial; the south and east sides were seen only from above. The mosque, sheds and lawn are left out.

`along` runs with the long range, roughly east; `out` runs south, from a point near the middle of the house.
"""

def draw(h):
    s = h.site(80, 23.765153, 90.37374)
    p = []

    def block(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def rim(a0, a1, o0, o1, z):
        """A parapet round a roof."""
        for b in ((a0, a1, o0, o0 + .4), (a0, a1, o1 - .4, o1), (a0, a0 + .4, o0 + .4, o1 - .4), (a1 - .4, a1, o0 + .4, o1 - .4)):
            p.append(h.part(s.box(*b), z, z + .8))

    # the south range; its west end is the tall front with the name
    block(-35, 19.6, -3.6, 10.5, 9)
    block(-25.3, -6, -6, -3.6, 9)
    rim(-35, 19.6, -3.6, 10.5, 9)
    # the porch in front of it
    block(-43, -35, 1.2, 10.7, 5.6, 4.2)
    for o in (1.2, 9.9):
        block(-43, -35, o, o + .8, 4.2)
    # the lower block beside it, and the north-west block
    block(-35, -25.4, -19.8, -5.8, 8)
    block(-25.4, -4.8, -25.8, -10.6, 9.2)
    rim(-25.4, -4.8, -25.8, -10.6, 9.2)
    block(-25.4, -4.8, -10.6, -6, 7.4)
    # the eight-sided hall and its links
    p.append(h.part(s.circle(4.8, -15.9, 7, 8), 0, 9.4))
    block(1.3, 9, -28, -21.5, 8.6)
    block(1, 8.6, -9.6, -3.6, 8.4)
    block(-4.8, -1, -18.5, -12, 7.6)
    block(-4.8, 1, -7.5, -3.6, 6.4)
    # the north porch
    block(1.4, 13, -36, -28, 5, 4.2)
    for a in (1.4, 12.3):
        for o in (-36, -29):
            block(a, a + .7, o, o + .7, 4.2)
    # the north-east wing, its arcade to the north
    block(14, 46.8, -24.8, -13.5, 9.2)
    block(14, 46.8, -27, -24.8, 9.2, 7)
    for i in range(6):
        a = 14 + i * 6.32
        block(a, a + 1.2, -27, -24.8, 7)
    rim(14, 46.8, -27, -13.5, 9.2)
    block(16.2, 20.2, -13.5, -3.6, 8.4)
    block(10.5, 14, -19, -14, 7.6)
    foot = s.ring([(-43, 10.7), (-43, 1.2), (-35, 1.2), (-35, -19.8), (-25.4, -19.8), (-25.4, -25.8), (-4.8, -25.8), (-4.8, -18.5), (1.3, -21.5),
                   (1.4, -36), (13, -36), (13, -27), (46.8, -27), (46.8, -13.5), (20.2, -13.5), (19.6, 10.5), (-35, 10.7)])
    return {'o': [foot], 'p': p, 'v': 105, 'g': [
        '.....######',
        '.##########',
        '.##########',
        '###########',
        '###########',
        '#####......',
        '#####.####.',
        '#..##.####.',
        '#..##.####.']}
