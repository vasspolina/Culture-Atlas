"""Cairo Opera House, Gezira Island (Nikken Sekkei, architect Koichiro Shikida; built by Kajima 1985-88, a gift of
Japan; opened 10 October 1988).

The building is a cluster of flat-roofed white blocks on a strict grid, with three domed volumes on one axis that runs
south-west from the forecourt: the entrance block with the small dome, the main hall with its shallow lens-shaped roof,
and the stage house, a square tower carrying the large dome on a stepped octagonal drum. Courts open into it on the
north-east (the arcaded forecourt with a glass skylight) and north-west (a garden court with crossed paths).

Sources. OpenStreetMap: relation 2844528, named for the opera house (Wikidata Q597617), a multipolygon whose outer ring
and two inner rings (the two courts) are taken here as they are mapped; they fit the aerial view. Esri World Imagery
(zoom 19) for every other position: the two domes, the lens roof, the blocks round them. Wikimedia Commons photographs:
"Cairo opera house.jpg" (from the forecourt, looking south-west: the arcade, the entrance block and its dome, the large
dome behind) and "Cairo Opera House, Al Hurriyah Park and the Nile river (14797782354).jpg" (from Cairo Tower, to the
north: the stage tower standing well above the main hall and the lower wings). Published: the large dome's top, 42.5 m
above the ground floor (the one height a source gives, a page about the building, not an official one). Estimated:
every other height, from the two photographs and the shadows in the aerial view; the domes' diameters (about 12 m and
18.5 m) are measured from the aerial view.

The pin (30.04258, 31.22407) sits on the main hall. `along` runs south-east, with the forecourt front, towards Tahrir
Street; `out` runs south-west, from the forecourt (out = -65) through the domes to the back of the stage (out = 73).
"""
import math


def draw(h):
    s = h.site(145.6)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    def octagon(a, o, r, base, top):
        p.append(part(s.ring([(a + r * math.cos(math.pi / 8 + i * math.pi / 4), o + r * math.sin(math.pi / 8 + i * math.pi / 4))
                              for i in range(8)]), base, top))

    # The forecourt: a low arcaded band on its north-east side, higher arcaded ranges to either side, an arcade
    # across its back in front of the entrance block. The court itself (along -17 to 2, out -60 to -41) is open.
    block(-23.0, 17.8, -65.0, -60.0, 7.0)
    block(-23.0, -17.0, -60.0, -41.0, 11.0)
    block(2.0, 17.8, -60.0, -41.0, 12.0)
    block(-17.0, 2.0, -44.0, -41.0, 8.0)

    # The entrance block and its small dome on a short octagonal drum.
    block(-17.0, 8.0, -41.0, -18.0, 20.0)
    block(-23.0, -17.0, -43.4, -17.0, 14.0)
    block(8.0, 17.8, -41.0, -17.0, 14.0)
    octagon(-4.5, -29.0, 7.6, 20.0, 22.0)
    p.append(part(s.circle(-4.5, -29.0, 6.2), 22.0, 27.5, 5.0, 'dome'))

    # The main hall: a block with the lens-shaped roof, curved on its two long sides, rising a little to its middle.
    block(-19.0, 11.0, -18.0, 17.0, 21.0)
    # The lens: straight ends 19 m wide, the long sides bowing out to 25.6 m at the middle.
    def half(t):
        return 9.5 + 3.3 * math.sin(math.pi * t / 12)
    lens = ([(-3.0 + half(t), -12.5 + 2.5 * t) for t in range(13)] +
            [(-3.0 - half(t), -12.5 + 2.5 * t) for t in range(12, -1, -1)])
    p.append(part(s.ring(lens), 21.0, 25.0, 3.0, 'dome'))

    # The stage house: the square tower, a stepped octagon, the drum and the large dome, to 42.5 m.
    block(-17.0, 11.0, 17.0, 41.0, 30.0)
    octagon(-0.5, 28.5, 13.5, 30.0, 33.0)
    octagon(-0.5, 28.5, 10.8, 33.0, 36.0)
    p.append(part(s.circle(-0.5, 28.5, 9.2), 36.0, 42.5, 6.5, 'dome'))

    # South-east wing, towards Tahrir Street: the white roof terrace beside the forecourt, the blocks beside the
    # main hall with a raised core, and the block beside the stage tower.
    block(17.8, 43.5, -42.5, -15.0, 10.0)
    block(11.0, 46.8, -15.0, 18.0, 14.0)
    block(17.0, 37.0, -5.0, 15.0, 18.0, 14.0)
    block(11.0, 46.8, 18.0, 37.2, 16.0)
    block(43.5, 46.8, -15.0, -7.2, 14.0)

    # Behind the stage: the backstage blocks to the south-west.
    block(-29.1, 36.7, 41.0, 63.1, 18.0)
    block(11.0, 36.7, 37.2, 41.0, 16.0)
    block(-29.1, -17.0, 37.2, 41.0, 14.0)
    block(-23.9, 29.7, 63.1, 69.6, 12.0)
    block(-9.2, 7.4, 69.6, 72.9, 6.0)

    # North-west: the low range beside the main hall and stage, the garden court's thin arcaded sides (the court
    # itself, along -50 to -24, out -41 to -14, is open), and the lower blocks south-west of the court.
    block(-29.1, -19.0, -14.2, 37.2, 13.0)
    block(-23.6, -19.0, -43.4, -14.2, 13.0)
    block(-52.6, -23.6, -43.4, -41.3, 6.0)
    block(-52.6, -50.4, -41.3, -14.2, 6.0)
    block(-52.6, -29.1, -14.2, 18.2, 10.0)
    block(-42.5, -29.1, 18.2, 37.2, 10.0)

    # The ground the building covers: OpenStreetMap's outer ring, with the two courts left open.
    o = [s.ring([(36.7, 37.2), (36.7, 63.1), (29.8, 63.1), (29.7, 69.7), (7.4, 69.7), (7.4, 72.8), (-9.2, 72.9),
                 (-9.2, 69.6), (-23.9, 69.6), (-23.9, 55.8), (-29.1, 55.7), (-29.1, 37.3), (-42.5, 37.2), (-42.4, 18.2),
                 (-52.6, 18.2), (-52.6, -43.4), (-23.0, -43.4), (-22.9, -64.9), (17.8, -64.9), (17.9, -42.5),
                 (43.5, -42.6), (43.5, -7.2), (46.8, -7.2), (46.8, 37.1)]),
         s.ring([(2.3, -59.4), (-16.2, -60.2), (-17.1, -40.7), (1.5, -39.8)]),
         s.ring([(-50.4, -14.5), (-50.1, -41.3), (-23.6, -41.0), (-24.0, -14.2)])]

    # Its mark: the view from the forecourt, the large dome on its tower behind the small dome, the arcade in front.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '....###....',
            '...#####...',
            '.#########.',
            '.#########.',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen as in the photograph from the forecourt: the camera looks south-west along the axis of domes.
    return {'o': o, 'p': p, 'v': 235.6, 'g': mark}
