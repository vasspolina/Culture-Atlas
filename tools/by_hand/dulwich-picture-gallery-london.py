"""Dulwich Picture Gallery, Gallery Road, London SE21: Sir John Soane, built 1811-17, the first purpose-built public
picture gallery in England; bomb-damaged in 1944 and rebuilt to Soane's design by 1953. Grade I listed. A long,
single-storey brick range of top-lit galleries running roughly north-south: a spine of rooms under glass lanterns
(barrel lanterns over the long rooms, round lights over the square ones), wider end blocks at north and south, and on
the west front, facing the lawn and Gallery Road, the mausoleum of Desenfans and Bourgeois, a brick cube with a porch
and a tall lantern stage carrying urns and sarcophagi. The former almshouse ranges along the west front sit lower than
the gallery behind them. Rick Mather's brick extension of 2000 (cloister and café, to the north-east) is a separate
OpenStreetMap building and is not drawn here.

Sources: OpenStreetMap way 4961350 "Dulwich Picture Gallery" (wikidata Q1241163), whose outline matches the roofs on
the Esri World Imagery aerial to about a metre; every footprint corner is taken from it. The aerial gives the roof
plan: three rows of lanterns down the spine, a round light at the middle and at each end, three lit rooms across
each end block, the mausoleum's lantern west of the middle. Photographs seen: Wikimedia Commons "View of Dulwich
Picture Gallery from Gallery Road" (geograph 3311738, the west front with the mausoleum) and "Dulwich Picture Gallery,
Dulwich Village, SE21" (the Mather extension, with the gallery's lanterns behind). Published: the plan dimensions via
the mapped outline (about 48 by 24 m, mausoleum projecting about 7 m). Estimated from the photographs: every height
(end blocks and central galleries 8.5 m, the lower west and east ranges 6.5 m, lanterns to 11 m, the mausoleum cube
7.5 m, its lantern stage to 11.5 m and its urn to 13.5 m).

Frame: h.site(5.4) at the pin: `along` runs north along the gallery's axis (bearing 5.4), `out` runs east, in metres.
The pin lies on the middle of the gallery.
"""

# OpenStreetMap way 4961350 as (along, out), in its order.
V = [(-1.9, -9.9), (-16.1, -9.8), (-16.1, -14.0), (-23.5, -14.0), (-23.5, 10.1), (-14.7, 10.1), (-14.7, 8.1),
     (-3.9, 8.1), (-3.8, 12.8), (-0.7, 12.8), (-0.8, 15.3), (2.6, 15.3), (2.6, 12.7), (4.9, 12.8), (5.0, 7.9),
     (15.8, 7.8), (15.8, 10.4), (24.2, 10.4), (24.2, -13.6), (17.4, -13.7), (17.4, -9.5), (3.6, -9.5), (3.6, -11.9),
     (4.5, -11.9), (4.5, -15.2), (2.1, -15.2), (2.1, -17.2), (-0.8, -17.2), (-0.7, -15.3), (-2.9, -15.3),
     (-2.8, -11.7), (-1.9, -11.7)]


def draw(h):
    s = h.site(5.4)
    part, box = h.part, s.box
    p = []
    W, E = -9.7, 8.0          # the spine's outer walls
    CW, CE = -4.5, 2.6        # the taller central galleries between the lower side ranges

    # End blocks, south and north, the full width of the building.
    p.append(part(box(-23.5, -16.1, -14.0, 10.1), 0, 8.5))
    p.append(part(box(-16.1, -14.7, E, 10.1), 0, 8.5))
    p.append(part(box(17.4, 24.2, -13.65, 10.4), 0, 8.5))
    p.append(part(box(15.8, 17.4, E, 10.4), 0, 8.5))
    # The spine: central galleries and the lower ranges either side (the former almshouses on the west).
    p.append(part(box(-16.1, 17.4, CW, CE), 0, 8.5))
    p.append(part(box(-16.1, 17.4, W, CW), 0, 6.5))
    p.append(part(box(-16.1, 17.4, CE, E), 0, 6.5))
    # The small east projection with its porch.
    p.append(part(box(-3.9, 4.9, E, 12.8), 0, 6.0))
    p.append(part(box(-0.8, 2.6, 12.8, 15.3), 0, 4.5))

    # Lanterns down the spine: barrel lights over the long rooms, round lights over the square ones.
    for a0, a1 in ((-14.7, -3.5), (5.5, 16.5)):
        p.append(part(box(a0, a1, -3.2, 1.9), 8.5, 11.0, 2.0, 'round'))
        p.append(part(box(a0, a1, -8.4, -5.0), 6.5, 8.3, 1.4, 'hipped'))
        p.append(part(box(a0, a1, 3.2, 6.8), 6.5, 8.3, 1.4, 'hipped'))
    for a in (0.8, -19.8, 20.8):
        p.append(part(s.circle(a, -0.65, 2.4, 16), 8.5, 9.3))
        p.append(part(s.circle(a, -0.65, 2.3, 16), 9.3, 10.8, 1.5, 'dome'))
    # The side rooms of the end blocks, each under a hipped glass lantern.
    for a0, a1 in ((-22.5, -17.0), (18.3, 23.3)):
        p.append(part(box(a0, a1, -12.5, -4.5), 8.5, 10.3, 1.6, 'hipped'))
        p.append(part(box(a0, a1, 3.2, 9.0), 8.5, 10.3, 1.6, 'hipped'))

    # The mausoleum on the west front: cube, porch, lantern stage, cap and urn.
    p.append(part(box(-2.9, 4.5, -15.25, -9.5), 0, 7.5))
    p.append(part(box(-0.8, 2.1, -17.2, -15.25), 0, 5.0))
    p.append(part(box(-1.0, 2.6, -14.2, -10.6), 7.5, 10.8))
    p.append(part(box(-1.4, 3.0, -14.6, -10.2), 10.8, 11.5))
    p.append(part(s.circle(0.8, -12.4, 0.8, 12), 11.5, 13.5, 1.0, 'dome'))

    o = [s.ring(V)]
    # Its mark: the long low west front with the mausoleum's lantern rising in the middle.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '##..###..##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The west front with the mausoleum faces the lawn: the camera looks east across it.
    return {'o': o, 'p': p, 'v': 95, 'g': mark}
