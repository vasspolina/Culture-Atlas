"""Korean Central History Museum, Pyongyang (north side of Kim Il Sung Square; architect not published; Wikipedia
gives the move to the square as 1960, or 1977).

No dimensions of the building are published. The footprint is OpenStreetMap's (assets/buildings/<id>.json as it was
mapped: a block 92 m by 39 m with a 10 m wing along its north side, and a strip 81 m by 5 m in front of the south side,
read here as the steps), and the pin lies inside it. Everything else is read from photographs on Wikimedia Commons:
two views from the Grand People's Study House down onto the west end and the square front, one from Sungri Street of
the west front, one along the west colonnade, and the panorama from the Juche Tower, which shows the east front, the
roofs and the north wing. They show a stone block with a flat roof behind a continuous cornice; square columns between
solid corners on the south (long, onto the square), west and east fronts; a hall with a low green roof standing above
the flat roof; a taller wing along the whole north side; and on the roof over the west front a hoarding, a slogan
board with a bugler rising behind its south end.

Estimates, all of them: the cornice at 15 m (OpenStreetMap's figure, and about eight times the people standing at
the corner), the north wing at 26 m (1.75 times the cornice in the Juche Tower view), the hall 4 m above the flat roof,
the hoarding to 32 m (measured against the slogan board), eight columns on the west and east fronts (counted) and
eighteen on the south (thirteen counted before the photograph ends, the rest by spacing).

`along` runs east-south-east with the square front, from Sungri Street towards the river; `out` runs south, to the
square. The body lies between along = -46 and 46, out = -20 and 18.5; the north wing from out = -30 to -20.
"""

def draw(h):
    s = h.site(101.9)
    part = h.part
    outline = OUTLINE
    p = []
    CORNICE, POD, CAP = 15.0, 1.5, 12.0
    # The steps to the square, in front of the south colonnade.
    p.append(part(s.box(-40.5, 40.5, 18.5, 24.0), 0, POD))
    # The wing along the north side, taller than the rest, under a low roof.
    p.append(part(s.box(-45.5, 46.3, -30.0, -20.0), 0, 27.0, 1.0, 'gabled'))
    # The body behind the colonnades, and its four solid corners.
    p.append(part(s.box(-42.0, 42.0, -20.0, 15.0), 0, CORNICE))
    for a0, a1 in ((-46.0, -40.0), (40.0, 46.0)):
        p.append(part(s.box(a0, a1, 12.5, 18.5), 0, CORNICE))
        p.append(part(s.box(a0, a1, -20.0, -14.5), 0, CORNICE))
    # The three colonnades: a base, square columns, and the entablature carried round at cornice height.
    fronts = (s.box(-46.0, -42.0, -14.5, 12.5), s.box(42.0, 46.0, -14.5, 12.5), s.box(-40.0, 40.0, 15.0, 18.5))
    for ring in fronts:
        p.append(part(ring, 0, POD))
        p.append(part(ring, CAP, CORNICE))
    for i in range(8):
        o = -12.4 + i * 3.257
        p.append(part(s.box(-45.9, -44.7, o, o + 1.2), POD, CAP))
        p.append(part(s.box(44.7, 45.9, o, o + 1.2), POD, CAP))
    for i in range(18):
        a = -37.1 + i * 4.294
        p.append(part(s.box(a, a + 1.2, 17.2, 18.4), POD, CAP))
    # The hall above the flat roof, under its green roof.
    p.append(part(s.box(-36.0, 36.0, -20.0, 8.0), CORNICE, 21.5, 2.5, 'gabled'))
    # The hoarding over the west front: the slogan board, the mountains behind it, the bugler at the south end.
    a0, a1 = -43.4, -42.8
    p.append(part(s.box(a0, a1, -17.0, 15.0), CORNICE, 20.5))
    p.append(part(s.box(a0, a1, -17.0, 0.0), 20.5, 23.5))
    p.append(part(s.box(a0, a1, 0.0, 13.0), 20.5, 27.0))
    p.append(part(s.box(a0, a1, 5.0, 10.0), 27.0, 32.0))
    p.append(part(s.box(a0, a1, 10.0, 15.0), 27.0, 30.5))
    # Its mark: the colonnade on the square, the north wing behind, the bugler over the west end.
    mark = ['.#.........',
            '##.........',
            '##.########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the square's south-west, looking north-east: the square front and the hoarding's face together.
    return {'o': outline, 'p': p, 'v': 35, 'g': mark}


# The ground the building covers, as OpenStreetMap outlines it.
OUTLINE = [[[125.754106, 39.020398], [125.753977, 39.019972], [125.754043, 39.01996], [125.754031, 39.019919],
            [125.754943, 39.019753], [125.754956, 39.019798], [125.755011, 39.019788], [125.755139, 39.02021],
            [125.754106, 39.020398]]]
