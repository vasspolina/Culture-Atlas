"""National Galleries of Scotland: the Scottish National Gallery on the Mound, Edinburgh, the organisation's main
building (now "National Galleries Scotland: National"). William Henry Playfair, foundation stone 1850, opened 1859;
interior remodelled by W. T. Oldrieve after 1912. The record is the organisation; its pin (55.950885, -3.195612) falls
inside this building, in the central block (Wikipedia gives 55.95083, -3.19556).

Sources: OpenStreetMap as building_models.py wrote it (assets/buildings/national-galleries-of-scotland.json: the outline,
the body, the central block, the four end porticoes and 32 columns, all at 9 to 14 m), English Wikipedia (cruciform plan,
Ionic order, hexastyle porticoes on the higher central block of the east and west sides, porticoes at the north and south
ends), and Wikimedia Commons photographs: "Scottish National Gallery - aerial - 2025-04-19 01" (the east side from over
Princes Street Gardens) and "National Gallery of Scotland 2005-08-07" (the south end and west side from the Mound).
The plan is OpenStreetMap's, which agrees with both photographs, copied in below in metres (to 0.1 m) so the file does
not read its own output.

Published: the plan form, the order and the column counts (six on each side of the central block; at each end two
tetrastyle pedimented porches with two columns in antis between them, as mapped and photographed). Estimated from the
photographs, scaled on the 13 m width of the hexastyle portico: terrace 1 m; columns to 10 m; cornice of the wings 11.5 m
with the balustrade to 12.5 m; glazed roof lanterns behind it to 14.5 m; portico pediments to 15 m; the central block's
attic 16 m; the end pediments to 14 m. The garden-level galleries of 2004 and 2023 lie under the terrace and the bank on
the east side and are not drawn; neither is the Royal Scottish Academy to the north, a separate building.

Frame: origin at the pin; `along` runs 343 degrees (north-north-west, up the Mound towards Princes Street) with the long
axis; `out` runs to its right, east-north-east, towards Princes Street Gardens (out > 0 is the east side). The camera
looks west-south-west at the east front, the side seen from the gardens with the Castle behind.
"""

BODY = [(-35.5, -3.0), (-35.6, 2.2), (-37.8, 2.1), (-37.7, 5.3), (-35.6, 5.2), (-35.6, 12.8), (-9.5, 12.7),
        (-9.5, 14.4), (-6.7, 14.3), (-6.6, 17.1), (6.2, 17.1), (6.2, 14.4), (9.3, 14.4), (9.3, 12.5), (35.1, 12.4),
        (35.0, 4.9), (37.5, 4.9), (37.5, 2.0), (35.1, 2.1), (35.1, -3.2), (37.4, -3.2), (37.4, -6.2), (35.1, -6.2),
        (34.9, -13.6), (9.3, -13.5), (9.2, -15.6), (6.0, -15.6), (6.1, -18.4), (-6.8, -18.4), (-6.9, -15.5),
        (-9.7, -15.5), (-9.6, -13.6), (-35.6, -13.4), (-35.6, -5.8), (-37.8, -5.8), (-37.7, -3.0)]
OUTLINE = [(39.9, -13.7), (9.3, -13.5), (9.2, -15.6), (6.0, -15.6), (6.0, -21.2), (-6.9, -21.1), (-6.9, -15.5),
           (-9.7, -15.5), (-9.6, -13.6), (-40.6, -13.4), (-40.6, -5.8), (-37.8, -5.8), (-37.7, 5.3), (-40.5, 5.3),
           (-40.5, 12.8), (-9.5, 12.7), (-9.5, 14.4), (-6.7, 14.3), (-6.7, 19.9), (6.3, 19.8), (6.2, 14.4),
           (9.3, 14.4), (9.3, 12.5), (40.1, 12.4), (40.1, 4.9), (37.5, 4.9), (37.4, -6.2), (40.0, -6.2)]
COLUMNS = (
    [(a, 19.05) for a in (-5.95, -3.65, -1.4, 0.8, 3.0, 5.2)]          # east portico
    + [(a, -20.05) for a in (-5.95, -3.8, -1.6, 0.6, 2.8, 5.0)]        # west portico
    + [(-39.15, o) for o in (-12.2, -10.55, -8.7, -6.9, 6.4, 8.1, 9.9, 11.65)]   # south end porches
    + [(-36.7, o) for o in (-1.5, 0.9)]                                 # south end, in antis
    + [(38.65, o) for o in (-12.65, -10.85, -9.05, -7.35, 5.9, 7.7, 9.55, 11.3)]  # north end porches
    + [(36.2, o) for o in (-1.9, 0.5)]                                  # north end, in antis
)


def draw(h):
    s = h.site(343, 55.950885, -3.195612)
    P = h.part

    def across(p):
        p[6] = 1
        return p

    parts = [P(s.ring(OUTLINE), 0, 1)]                                  # the raised terrace and steps
    parts.append(P(s.ring(BODY), 0, 12.5))                              # walls, cornice and balustrade
    parts.append(P(s.box(-9.6, 9.3, -15.6, 14.4), 0, 16))               # the higher central block
    # glazed roof lanterns over the galleries, behind the balustrade
    for a0, a1 in ((-33, -12), (12, 33)):
        parts.append(P(s.box(a0, a1, -8, 8), 12.5, 14.5, 1.5, 'hipped'))
    # hexastyle porticoes on the central block, east and west: entablature and pediment (ridge running out)
    for o0, o1 in ((14.3, 19.9), (-21.2, -15.5)):
        parts.append(P(s.box(-6.9, 6.2, o0, o1), 10, 11.5))
        parts.append(across(P(s.box(-6.9, 6.2, o0, o1), 11.5, 15, 3.5, 'gabled')))
    # the four tetrastyle porches at the ends: entablature over the columns, pediment facing the end
    for a0, a1, b0, b1 in ((-40.5, -37.7, -40.5, -30), (37.5, 40.1, 30, 40.1)):
        for o0, o1 in ((-13.4, -5.8), (5.1, 12.7)):
            parts.append(P(s.box(a0, a1, o0, o1), 10, 11.5))
            parts.append(P(s.box(b0, b1, o0, o1), 11.5, 14, 2.5, 'gabled'))
    parts += [P(s.box(a - 0.55, a + 0.55, o - 0.55, o + 0.55), 1, 10) for a, o in COLUMNS]

    g = [
        '.....#.....',
        '....###....',
        '...#####...',
        '###########',
        '#.#######.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '###########',
        '...........',
    ]
    return {'o': [s.ring(OUTLINE)], 'p': parts, 'v': 253, 'g': g}
