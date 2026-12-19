"""Plateforme 10, Lausanne: the arts district beside the station, on the site of the old locomotive depot. Its two museum
buildings are the Musee cantonal des Beaux-Arts (MCBA; Barozzi Veiga, 2019) along the tracks and the mudac / Photo
Elysee building (Aires Mateus, 2022) at the west end of the esplanade, with the service wing and arcades along the
embankment that frame the esplanade on the north.

Sources: OpenStreetMap's outlines for the three (ways 421614066 MCBA, 1268569639 mudac / Photo Elysee, 1268569638 the
embankment building, all in the site relation 10284256 "Plateforme 10"), which sit on the swisstopo SWISSIMAGE
orthophoto; photographs on Wikimedia Commons (category "Plateforme 10": the MCBA's east gable and north front from the
esplanade, its entrance porch, the mudac's east face and south-east corner, the arcades "Le Signal"). Published: the MCBA
145.5 by 21.5 by 22 m (Domus; OpenStreetMap height 22.1 m); the mudac block about 144 ft (44 m) square and 50 ft (15 m)
tall (Architectural Record), 42 m a side (Marti). Estimated from the photographs: the MCBA porch (12 m wide, 5 m deep,
7 m), the mudac's floating upper block with its V-shaped underside (about 6 m at the south corner, 3 m in the middle of
the east face, 4.5 m at the north corner), the sloped walls at its corners (to about 4 m at the south-east, 3 m
elsewhere), the glazed foyer behind them, and the service wing and arcades, about 7 m to the top of the embankment
wall. The mudac's sawtooth gallery roof lies behind its parapet and is left flat. The old signal box south of the MCBA
(Poste directeur, CFF) is not drawn.

`along` runs east-south-east down the MCBA's north front from its north-west corner (bearing 108.3, the line of the
tracks); `out` runs square to it, south-south-west towards the tracks. The MCBA stands from along 0 to 145.5, out 0 to
21.5; the esplanade lies at out -30 to 0; the mudac block stands from along -86 to -42.3, out -42.2 to 1.6.
"""


def draw(h):
    s = h.site(108.3, 46.5182404, 6.6243433)
    part = h.part
    p = []

    def rel(pts):
        return s.ring(pts)

    # MCBA: the long brick block, 22 m, and its concrete entrance porch on the esplanade.
    mcba = rel([(0.0, 0.0), (88.5, -0.1), (145.8, 0.4), (145.8, 21.3), (100.0, 21.2), (79.2, 21.1), (-0.1, 20.9)])
    p.append(part(mcba, 0, 22.0))
    p.append(part(s.box(86, 98, -5, 0), 0, 7.0))

    # mudac / Photo Elysee: a floating white block, 15.2 m, over a glazed foyer.
    a0, a1, o0, o1 = -86.0, -42.3, -42.2, 1.6
    top = 15.2
    p.append(part(s.box(a0, a1, o0, o1), 6.0, top))
    # Its underside dips in a V across the east face: lowest (3 m) near the middle, 6 m at the south, 4.5 m at the north.
    # Each slab reaches down to z where the underside, at its middle height, is below it.
    for z in (3.0, 4.0, 5.0):
        lo = -21.0 - (z + 1.0 - 0.5 - 3.0) * 21.2 / 1.5
        hi = -21.0 + (z + 1.0 - 0.5 - 3.0) * 22.6 / 3.0
        lo, hi = max(lo, o0), min(hi, o1)
        if hi > lo:
            p.append(part(s.box(a0, a1, lo, hi), z, 6.0))
    # The glazed foyer, set back behind the edge.
    p.append(part(s.box(a0 + 1.5, a1 - 1.5, o0 + 1.5, o1 - 1.5), 0, 3.0))
    # The sloped walls that rise to each corner, as steps.
    corners = ((a1, o1, -1, -1, 4.1, 25.0, 14.5),    # south-east: on the esplanade and the tracks
               (a1, o0, -1, 1, 2.8, 15.0, 15.0),     # north-east
               (a0, o1, 1, -1, 3.0, 15.0, 12.0),     # south-west
               (a0, o0, 1, 1, 3.0, 15.0, 12.0))      # north-west
    for ca, co, da, do, hgt, la, lo_ in corners:
        n = 3
        for i in range(n):
            zb, zt = hgt * i / n, hgt * (i + 1) / n
            f = 1 - i / n
            ea, eo = ca + da * la * f, co + do * lo_ * f
            p.append(part(s.box(min(ca, ea), max(ca, ea), min(co, eo), max(co, eo)), zb, zt))

    # The service wing east of the block, under a garden.
    annex = rel([(-42.4, -24.6), (-25.2, -24.7), (-25.2, -42.4), (-42.3, -42.2)])
    p.append(part(annex, 0, 7.0))
    # The embankment building: workshops and offices west and north of the block, and the arcades along the esplanade.
    bank = rel([(-90.7, 1.1), (-106.1, 1.0), (-116.5, -41.2), (-95.9, -49.9), (-96.6, -52.0), (-78.9, -57.8),
                (-39.5, -58.7), (51.4, -35.2), (50.5, -32.5), (50.1, -27.2), (23.2, -29.2), (23.3, -33.5),
                (17.0, -33.5), (-15.9, -46.5), (-23.2, -49.4), (-23.2, -47.6), (-90.5, -46.8)])
    p.append(part(bank, 0, 7.0))

    mudac = rel([(-85.9, 1.6), (-86.0, -42.2), (-25.2, -42.4), (-25.2, -24.7), (-42.4, -24.6), (-42.3, -12.0),
                 (-42.3, 1.5), (-62.7, 1.6)])
    o = [mcba, mudac, bank]
    # Its mark: the mudac block on its V-shaped cut, and the MCBA's long ribbed wall.
    mark = ['......#####',
            '......#.#.#',
            '......#.#.#',
            '#####.#.#.#',
            '#####.#.#.#',
            '.###..#.#.#',
            '#...#.#.#.#',
            '##.##.#####']
    # Seen from the station end of the esplanade, looking west-north-west: the MCBA's gable and north front on the left,
    # the mudac closing the far end.
    return {'o': o, 'p': p, 'v': 288, 'g': mark}
