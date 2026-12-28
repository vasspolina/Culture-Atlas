"""Brighton Museum & Art Gallery: the eastern part of the Royal Pavilion's former stables group,
remodelled in the early 1870s as the town's museum, library and picture gallery (the museum's own page on its roof).

Pale brick in the Pavilion's Indian manner. A long block on Church Street with three hipped roofs; three parallel roofs
running back from it, the middle one a top-lit gallery; and a block on the Pavilion garden with eight-sided corner
shafts rising past the parapet and a columned porch, today's entrance. The two onion domes on Church Street and the great
dome behind belong to the Brighton Dome concert hall next door and are not drawn.

Measured: the outline (OpenStreetMap way 104520966) and all roof levels (Environment Agency 1 m lidar, from before the
new roof, moved 2 m east to fit the outline), above the pavement of the garden and Church Street. Estimated from two
photographs: cornices and parapets, the shafts (their stone finials are left out) and the porch.
Seen: the garden front from the south-east; Church Street from the north-east in an old postcard; the rest from above.

`along` runs with Church Street away from the Dome (bearing 112), `out` towards the garden.
"""

def draw(h):
    s = h.site(112, 50.8237, -.138041)
    part, box = h.part, s.box
    p = []

    def roof(a0, a1, o0, o1, base, top, rise, shape):
        p.append([[box(a0, a1, o0, o1)], base, top, rise, shape, None, 0])

    def parapet(a0, a1, o0, o1, base, top):
        p.append([[box(a0, a1, o0, o1), box(a0 + .4, a1 - .4, o0 + .4, o1 - .4)], base, top, 0, '', None, 0])

    def shaft(a, o, r, top, cap):
        p.append(part(s.circle(a, o, r, 8), 0, top))
        p.append(part(s.circle(a, o, r * 1.7, 8), top, top + cap))

    # Church Street: the block, its cornice and parapet, three hipped roofs.
    p.append(part(box(2, 36.4, -4, 6), 0, 11.8))
    p.append(part(box(2, 36.7, -4.3, 6), 11.2, 11.8))
    parapet(2, 36.4, -4, 6, 11.8, 12.7)
    for a0, a1 in ((2.8, 13.6), (13.6, 24.6), (24.6, 35.6)):
        roof(a0, a1, -3.2, 6, 11.8, 14.7, 2.9, 'hipped')
    p.append(part(box(29.7, 36.4, 6, 14.7), 0, 11))
    p.append(part(box(36.4, 43.2, 1.5, 7), 0, 8.6))
    p.append(part(box(36.4, 42.9, 7, 11), 0, 7.1))
    p.append(part(box(36.4, 43.2, -4, 1.5), 0, 2.9))
    # The ranges running back: a low western one with a small ridge, the gallery, the eastern range.
    p.append(part(s.ring([(4.6, 6), (14.6, 6), (14.6, 43.5), (7.1, 43.5), (7.8, 33.7), (4.2, 30.9)]), 0, 10.2))
    roof(7.6, 12.4, 7, 38, 10.2, 12, 1.4, 'gabled')
    roof(14.6, 21.4, 7, 39.8, 0, 13.9, 2.5, 'hipped')
    p.append(part(box(21, 29.5, 6, 43.5), 0, 10.2))
    roof(22.6, 29.5, 11, 41, 10.2, 12.9, 1.8, 'gabled')
    p.append(part(box(14.6, 22, 39, 43.5), 0, 10.2))
    # The garden block.
    p.append(part(box(6.8, 29.1, 43.3, 51.9), 0, 10.2))
    p.append(part(box(6.6, 29.4, 43.1, 52.2), 9.7, 10.2))
    parapet(6.8, 29.1, 43.3, 51.9, 10.2, 11.2)
    roof(7.4, 28.5, 43.8, 51.3, 10.2, 13.2, 3, 'hipped')
    # The porch: slab and parapet on eight-sided columns.
    p.append(part(box(29.1, 33.4, 43.1, 51.4), 4.3, 4.9))
    parapet(29.1, 33.2, 43.3, 51.2, 4.9, 5.7)
    for o in (43.8, 46.1, 48.4, 50.7):
        p.append(part(s.circle(32.7, o, .33, 8), 0, 4.3))
    p.append(part(s.circle(30.5, 50.7, .33, 8), 0, 4.3))
    # The shafts: the garden front, then Church Street with its taller corner.
    for a in (9.6, 12.9, 20.4, 23.7):
        shaft(a, 52, .5, 12.1, .6)
    for o in (52, 43.3):
        shaft(29.2, o, .6, 12.4, .8)
    shaft(36.4, -4, .7, 14.5, .9)
    for a in (32.3, 29.2, 25, 21.2, 14.7, 11.3):
        p.append(part(s.circle(a, -4.1, .5, 8), 0, 13.4))

    outline = s.ring([(2, -4), (43.2, -4), (42.9, 11), (36.4, 11), (36.4, 14.7), (29.6, 14.7), (29.4, 43.1), (33.4, 43.1),
                      (33.4, 51.4), (29.1, 51.4), (29.1, 52), (6.6, 51.9), (7.8, 33.7), (4.2, 30.9), (4.6, 10), (2, 10)])
    # The garden front: shafts past the parapet, the tall arched window, the porch at the corner.
    mark = ['#...#..#..#',
            '#...#..#..#',
            '###########',
            '#.###.#####',
            '#.##...#.##',
            '#.##...#.##',
            '#.##...####',
            '#.##...#.##',
            '#.##...#.##',
            '###########']
    # From the Pavilion garden.
    return {'o': [outline], 'p': p, 'v': 330, 'g': mark}
