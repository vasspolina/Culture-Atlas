"""Bozar, Centre for Fine Arts (Palais des Beaux-Arts), Brussels (Victor Horta, designed 1919 to 1922, built 1922 to 1928).

OpenStreetMap outlines the building well (relation 3299877, "Palais des Beaux-Arts", 126 corners, which matches Horta's
ground-floor plan of 1928 corner for corner) but gives it no height, so the outline is kept here and the heights are
added. Sources: Horta's ground-floor and bel-etage plans (Cahiers de Belgique, May 1928, reproduced in the Brussels
heritage booklet "The Centre for Fine Arts", 2023), an aerial photograph of 1926 (Wikimedia Commons, Bozar1.jpg), the
rotunda in 1928 (L'Emulation) and today (Commons, BOZAR (DSCF7462).jpg), the restored roof terrace and the roofscape
after the 2021 fire (booklet; Foamglas reference). Published: the 8,000 m2 plot, the corner rotunda, the low roofs held
under the view from the Royal Palace, the flat roof terraces along Rue Ravenstein and Rue Baron Horta. Estimated from the
photographs (scaled by doors and people): the street facades 11 m above Rue Ravenstein, the rotunda 13.5 m, the block
on Rue Baron Horta below the steps (the booklet's photograph of that facade) 21 m, the skylight roofs of the galleries
14.5 m, the glazed roof of the sculpture hall 16.5 m, the roof over the concert hall 18.5 m.
Estimated, with no photograph seen: the Rue Royale block, 17 m, where the ground stands some 7 m higher; the low garden
court (the Cour des Comptes garden) beside the concert hall on Rue Villa Hermosa, 7 m. Positions of the halls
come from the 1928 plan, fitted to the outline at four corners (within half a metre).
`along` runs east (bearing 97) along Rue Baron Horta, from the entrance rotunda toward Rue Royale and the Hotel Errera;
`out` runs south (bearing 187), from Rue Baron Horta toward Rue Terarken. The rotunda stands at along -2, out -2.
"""

OUTLINE = [
    [4.359365, 50.843383], [4.359317, 50.843409], [4.359198, 50.843475], [4.359185, 50.843483], [4.359189, 50.843508],
    [4.359204, 50.843507], [4.359223, 50.843505], [4.359254, 50.843659], [4.359258, 50.843682], [4.359252, 50.843685],
    [4.359252, 50.843688], [4.359234, 50.843698], [4.359155, 50.843742], [4.359131, 50.843756], [4.359084, 50.843782],
    [4.359014, 50.843821], [4.359010, 50.843818], [4.358965, 50.843843], [4.358961, 50.843846], [4.358954, 50.843850],
    [4.358957, 50.843852], [4.358953, 50.843854], [4.358997, 50.843890], [4.359009, 50.843883], [4.359284, 50.844106],
    [4.359396, 50.844206], [4.359381, 50.844212], [4.359440, 50.844274], [4.359459, 50.844285], [4.359475, 50.844288],
    [4.359507, 50.844296], [4.359532, 50.844296], [4.359586, 50.844285], [4.359641, 50.844274], [4.359638, 50.844268],
    [4.359677, 50.844260], [4.359838, 50.844228], [4.359914, 50.844213], [4.359988, 50.844198], [4.360062, 50.844183],
    [4.360107, 50.844174], [4.360108, 50.844176], [4.360157, 50.844166], [4.360256, 50.844146], [4.360290, 50.844139],
    [4.360343, 50.844128], [4.360335, 50.844097], [4.360378, 50.844092], [4.360361, 50.844029], [4.360367, 50.844028],
    [4.360351, 50.843980], [4.360403, 50.843970], [4.360387, 50.843933], [4.360392, 50.843932], [4.360385, 50.843915],
    [4.360379, 50.843913], [4.360374, 50.843912], [4.360370, 50.843910], [4.360365, 50.843906], [4.360362, 50.843902],
    [4.360360, 50.843897], [4.360360, 50.843894], [4.360360, 50.843890], [4.360362, 50.843886], [4.360364, 50.843883],
    [4.360366, 50.843881], [4.360368, 50.843878], [4.360360, 50.843860], [4.360356, 50.843860], [4.360353, 50.843854],
    [4.360353, 50.843849], [4.360353, 50.843845], [4.360354, 50.843840], [4.360356, 50.843834], [4.360360, 50.843830],
    [4.360366, 50.843824], [4.360372, 50.843821], [4.360379, 50.843818], [4.360386, 50.843815], [4.360391, 50.843814],
    [4.360398, 50.843812], [4.360407, 50.843811], [4.360425, 50.843791], [4.360369, 50.843679], [4.360363, 50.843680],
    [4.360316, 50.843580], [4.360441, 50.843556], [4.360442, 50.843557], [4.360447, 50.843556], [4.360453, 50.843567],
    [4.360492, 50.843559], [4.360459, 50.843495], [4.360447, 50.843497], [4.360441, 50.843483], [4.360418, 50.843488],
    [4.360322, 50.843292], [4.360349, 50.843287], [4.360354, 50.843284], [4.360356, 50.843282], [4.360356, 50.843279],
    [4.360256, 50.843082], [4.360133, 50.843098], [4.360128, 50.843084], [4.360036, 50.843096], [4.360042, 50.843122],
    [4.360022, 50.843117], [4.360013, 50.843120], [4.359993, 50.843137], [4.360004, 50.843165], [4.359990, 50.843167],
    [4.359972, 50.843171], [4.359958, 50.843175], [4.359945, 50.843180], [4.359929, 50.843189], [4.359914, 50.843200],
    [4.359902, 50.843212], [4.359893, 50.843224], [4.359890, 50.843229], [4.359884, 50.843240], [4.359878, 50.843244],
    [4.359840, 50.843308], [4.359612, 50.843435], [4.359508, 50.843443], [4.359458, 50.843423], [4.359453, 50.843426],
    [4.359365, 50.843383]
]


def clip(poly, win):
    """The part of a polygon inside a convex window, both as (along, out) lists (Sutherland-Hodgman)."""
    area = sum(win[i - 1][0] * win[i][1] - win[i][0] * win[i - 1][1] for i in range(len(win)))
    sign = 1 if area < 0 else -1
    def inside(p, a, b):
        return sign * ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) <= 0
    out = list(poly)
    for i in range(len(win)):
        a, b = win[i - 1], win[i]
        src, out = out, []
        for j in range(len(src)):
            p, q = src[j - 1], src[j]
            if inside(q, a, b):
                if not inside(p, a, b):
                    out.append(cross(p, q, a, b))
                out.append(q)
            elif inside(p, a, b):
                out.append(cross(p, q, a, b))
    return out


def cross(p, q, a, b):
    d = (p[0] - q[0]) * (a[1] - b[1]) - (p[1] - q[1]) * (a[0] - b[0])
    t = ((p[0] - a[0]) * (a[1] - b[1]) - (p[1] - a[1]) * (a[0] - b[0])) / d
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


def draw(h):
    s = h.site(97)
    part = h.part
    plan = [s.of(p) for p in OUTLINE[:-1]]
    p = []
    # The whole block to the floor of the bel-etage: what stands under the garden court on Rue Villa Hermosa.
    p.append([[OUTLINE], 0, 7.0, 0, '', None, 0])
    # The main body to the parapet of the street facades, west of the garden court (out < about 80): the shops and
    # roof terraces along Rue Ravenstein and Rue Baron Horta, the halls behind them.
    main = clip(plan, [(-60, -30), (90, -30), (90, 78.9), (-60, 85.5)])
    p.append(part(s.ring(main), 0, 11.0))
    # On Rue Baron Horta, below the steps up to Rue Royale, the taller block Horta dressed to match the neoclassical
    # houses by the park: blue limestone base, two white storeys above.
    p.append(part(s.ring(clip(plan, [(32, -20), (58, -20), (58, 4), (32, 4)])), 0, 21.0))
    # The block on Rue Royale (choir foyer, offices, the Rue Royale entrance), on ground some 7 m higher.
    royale = clip(plan, [(31.9, 81.5), (90, 78.9), (90, 130), (34, 130)])
    p.append(part(s.ring(royale), 0, 17.0))
    # Skylight roofs of the exhibition galleries: the decorative arts hall along the Errera wall and the two
    # galleries either side of the sculpture hall.
    p.append(part(s.box(41.5, 57.5, 3.5, 50.5), 11.0, 14.5, 3.5, 'gabled'))
    p.append(part(s.box(6.5, 41.5, 4.0, 15.0), 11.0, 14.5, 3.5, 'gabled'))
    p.append(part(s.box(6.5, 41.5, 38.5, 49.5), 11.0, 14.5, 3.5, 'gabled'))
    # The glazed roof over the sculpture hall (Victor Horta hall), raised on its clerestory.
    p.append(part(s.box(8.0, 40.5, 15.0, 38.5), 11.0, 16.5, 4.0, 'hipped'))
    # The vestibule of honour between the rotunda and the halls, under a low skylight.
    p.append(part(s.box(-5.5, 6.5, 7.0, 48.0), 11.0, 13.0, 2.0, 'gabled'))
    # The concert hall (Henry Le Boeuf hall), stage to the east, under the tallest roof.
    p.append(part(s.box(-1.0, 42.0, 50.0, 82.0), 11.0, 18.5, 5.0, 'hipped'))
    # The entrance rotunda at the corner of Rue Ravenstein and Rue Baron Horta, its stepped attic, and the low glass
    # pyramid over it on the roof terrace; the two stepped piers that flank it.
    p.append(part(s.circle(-1.7, -2.2, 6.8), 0, 13.5))
    p.append(part(s.box(-3.7, 0.3, -4.2, -0.2), 13.5, 15.0, 1.5, 'pyramidal'))
    p.append(part(s.box(5.0, 9.0, -7.5, -3.5), 0, 12.8))
    p.append(part(s.box(-12.5, -8.5, 2.5, 6.5), 0, 12.8))
    # Its mark: the rotunda with its stepped attic between the two piers, the long facades either side.
    mark = ['...#.#.#...',
            '..#######..',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.##.##.##']
    # Seen from the junction of Rue Ravenstein and Rue Baron Horta, looking south-south-east at the rotunda.
    return {'o': [OUTLINE], 'p': p, 'v': 155, 'g': mark}
