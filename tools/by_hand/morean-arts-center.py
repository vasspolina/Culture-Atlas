"""Morean Arts Center, St. Petersburg, Florida: the red building on the north side of Central Avenue's 700 block, the
arts centre's home since the early 1990s: a three-storey block with a red screen wall rising above its roof, a glazed
round bay, a tall concrete fin with a glass box hung on it, and a one-storey wing to the east behind a front that
slopes down from the block.

The plan is OpenStreetMap's outline (the way named for the centre, its three-storey and one-storey parts), placed on
the Esri aerial picture, on which the bay and the fin show at the pavement. No heights are published. Heights are
counted from photographs of the front (the centre's own site, St. Pete Rising, Alamy, Yelp): three storeys with a
shop-height ground floor give 11 m to the roof, the screen wall about 13.5 m, the fin about 16.5 m, the east wing
one storey, 5 m; the glass box on the fin and the slope of the east front are scaled from the same pictures.
A larger building is planned for this block, with work expected to begin in 2027.
`along` runs east with the front (bearing 90), `out` runs south, to Central Avenue.
"""


def draw(h):
    s = h.site(90, 27.77146, -82.6442)
    part, box = h.part, s.box
    p = [
        # The three-storey block and the one-storey wing.
        part(box(-19.1, -0.6, -16.1, 18.0), 0, 11.0),
        part(box(-0.6, 19.2, -16.1, 18.0), 0, 5.0),
        # The red screen wall above the block's front, and the front sloping down over the wing.
        part(box(-19.1, -17.0, 17.5, 18.0), 11.0, 12.5),
        part(box(-17.0, -0.6, 17.5, 18.0), 11.0, 13.5),
        s.slope(((19.2, 17.5), (19.2, 18.0)), ((-0.6, 17.5), (-0.6, 18.0)), 6.0, 12.0),
        # The glazed round bay, the fin and the glass box hung on it.
        part(s.arc(-10.6, 18.0, 0, 3.3, 0, 180, 12), 0, 11.5),
        part(box(-7.3, -6.7, 17.0, 21.5), 0, 16.5),
        part(box(-6.7, -4.3, 18.0, 21.0), 8.5, 14.5),
    ]
    outline = s.ring([(-19.1, -16.1), (19.2, -16.1), (19.2, 18.0), (-4.3, 18.0), (-4.3, 21.0), (-6.7, 21.0), (-6.7, 21.5), (-7.3, 21.5),
                      (-8.0, 20.2), (-10.6, 21.3), (-13.2, 20.2), (-13.9, 18.0), (-19.1, 18.0)])
    # The screen wall with its slot, the round bay, the fin, the front sloping down to the right.
    mark = ['......#....',
            '......#....',
            '.######....',
            '#.....##...',
            '#######.#..',
            '#.#.#####..',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 0, 'g': mark}
