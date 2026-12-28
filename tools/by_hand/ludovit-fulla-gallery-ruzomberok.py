"""The Ludovit Fulla Gallery, Ruzomberok, a branch of the Slovak National Gallery: a long closed box of galleries that
stands on a low stone-clad ground floor and juts about 15 m over the entrance terrace, with a relief by Fulla across its
end wall (left out here, as are the windows). Closed since 2022 for repair; drawn as it stood.

Measured: the outline (OpenStreetMap; the box's from the Slovak state building set in EUBUCCO, checked on Esri's aerial
picture) and the height of the box, 13.3 m (the same state set). Three photographs of the front (visitliptov.sk,
muzeum.sk, blog.relaxos.sk) solved together with the mapped plan give 13.0 m for that height without being told it, the
underside at 6.3 and the top of the ground floor at 4.6, all +-0.9; they are raised here by the difference.
Estimated: the terrace and its steps, the depth of the glazed storey between the two volumes, its two posts.

`along` runs with the front, west to east; `out` runs from the street in front (north) to the back. Heights are from the
pavement in front.
"""


def draw(h):
    s = h.site(102.5, 49.081346, 19.297139)
    part, b = h.part, s.box
    p = [
        # The ground floor, wider than the box to both sides, and the entrance terrace with its steps.
        part(b(-7.5, 17.3, 2.1, 22.2), 0, 4.8),
        part(b(-4.6, 7.4, -8.0, 2.1), 0, 1.0),
        part(b(-4.6, 7.4, -9.2, -8.0), 0, 0.75),
        part(b(-4.6, 7.4, -10.4, -9.2), 0, 0.5),
        part(b(-4.6, 7.4, -11.6, -10.4), 0, 0.25),
        # The glazed storey set back between the two, and the posts at the edges of the box.
        part(b(-1.8, 5.5, 3.2, 21.0), 4.8, 6.6),
        part(b(-3.9, -3.3, 2.7, 3.3), 4.8, 6.6),
        part(b(6.3, 6.9, 2.7, 3.3), 4.8, 6.6),
        # The box.
        part(b(-4.1, 7.0, -13.0, 23.2), 6.6, 13.3),
    ]
    o = s.ring([(-4.1, -13.0), (7.0, -13.0), (7.0, 2.1), (17.3, 2.1), (17.3, 22.2), (7.0, 22.2), (7.0, 23.2), (-4.1, 23.2),
                (-4.1, 22.2), (-7.5, 22.2), (-7.5, 2.1), (-4.1, 2.1)])
    # From the street: the box over the low wall, open air under its near end.
    mark = ['...........',
            '....#######',
            '..#########',
            '###########',
            '###########',
            '###########',
            '#####......',
            '..#.#......',
            '########...',
            '########...',
            '########.##']
    return {'o': [o], 'p': p, 'v': 222, 'g': mark}
