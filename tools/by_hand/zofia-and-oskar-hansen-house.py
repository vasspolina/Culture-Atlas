"""Zofia and Oskar Hansen House, Mlekicie 4, Szumin, on the Bug River: the Hansens' own wooden summer house, begun in
1968 (iconichouses.org gives 1968 to 1970) and added to by them for decades, a branch of the Museum of Modern Art in
Warsaw since 2017.

Sources: OpenStreetMap way 608316394, named Dom Hansenów, tagged museum, Mlekicie 4, operator the Museum of Modern
Art in Warsaw. Its outline is a small square about 7 by 7 m set square to bearing 339, on the lane's north side.
Esri World Imagery (z19), laid over it with the neighbours' outlines (which fit their roofs), shows the grey roof
running on from that square about 7 m further north-north-west under the trees; the square covers only its southern
end. Photographs seen: Simone De Iacobis's 2013 set on centrala.net.pl (the south gable from the path, the long
roof side from the garden with its skylights and a ladder, the north gable with its glazed top and brick and
concrete lower walls, the low flat-roofed wooden annexes beside the yard) and a view on tlmagazine.com. They show one
tall steep gable roof of grey shingles over a wooden hall, the gable end glazed in a band across its middle, standing
on concrete walls and wooden posts, with a low roof skirt on one long side, a lower gabled part at the north end and
low flat-roofed annexes beside it.

Published: no sizes or heights. Estimated: the hall 6.5 m wide (from the gable photograph, against the 2.3 m posts)
and about 12 m long, eaves at 2.8 m, ridge 8.0 m; the skirt falling from 3.0 to 1.8 m; the north part's ridge 5.5 m
over 2.6 m walls; the annex 2.6 m. The length, the north part and the side the skirt is on are read from a blurred
aerial view and the photographs and are the least sure. The garden (open ground in the aerial) is to the west, so
the skirt is put there.

`s` is a frame at the mapped square's middle, bearing 339: `along` runs north-north-west with the ridge, from the
south gable (along -4.5) to the north part (along 11.5); `out` runs east-north-east, the garden at out < 0.
"""


def draw(h):
    s = h.site(339, 52.604537, 21.634594)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', fall=None):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = fall
        p.append(q)

    box(-4.5, 7.5, -3.2, 3.3, 0, 8.0, 5.2, 'gabled', 69)        # the hall under its steep shingled gable
    box(-4.2, 7.2, -5.6, -3.2, 0, 3.0, 1.2, 'skillion', 249)    # the low roof skirt on the garden side
    box(7.5, 11.5, -4.5, 3.5, 0, 5.5, 2.9, 'gabled', 339)       # the lower gabled part at the north end
    box(0.0, 6.0, 3.3, 6.5, 0, 2.6)                             # the low flat-roofed wooden annex
    box(-5.5, -4.5, -3.0, 3.1, 0, 0.3)                          # the paved step before the south gable

    outline = s.ring([(-4.5, -5.6), (7.5, -5.6), (7.5, -4.5), (11.5, -4.5), (11.5, 3.5), (6.0, 3.5), (6.0, 6.5),
                      (0.0, 6.5), (0.0, 3.3), (-4.5, 3.3)])
    return {
        'o': [outline],
        'p': p,
        'v': 330,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '..##...##..',
            '..#######..',
            '.#########.',
            '.#########.',
            '#.#.....#.#',
            '#.#.....#.#',
            '#.#.....#.#',
        ],
    }
