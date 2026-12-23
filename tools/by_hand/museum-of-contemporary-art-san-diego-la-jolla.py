"""Museum of Contemporary Art San Diego, La Jolla, 700 Prospect Street.

Irving Gill's house for Ellen Browning Scripps (1916), turned into a museum from 1941 and wrapped by later wings;
Venturi Scott Brown's renovation and Axline Court (1996); Selldorf Architects' expansion (2022): a new gallery wing to
the southwest on Cuvier Street, the former Sherwood Auditorium remade as a tall gallery box, and a glazed lobby on
Prospect Street.

Sources: Selldorf's first-floor plan as published on ArchDaily (with its scale bar, 32 ft), their axonometric diagram
(new addition, renovation, existing), and two street photographs from Prospect Street (lobby with brise-soleil
canopy, travertine box of the new wing, the tall renovated gallery behind, the Gill house's arched white front at the
north end). OpenStreetMap's outline (way 445644685) matches the plan on the new wing but is rough at the Gill end, so
the parts and outline here are traced from the plan: `P` are its pixels, placed with two corners of the new wing that
both the plan and OpenStreetMap show (plan scale 0.080 m a pixel agrees with the scale bar). Plan right runs NNE up
Prospect Street, plan up runs WNW toward the ocean.

Published: floor areas only (104,400 sq ft after the expansion; 46,400 sq ft new). Every height is estimated from the
photographs (a walking person for scale): lobby about 5 m, new wing about 7 m above Prospect Street (it drops a storey
to Coast Boulevard, not drawn), the renovated gallery box about 11.5 m, Axline Court about 10 m, the Gill house two
storeys, about 9 m.
"""

A, B = complex(205, -975), complex(345, -315)       # plan pixels (y up)
a, b = complex(-15.0, -87.0), complex(-58.7, -55.0)  # metres east, north of the pin
S = (b - a) / (B - A)


def draw(h):
    s = h.site(0)          # along = north, out = east

    def P(pts):
        out = []
        for x, y in pts:
            z = a + (complex(x, -y) - A) * S
            out.append((z.imag, z.real))
        return s.ring(out)

    part = h.part
    p = []
    # The new wing on Cuvier Street: a long strip of galleries, and a gallery wing reaching to the ocean side.
    p.append(part(P([(205, 975), (378, 1015), (400, 895), (660, 822), (650, 770), (420, 840), (465, 600),
                     (520, 350), (345, 315)]), 0, 7.0))
    p.append(part(P([(470, 420), (520, 350), (540, 380), (690, 345), (680, 270), (890, 215), (960, 430),
                     (855, 360), (540, 450)]), 0, 7.0))
    # Its raised skylights: the triangular top-lit gallery and the double-height gallery at the Cuvier corner.
    p.append(part(P([(420, 840), (650, 770), (595, 615), (462, 615)]), 0, 8.4))
    p.append(part(P([(332, 322), (515, 352), (498, 440), (318, 412)]), 0, 8.6))
    # The renovated gallery box (the old Sherwood Auditorium) with its rooftop plant.
    p.append(part(P([(538, 448), (830, 362), (942, 748), (665, 826)]), 0, 11.5))
    p.append(part(P([(700, 560), (790, 535), (805, 590), (715, 615)]), 11.5, 12.8))
    # The glazed lobby and shop on Prospect Street, under its canopy.
    p.append(part(P([(665, 826), (942, 748), (998, 872), (735, 948)]), 0, 5.0))
    p.append(part(P([(650, 830), (942, 742), (1010, 880), (730, 962)]), 4.6, 5.2))
    # Axline Court and the galleries round it (Venturi Scott Brown).
    p.append(part(P([(890, 470), (1145, 420), (1150, 880), (998, 872), (942, 748)]), 0, 10.0))
    p.append(part(P([(855, 360), (960, 385), (1145, 390), (1145, 420), (890, 470)]), 0, 8.0))
    # The Gill house: two storeys, flat roofs, its front set back behind the courtyard on Prospect.
    p.append(part(P([(1145, 395), (1275, 385), (1380, 450), (1465, 450), (1465, 620), (1420, 620),
                     (1420, 748), (1150, 748)]), 0, 9.0))
    p.append(part(P([(1320, 455), (1460, 455), (1460, 545), (1320, 545)]), 9.0, 10.5))
    # The north end: event space, kitchen and the café pavilion with its arched front toward Prospect.
    p.append(part(P([(1420, 620), (1465, 620), (1465, 445), (1505, 445), (1590, 480), (1590, 750),
                     (1550, 750), (1420, 750)]), 0, 8.0))
    p.append(part(P([(1440, 740), (1555, 740), (1552, 830), (1448, 830)]), 0, 7.0))

    o = [P([(205, 975), (378, 1015), (400, 895), (665, 826), (735, 948), (998, 872), (1150, 880), (1150, 748),
            (1440, 748), (1448, 830), (1552, 830), (1555, 750), (1590, 750), (1590, 480), (1505, 445),
            (1465, 445), (1380, 450), (1275, 385), (1145, 390), (960, 385), (890, 215), (680, 270),
            (690, 345), (540, 380), (520, 350), (345, 315)])]
    return {
        'o': o,
        'p': p,
        'v': 294,      # looking WNW from Prospect Street at the lobby, the tall gallery and the Gill house
        'g': [
            '...#####...',
            '...#####...',
            '...#######.',
            '###########',
            '#######.#.#',
            '#######.#.#',
            '###########',
        ],
    }
