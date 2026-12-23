"""Compton Verney House, Kineton, Warwickshire (built c.1714 for Richard Verney; the west range is attributed to
Vanbrugh; remodelled by Robert Adam c.1762-1769, who rebuilt the north and south wings and added the east portico;
turned into a gallery by Stanton Williams, opened 2004).

The house is a U open to the east, towards the lake. The west range is the base. Two wings run east from it and end
in pedimented gables. Adam's portico of four giant columns stands in the recessed east front between them. The west
front has a balustraded attic over its middle bays. The south front shows three pediments. North of the north wing a
lower, plainer block stands (the later service and gallery addition, seen in photographs from across the lake).

Sources: OpenStreetMap way 210216867 "Compton Verney House" (outline, no heights), which is the outline used here.
Wikipedia "Compton Verney House" (plan history: U shape, portico on the east front, lake to the east). Photographs
seen: Wikimedia Commons "Compton Verney House - south-east facade" (the south front, two storeys, three pediments,
dormers), "Compton Verney 1 (7622649778)" (the east front from across the lake: two wing gables, recessed portico,
lower block to the north), "Compton Verney House 1" (west front with the balustraded attic, and the south front).
Published: nothing beyond the plan. Estimated from the photographs (two tall storeys of about 6 m each): walls 13 m,
roofs about 4 m above them, attic 3.5 m, portico about 12 m to its cornice, the north block about 9 m.

Frame: h.site(325) at the pin: `along` runs north-north-west along the west range (the outline's axis), `out` runs
east-north-east, towards the lake and the open side of the U; in metres.
"""


def draw(h):
    s = h.site(325)
    P = h.part
    o = [s.ring([(-23.5, 15.7), (-23.4, -24.6), (32.6, -24.3), (32.5, -1.1), (27.9, -1.1), (27.8, 8.2),
                 (18.6, 8.2), (18.6, 18.6), (9.3, 18.5), (9.3, 11.0), (9.4, -5.0), (-14.1, -5.1),
                 (-14.2, 15.8)])]
    p = [
        # west range, the base of the U (roof runs along it)
        P(s.box(-23.5, 18.6, -24.6, -5.0), 0, 17, 4, 'hipped'),
        # balustraded attic over the middle of the west front
        P(s.box(-12.5, 7.7, -24.6, -15.5), 13, 16.5),
        # south wing, pediment gable to the east
        P(s.box(-23.5, -14.1, -5.0, 15.8), 0, 16.5, 3.5, 'gabled'),
        # north wing
        P(s.box(9.3, 18.6, -5.0, 18.6), 0, 16.5, 3.5, 'gabled'),
        # lower block north of the house
        P(s.box(18.6, 32.6, -24.6, -1.1), 0, 9),
        P(s.box(18.6, 27.9, -1.1, 8.2), 0, 8),
        # portico: entablature on four giant columns, in the recessed east front
        P(s.box(-9.4, 4.6, -5.0, 1.0), 11, 13.5),
    ]
    for a in (-8.4, -4.2, -0.4, 3.6):
        p.append(P(s.circle(a, 0.0, 0.6, 12), 0, 11))
    g = [
        "...........",
        ".#.......#.",
        "###.....###",
        "###.###.###",
        "###.#.#.###",
        "###.#.#.###",
        "###.#.#.###",
        "###########",
    ]
    return {'o': o, 'p': p, 'v': 235, 'g': g}
