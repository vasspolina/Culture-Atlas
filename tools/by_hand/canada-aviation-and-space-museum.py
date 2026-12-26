"""Canada Aviation and Space Museum, Ottawa: the triangular exhibition hall of 1988 beside the runway of Rockcliffe
airport, the glazed entrance on its south-west side, and across the taxiway the Reserve Hangar opened in 2005
(Provencher Roy, with Architecture49; dates and names from Wikipedia and the two practices' own pages).

Both plans are OpenStreetMap's outlines (City of Ottawa data). No height is published: the hall's 15 m was scaled from
its north side on a photograph taken across the runway (wall about 168 m long), the hangar's 17 m from the architects' photograph of its long east side
(about 133 m long). The deep roof standing out over lower walls, the open corners under it, the row of low annexes on the
north and the hangar's curved roof with its glazed, leaning south end were set by eye from an aerial view of 2005 and
ground views on Wikimedia Commons and photographs, plan and model on provencherroy.ca. The heights of the entrance block
and theatre are estimates. The older sheds to the west are left out.
Points are written (east, north) in metres from the anchor.
"""


def draw(h):
    s = h.site(0, 45.4577, -75.6429)
    part = h.part
    r = lambda pts: s.ring([(n, e) for e, n in pts])
    def slope(ring, base, top, roof, down):
        return [[ring], base, top, roof, 'skillion', down, 0]
    hall = [(-82.6, 36.3), (-135.0, 186.9), (25.9, 234.0)]
    p = [
        # The hall: walls set back under a deep flat roof, the two sharp corners left open beneath it.
        part(r([(-86.0, 67.0), (-127.0, 184.0), (-3.0, 220.5)]), 0, 9.0),
        part(r(hall), 9.0, 15.0),
        # The walls that close the open corners, down to the ground along the taxiway.
        part(r([(-82.6, 36.3), (-84.0, 40.3), (-1.2, 191.0), (25.9, 234.0)]), 0, 9.0),
        # Low offices and workshops along the runway side.
        part(r([(-135.0, 186.9), (-138.3, 197.7), (-53.2, 227.1), (-49.0, 212.1)]), 0, 5.5),
        # The south-west side: a lower wing, the theatre, the glazed entrance under its flat roof, the porch.
        part(r([(-113.5, 96.4), (-109.8, 103.2), (-128.6, 167.2), (-102.0, 92.0)]), 0, 7.0),
        part(r([(-142.2, 98.7), (-151.2, 82.0), (-129.4, 70.4), (-120.1, 86.9)]), 0, 8.0),
        part(r([(-157.3, 85.3), (-151.2, 82.0), (-142.2, 98.7), (-120.1, 86.9), (-113.5, 96.4), (-144.1, 113.9)]), 0, 5.5),
        part(r([(-129.4, 70.4), (-132.0, 62.3), (-109.9, 68.9), (-99.5, 85.0), (-106.0, 101.0), (-113.5, 96.4)]), 0, 9.6),
        part(r([(-130.6, 71.0), (-133.8, 60.6), (-108.6, 68.0), (-98.5, 84.0), (-105.0, 101.0), (-113.5, 97.5)]), 9.6, 10.3),
        part(r([(-109.9, 68.9), (-109.6, 66.8), (-101.1, 68.7), (-99.8, 64.2), (-88.4, 67.0), (-96.0, 90.0), (-99.5, 85.0)]), 3.6, 5.6),
        part(r([(-101.1, 68.7), (-99.8, 64.2), (-88.4, 67.0), (-90.0, 71.5)]), 0, 3.6),
        # The Reserve Hangar: its south end leans out as it rises, under a roof that curves along its length.
        part(r([(11.2, 80.4), (62.0, 53.1), (7.0, -47.5), (-48.9, -29.1), (-14.4, 33.7)]), 0, 5.0),
        part(r([(11.2, 80.4), (63.0, 52.5), (4.8, -53.8), (-47.0, -28.0), (-14.4, 33.7)]), 5.0, 10.0),
        part(r([(11.2, 80.4), (64.0, 52.0), (2.4, -60.5), (-45.0, -25.0), (-14.4, 33.7)]), 10.0, 14.0),
        slope(r([(11.2, 80.4), (64.0, 52.0), (43.5, 14.5), (-8.4, 44.7)]), 14.0, 17.0, 2.2, 28.7),
        part(r([(-8.4, 44.7), (43.5, 14.5), (22.0, -24.8), (-26.0, 12.6)]), 14.0, 17.0),
        slope(r([(-26.0, 12.6), (22.0, -24.8), (0.2, -64.7), (-44.0, -23.0)]), 14.0, 17.0, 2.0, 208.7),
    ]
    outline = r([(25.9, 233.9), (-82.6, 36.3), (-88.4, 56.6), (-91.4, 66.9), (-99.8, 64.2), (-101.1, 68.7), (-109.6, 66.8), (-109.9, 68.9),
                 (-132.0, 62.3), (-129.4, 70.4), (-157.3, 85.3), (-144.1, 113.9), (-113.5, 96.4), (-109.8, 103.2), (-135.0, 186.9),
                 (-138.3, 197.7), (-53.2, 227.1), (-50.4, 212.1)])
    hangar = r([(11.2, 80.4), (64.0, 52.0), (0.2, -64.7), (-48.9, -29.1), (-14.4, 33.7)])
    # The entrance side: the glazed block, and the roof rising to its open corner.
    mark = ['.........##',
            '......#####',
            '...########',
            '######...##',
            '#.#.#....##',
            '#########.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline, hangar], 'p': p, 'v': 50, 'g': mark}
