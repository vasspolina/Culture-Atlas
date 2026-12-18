"""Palais de Lome, Lome (the German governor's palace, 1898 to 1905; restored by Segond-Guyon Architectes with Archipat
and Sara Consult, reopened as an art centre in 2019).

OpenStreetMap maps the palace as one building with its court (relation 8902144) and no height. Its outline is right in
place and size, so the model is set on it, but the parts are drawn from the restoration architects' own drawings as
published by ArchDaily: the roof plan, level 0 plan, south and east elevations and two sections, all with scale bars
(read at about 23 px per metre on the plans, 25 on the elevations). The photographs checked against them: the south
front after restoration (Wikimedia Commons, "elewacja poludniowa"), the south front with the clock tower from the
south-east (Commons), and the south front under restoration (Commons, a photograph of an exhibition print).

Published: the main block 41.5 m by 34 m, the inner court about 22 m by 17.5 m, two towers to east and west on
foundations, 18 m (French Wikipedia; the Goethe-Institut). Read from the drawings, so estimates within about half a
metre: the raised terrace the palace stands on, 3 m; the walls under the upper veranda roofs, 11.7 m, the veranda roofs
to 13.3 m; the main hipped roofs, eaves 15 m, ridges about 16 m; the middle bay of the south front, 12.8 m to the eaves
and 14.9 m to the top, with the arched porch in front of it flat-topped at 8.7 m; the east tower (arched merlons, round window) 19.7 m, standing on a pavilion roofed to 15 m; the
west tower (square merlons) 21.7 m, on a pavilion roofed to 16.9 m; the service wing to the north-west, about 9 m.
The towers read as 18 m above the terrace, which agrees with the published figure.

`along` runs east-north-east (bearing 70) along the south front; `out` runs south-south-east, toward the sea. The
drawings' plan pixels are turned into metres by P() below, fitted to the OpenStreetMap outline; the record's pin lies at
along 0, out 0, on the east pavilion under the clock tower.
"""


def draw(h):
    s = h.site(70)
    part = h.part

    def P(x, y):
        # roof plan / level 0 pixels (2000 px sheet shown at 1932) to (along, out), fitted to the mapped outline
        return (-19.9 + (x - 882.5) / 23.0, 0.45 + (y - 745) / 23.0)

    def poly(pts):
        return s.ring([P(x, y) for x, y in pts])

    def bx(x0, x1, y0, y1):
        return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    p = []
    # The raised terrace: along the south front and down the east side, with its balustrade, 3 m above the park.
    p.append(part(poly([(385, 905), (465, 905), (465, 1345), (1300, 1345), (1300, 392), (1440, 392),
                        (1440, 1595), (385, 1595)]), 0, 3.0))
    # The double stair down from the terrace in front of the porch: a half round of steps and its landing.
    a, o = P(915, 1595)
    p.append(part(s.arc(a, o, 0.1, 9.5, 0, 180), 0, 1.5))
    p.append(part(bx(800, 1015, 1595, 1680), 0, 3.0))
    # The east stair up to the clock-tower entrance.
    p.append(part(bx(1440, 1530, 735, 1010), 0, 1.8))

    # The block round the court, two storeys and the veranda floor, to the eaves of the upper veranda roofs.
    wall, eave, ridge = 11.7, 15.0, 16.1
    p.append(part(bx(465, 1300, 920, 1345), 0, wall))          # south wing, its arcade and the west veranda
    p.append(part(bx(1030, 1300, 395, 920), 0, wall))          # east wing
    p.append(part(poly([(650, 465), (820, 465), (820, 395), (1030, 395), (1030, 553), (650, 553)]), 0, wall))  # north
    p.append(part(bx(595, 705, 465, 920), 0, wall))            # west wing
    # The upper veranda roofs that wrap the south and east fronts, sloping out from the clerestory.
    p.append(part(bx(465, 1300, 1270, 1345), wall, 13.3, 1.6, 'skillion'))
    p.append(part(bx(1255, 1300, 395, 1345), wall, 13.3, 1.6, 'skillion'))
    # The main hipped roofs over the clerestory band.
    p.append(part(bx(565, 1255, 1075, 1270), wall, ridge, ridge - eave, 'hipped'))   # south
    p.append(part(bx(1100, 1255, 385, 1270), wall, ridge, ridge - eave, 'hipped'))   # east
    p.append(part(bx(820, 1300, 385, 470), wall, ridge, ridge - eave, 'hipped'))     # north, the taller rooms
    p.append(part(bx(635, 820, 445, 553), wall, 14.6, 1.0, 'hipped'))                # north-west corner
    p.append(part(bx(595, 705, 445, 1075), wall, 15.4, 1.0, 'hipped'))               # west

    # The middle bay of the south front, rising under its own hipped roof, and in front of it the arched porch,
    # its flat top a balustraded terrace at the upper floor.
    p.append(part(bx(825, 990, 1265, 1345), 0, 14.9, 2.1, 'hipped'))
    p.append(part(bx(840, 975, 1335, 1440), 0, 8.7))

    # West pavilion with its hipped roof, and the crenellated west tower rising out of it.
    p.append(part(bx(378, 600, 718, 920), 0, 16.9, 2.0, 'hipped'))
    p.append(part(bx(440, 545, 780, 865), 0, 21.7))
    # East pavilion on the middle of the east front, and the clock tower with its round window.
    p.append(part(bx(1255, 1360, 718, 1015), 0, 15.0, 1.5, 'hipped'))
    p.append(part(bx(1225, 1355, 810, 930), 0, 19.7))

    # The service wing to the north-west, flat-roofed behind a parapet, and its link with a small hipped roof.
    p.append(part(bx(515, 655, 145, 455), 0, 9.2))
    p.append(part(bx(515, 615, 455, 720), 0, 9.5, 1.5, 'hipped'))

    outline = [poly([(515, 145), (655, 145), (655, 395), (1440, 392), (1440, 1595), (385, 1595), (385, 718),
                     (515, 718)])]
    # Its mark: the south front, the west tower on its pavilion roof to the left, the clock tower to the right,
    # the veranda floor, and the arcade with the tall arch of the porch.
    mark = ['.#.#....#.#',
            '.###....###',
            '#####...###',
            '###########',
            '#....#....#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # The south front faces the sea (bearing 160): the camera looks north-north-west at it.
    return {'o': outline, 'p': p, 'v': 340, 'g': mark}
