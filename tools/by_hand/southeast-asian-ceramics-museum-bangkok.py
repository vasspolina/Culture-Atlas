"""Southeast Asian Ceramics Museum, Bangkok University, Rangsit campus (Architects 49, completed 2004): a museum half sunk under stepped lawns.

From the architects' photographs and text (a49.co.th/Projects/view/218), visitors' photographs on Flickr, and Esri World Imagery
at two dates. Published there: one storey, sunk 2.8 m below the ground, 1,740 m2, a lawn roof, and an amphitheatre outside. OpenStreetMap does
not map it: the plan is measured from the aerial pictures, to about 1.5 m, and its north and east edges are partly hidden by trees.
Drawn: only what stands above the ground. The lawn roof goes up in four steps from north to south, with a strip of windows under
each edge; it swells into a wave beside the library; curved concrete light scoops and an entrance box stand on it; a beam-like deck crosses at
the south over the sunken court, which is left open. All heights above the ground are estimates from the photographs (roof 0.9 to
3.4 m). Not drawn: the library (way 587325388) to the west, the amphitheatre, and the three-storey annex, which was not identified.
Along runs east, out runs south.
"""


def draw(h):
    s = h.site(90, 14.0398, 100.6083)
    P = h.part
    p = [P(s.box(-8, 27, -23, -13), 0, .9),
         P(s.box(-10, 28, -13, -8), 0, 1.5),
         P(s.box(-10, 28, -8, -2.5), 0, 2.1),
         P(s.box(-10, 28, -2.5, 3), 0, 2.7),
         P(s.box(5, 28, 3, 13), 0, 2.2)]
    # the roof's wave beside the library, in two strips
    for o0, o1, z in ((-8, -2.8, 2.1), (-2.5, 3, 2.7)):
        for i, d in enumerate((.7, .55, .35, .15)):
            p.append(P(s.box(-10 + i * 2.2, -10 + (i + 1) * 2.2, o0, o1), z, z + d))
    # light scoops: curved concrete hoods
    for o0, o1, z in ((-11.5, -7.4, 1.5), (5.0, 12.8, 2.2)):
        for i, d in enumerate((1.3, 1.15, .8, .35)):
            p.append(P(s.box(16 + i * 1.1, 16 + (i + 1) * 1.1, o0, o1), z, z + d))
    # entrance box on the north side: walls round a glass roof
    p += [P(s.box(15, 20, -25, -24.6), 0, 2.0), P(s.box(15, 15.4, -25, -20), 0, 2.0), P(s.box(19.6, 20, -25, -20), 0, 2.0),
          P(s.box(15.4, 19.6, -24.6, -20), 0, 1.5)]
    # deck along the south side
    p.append(P(s.box(-10, 16, 13, 19), 0, 1.2))
    p.append(P(s.box(-10, 16, 18.2, 19), 1.2, 1.7))
    o = s.ring([(-10, -13), (-8, -13), (-8, -23), (15, -23), (15, -25), (20, -25), (20, -23), (27, -23), (27, -13), (28, -13), (28, 13), (16, 13), (16, 19), (-10, 19), (-10, 13), (5, 13), (5, 3), (-10, 3)])
    return {'o': [o], 'p': p, 'v': 200, 'g': [
        '.......##..',
        '##....#..#.',
        '#.####...##',
        '#.........#',
        '###########',
        '.#.#.#.#.#.',
        '###########']}
