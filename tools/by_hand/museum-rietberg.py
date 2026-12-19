"""Museum Rietberg, Zurich: Villa Wesendonck (Leonhard Zeugheer, 1853-57) and the Smaragd glass pavilion (Alfred Grazioli
and Adolf Krischanitz, 2004-07) over the underground extension.

Sources: OpenStreetMap's outlines of Villa Wesendonck (way 149868376), the Smaragd (way 149868429) and the glazed canopy
between them (way 1079606569), which match the swisstopo SWISSIMAGE aerial; photographs of the garden front from the
Rieterpark lawn (Wikimedia Commons, "Rieterpark - Villa Wesendonck 2011-08-15 16-13-44 ShiftN.jpg", "Zürich Villa
Wesendonck 01.jpg", "Museum Rietberg & Villa Wesendonck 2011-08-15 16-20-26 ShiftN.jpg"). Published: the villa's
footprint (about 1,543 m2 with its wings), the extension two floors and over 12 m deep, almost all of it underground, so
only the glass foyer pavilion stands above ground. Estimated from the photographs, scaled by the loggia's width in the
outline (10.4 m): the main block's cornice at about 11 m under a low hipped roof, the central loggia block with its
balustrade at about 14 m, the single-storey wings with their terraces at about 6 m; the Smaragd about 5 m tall.

The villa is a two-storey Italianate block with a three-bay central block projecting front and back (columns below,
arches above, a balustrade on top), single-storey wings east and west, and the glazed canopy at the west wing.
The Smaragd is the narrow green glass box 15 m west of the villa. Park-Villa Rieter and Villa Schönberg are not drawn.
`along` runs east along the garden front from the pin (on the Smaragd); `out` runs south, toward the lawn and the lake.
"""


def draw(h):
    s = h.site(86.3, 47.35892, 8.52974)
    part = h.part
    p = []
    # The main block: two storeys to the cornice, a low hipped roof.
    p.append(part(s.box(28.0, 51.0, -10.9, 14.3), 0, 0.9))
    p.append(part(s.box(28.0, 51.0, -10.9, 14.3), 0.9, 13.4, 2.4, 'hipped'))
    p.append(part(s.box(27.6, 51.4, -11.3, 14.7), 10.4, 11.0))          # the cornice
    # The central block, projecting to the garden (south) and to the entrance (north), with its balustrade.
    p.append(part(s.box(34.1, 44.5, -12.3, 17.3), 0, 12.6))
    p.append(part(s.box(33.8, 44.8, -12.6, 17.6), 12.6, 13.2))          # its cornice
    p.append(part(s.box(34.1, 44.5, -12.3, 17.3), 13.2, 14.0))          # the balustrade
    # The steps down from the loggia to the lawn.
    p.append(part(s.box(35.0, 43.6, 17.3, 20.3), 0, 1.0))
    # The single-storey wings with roof terraces: the west wing (the old winter garden) and the narrow east wing.
    p.append(part(s.box(17.3, 28.0, -5.9, 13.6), 0, 5.7))
    p.append(part(s.box(17.3, 28.0, -5.9, 13.6), 5.7, 6.4))
    p.append(part(s.box(51.0, 53.7, -10.9, 14.3), 0, 5.7))
    p.append(part(s.box(51.0, 53.7, -10.9, 14.3), 5.7, 6.4))
    # The glazed canopy on the west side of the west wing.
    p.append(part(s.box(13.8, 17.3, -0.9, 8.5), 3.2, 3.6))
    # The Smaragd: the green glass foyer pavilion over the underground galleries.
    p.append(part(s.box(-2.6, 1.8, -6.1, 13.2), 0, 5.0))
    # The ground covered: the villa as OpenStreetMap outlines it, the canopy and the pavilion.
    villa = s.ring([(17.3, -5.9), (28.0, -6.0), (27.9, -10.8), (33.9, -10.9), (33.9, -12.3), (44.8, -12.3), (44.8, -10.9),
                    (53.5, -10.9), (53.7, 14.3), (44.5, 14.4), (44.5, 17.3), (34.1, 17.3), (34.1, 14.5), (28.2, 14.5),
                    (28.2, 13.5), (17.4, 13.6), (17.4, 8.5), (13.8, 8.5), (13.8, -0.9), (17.3, -0.9)])
    o = [villa, s.box(-2.6, 1.8, -6.1, 13.2)]
    # Its mark: the garden front, the loggia block above the main block, the wings low on either side.
    mark = ['....###....',
            '...#####...',
            '..##.#.##..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Rieterpark lawn, as in the photographs: the camera looks north at the garden front.
    return {'o': o, 'p': p, 'v': 356, 'g': mark}
