"""Minneapolis Institute of Art (Mia), 2400 Third Avenue South (McKim, Mead and White, 1912 to 1915; east and west
wings Kenzo Tange, 1972 to 1974; Target Wing Michael Graves, 2006).

Sources: the OpenStreetMap outline of the museum (way 38898412, named Minneapolis Institute of Art), which fits the
roofs on Esri World Imagery to a metre or two and is kept here as the outline; that imagery for the plan of the parts,
and the shadows the low spring sun casts north of the 24th Street front for their relative heights; photographs on
Wikimedia Commons: the portico head on and from the north-east ("Minneapolis Institute of Art.jpg", "Minneapolis
Institute of Arts.jpg", "Minneapolis Institute of Art 12.JPG"), the front from the north-west with a Tange wing standing
above the old cornice ("Mpls arts.jpg"), and Tange's white glazed brick walls on Third Avenue (a 1970s slide). Published:
the six fluted Ionic columns, the granite front with its two-storey porch, Tange's wings east and west of the old block,
Graves's wing beside Tange's west wing facing the park in the middle of the campus. Estimated: every height (the old
cornice about 15 m and the pediment's apex about 24 m from the frontal photograph, scaled by the porch's 20.7 m width;
the Tange wings about 23 m and the Target Wing about 20 m from the shadow lengths), and the drum on the Target Wing's
roof, seen only from above. The Children's Theatre to the south-east is mapped as its own building and left out.

`along` runs east along 24th Street; `out` runs south, into the block. The 1915 front runs from along = -40 to 56.7 at
out = -45, its porch standing forward to out = -51.6 between along = -2 and 18.7.
"""

OUTLINE = [[
    [-93.2732072, 44.9580995],
    [-93.2732074, 44.9581646],
    [-93.2732077, 44.9582630],
    [-93.2732079, 44.9583387],
    [-93.2731866, 44.9583388],
    [-93.2731875, 44.9585988],
    [-93.2731877, 44.9586598],
    [-93.2731878, 44.9586904],
    [-93.2731880, 44.9587385],
    [-93.2731881, 44.9587670],
    [-93.2731882, 44.9588038],
    [-93.2731883, 44.9588416],
    [-93.2731885, 44.9588986],
    [-93.2732916, 44.9588984],
    [-93.2732913, 44.9588358],
    [-93.2734298, 44.9588355],
    [-93.2734300, 44.9588828],
    [-93.2734399, 44.9588827],
    [-93.2739128, 44.9588819],
    [-93.2739130, 44.9589437],
    [-93.2740422, 44.9589435],
    [-93.2741763, 44.9589432],
    [-93.2741761, 44.9588845],
    [-93.2746582, 44.9588836],
    [-93.2746580, 44.9588403],
    [-93.2747958, 44.9588400],
    [-93.2747961, 44.9589023],
    [-93.2749121, 44.9589021],
    [-93.2749119, 44.9588350],
    [-93.2751198, 44.9588346],
    [-93.2751191, 44.9586282],
    [-93.2751182, 44.9583492],
    [-93.2751404, 44.9583491],
    [-93.2751401, 44.9582009],
    [-93.2751400, 44.9581671],
    [-93.2751399, 44.9581323],
    [-93.2751395, 44.9579809],
    [-93.2751308, 44.9579809],
    [-93.2750720, 44.9579810],
    [-93.2750719, 44.9579524],
    [-93.2749517, 44.9579526],
    [-93.2749517, 44.9579482],
    [-93.2749517, 44.9579386],
    [-93.2748093, 44.9579387],
    [-93.2748093, 44.9579477],
    [-93.2748093, 44.9579512],
    [-93.2746962, 44.9579513],
    [-93.2746962, 44.9579555],
    [-93.2746962, 44.9579817],
    [-93.2746247, 44.9579817],
    [-93.2746247, 44.9580251],
    [-93.2745736, 44.9580251],
    [-93.2745736, 44.9580372],
    [-93.2745736, 44.9582986],
    [-93.2746318, 44.9582986],
    [-93.2746318, 44.9583533],
    [-93.2742205, 44.9583534],
    [-93.2742205, 44.9582945],
    [-93.2742145, 44.9582945],
    [-93.2741759, 44.9582945],
    [-93.2741107, 44.9582946],
    [-93.2741107, 44.9583483],
    [-93.2734299, 44.9583486],
    [-93.2734299, 44.9583081],
    [-93.2735307, 44.9583080],
    [-93.2735305, 44.9582270],
    [-93.2734332, 44.9582271],
    [-93.2734331, 44.9581919],
    [-93.2734331, 44.9581647],
    [-93.2734330, 44.9581004],
    [-93.2734328, 44.9580158],
    [-93.2732902, 44.9580159],
    [-93.2732903, 44.9580511],
    [-93.2732071, 44.9580512],
    [-93.2732072, 44.9580995]
]]


def draw(h):
    s = h.site(90.0, 44.95848, -93.27415)
    part = h.part

    def box(x0, x1, y0, y1):
        # x east, y north, in metres from the pin
        return s.box(x0, x1, -y1, -y0)
    p = []
    # The McKim, Mead and White block: granite front to the cornice, the galleries behind it to the same height, and the
    # low skylit roofs over the two wings either side of the porch.
    p.append(part(box(-40, 56.7, -14.6, 44.8), 0, 15.0))
    p.append(part(box(-38, -3, 27, 43.5), 15.0, 17.5, 2.5, 'hipped'))
    p.append(part(box(20, 55, 27, 43.5), 15.0, 17.5, 2.5, 'hipped'))
    # The porch: a podium, six columns, the entablature, and the gabled roof that runs back over the central hall.
    p.append(part(box(-2.1, 18.7, 44.8, 51.6), 0, 3.0))
    for i in range(6):
        p.append(part(s.circle(8.3 + (i - 2.5) * 3.45, -50.3, 0.75, 12), 3.0, 17.0))
    p.append(part(box(-2.1, 18.7, 44.8, 51.6), 17.0, 19.0))
    p.append(part(box(-3.6, 18.2, 26.0, 51.6), 15.0, 24.0, 5.0, 'gabled'))
    # Tange's west wing: the long bar on the west side, through to the back of the lot, with a stair block to the front.
    p.append(part(box(-78, -40, -14.6, 40.1), 0, 23.0))
    p.append(part(box(-60, -50.9, 39.5, 47.0), 0, 23.0))
    p.append(part(box(-78, -67, -55.6, -14.6), 0, 23.0))
    # Tange's east wing on Third Avenue, stepping down at its south end.
    p.append(part(box(56.5, 75.8, -42.3, 39.6), 0, 23.0))
    p.append(part(box(67.6, 75.8, 39.6, 46.6), 0, 23.0))
    p.append(part(box(56.5, 74.3, -51.7, -42.3), 0, 12.0))
    p.append(part(box(48.8, 56.5, -28.2, -19.1), 0, 10.0))
    # Graves's Target Wing behind the west wing, its limestone face to the park, with a low drum on its roof.
    p.append(part(box(-67, -33.4, -50.6, -14.6), 0, 20.0))
    p.append(part(box(-67, -37.4, -55.5, -50.6), 0, 20.0))
    p.append(part(box(-72.6, -43.0, -60.3, -55.5), 0, 6.0))
    p.append(part(s.circle(-57.0, 33.0, 7.0, 24), 20.0, 23.5))
    # The low link along the north side of the park.
    p.append(part(box(-38, -5.6, -20.6, -14.1), 0, 10.0))
    # Its mark: the pediment and Ionic porch between the two wings of the old front.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#######..',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '.#########.']
    # Seen from Washburn Fair Oaks Park, looking south at the 24th Street front.
    return {'o': OUTLINE, 'p': p, 'v': 180, 'g': mark}
