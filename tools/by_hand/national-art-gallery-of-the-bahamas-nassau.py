"""National Art Gallery of The Bahamas, Villa Doyle, corner of West Street and West Hill Street, Nassau.

Villa Doyle was built in 1862 as the house of Sir William Henry Doyle, Chief Justice, and enlarged in the 1920s. It
was restored through the 1990s (architect Anthony Jervis, engineer George Cox) and opened as the gallery in 2003. The
house is two storeys on a raised basement under a hipped roof with deep eaves, with two-tier columned verandahs on its
front and sides. The 1920s addition behind it is wider and flat-roofed, with a parapet.

Sources: OpenStreetMap way 431326255 "Villa Doyle" (building=civic, 2 levels, Wikidata Q2912593), whose outline is
kept as it is. Its narrower north half (16.5 m across, 25 m deep) is the house with its verandahs; its wider south half
(23 m by 17 m) is the addition. The north side is the front: the circular drive from West Hill Street ends there, and
the parking off West Street lies to the west. Photographs seen: Wikimedia Commons "NAGB Villa Doyle Building" and
"National Art Gallery of the Bahamas.agr" (the north front from the drive), and "Downtown Nassau - 2025 - National
Art Gallery of The Bahamas (3)" (the west side from the parking, the verandahs running its whole length). Published:
the date, the two storeys and the verandahs. Estimated from the photographs: the 1.2 m basement (six front steps),
storeys of about 4 m, eaves at 9.3 m, ridge at 12.3 m, verandahs 3 m deep, the addition 9.5 m with its parapet.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres.
"""

OUTLINE = [(-77.3472579, 25.07558), (-77.3472561, 25.0754797), (-77.3472729, 25.0754795), (-77.3472709, 25.0753686),
           (-77.3472192, 25.0753694), (-77.3472164, 25.0752168), (-77.3474467, 25.0752134), (-77.3474495, 25.075366),
           (-77.347402, 25.0753667), (-77.3474037, 25.0754636), (-77.3474182, 25.0754634), (-77.3474203, 25.0755776),
           (-77.3474034, 25.0755778), (-77.3474037, 25.0755932), (-77.347275, 25.0755951), (-77.3472747, 25.0755797)]

BASE, FLOOR2, EAVE, RIDGE = 1.2, 5.0, 9.3, 12.3


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    # The house with its verandahs, north half of the outline: (north, west edge, east edge) by stretches.
    front = s.ring([(3.5, -7.3), (14.2, -7.3), (14.2, -8.8), (28.7, -8.8), (28.7, 7.4), (16.0, 7.4), (16.0, 5.9), (3.5, 5.9)])
    p.append(part(front, 0, BASE))                                  # raised basement under house and verandahs
    p.append(part(s.box(3.5, 25.7, -5.8, 4.4), BASE, EAVE))         # the house itself, behind the verandahs
    p.append(part(front, FLOOR2 - 0.35, FLOOR2))                    # upper verandah floor
    p.append(part(front, FLOOR2 + 0.75, FLOOR2 + 1.0))              # upper balustrade rail
    p.append(part(front, BASE + 0.75, BASE + 1.0))                  # lower balustrade rail
    # Hipped roof over house and verandahs; its deep eaves overhang the narrower back stretch.
    p.append(part(s.box(3.5, 28.7, -8.8, 7.4), EAVE - 0.4, RIDGE, RIDGE - EAVE, 'hipped'))
    # Verandah columns: along the front, and down both sides.
    posts = [(28.2, x) for x in (-8.3, -5.6, -2.9, -0.2, 2.5, 4.8, 6.9)]
    posts += [(n, -8.3) for n in (24.6, 20.0, 15.0)] + [(n, -6.8) for n in (11.0, 7.0, 4.0)]
    posts += [(n, 6.9) for n in (24.0, 19.6, 16.5)] + [(n, 5.4) for n in (12.0, 8.0, 4.0)]
    for n, e in posts:
        p.append(part(s.box(n - 0.2, n + 0.2, e - 0.2, e + 0.2), BASE, EAVE - 0.4))
    # Front steps up to the lower verandah.
    p.append(part(s.box(28.7, 30.2, -1.8, 1.4), 0, 0.6))
    # The 1920s addition behind, flat-roofed, with a parapet.
    back = s.box(-13.5, 3.5, -11.8, 11.5)
    p.append(part(back, 0, 9.5))
    ring = [list(c) for c in OUTLINE] + [list(OUTLINE[0])]
    return {
        'o': [ring],
        'p': p,
        'v': 180,
        'g': [
            "...........",
            "...#####...",
            ".#########.",
            "###########",
            ".#.#.#.#.#.",
            ".#########.",
            ".#.#.#.#.#.",
            ".#.#...#.#.",
            "###########",
            "....###....",
        ],
    }
