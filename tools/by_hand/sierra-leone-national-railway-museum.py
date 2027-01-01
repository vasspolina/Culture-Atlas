"""Sierra Leone National Railway Museum, Cline Town, Freetown: two sheds of the former workshops of the Sierra Leone
Government Railway (closed in 1974), where the kept locomotives and coaches were restored from 2004; opened in 2005.

Two long gabled sheds side by side, their gable ends to the forecourt on the south, the door under the NATIONAL RAILWAY
MUSEUM board in the eastern one; a low aisle along the west side, flat-roofed rooms at the south-west corner, and a
lower range along the east side that runs further south. From photographs of the forecourt front with the museum's
board and station name boards (the museum's own page facebook.com/sierraleonerailwaymuseum, traveladventures.org) and
of the hall inside (visitsierraleone.org, tourism.gov.sl), OpenStreetMap's outline (way 307686732, named National
Railway Museum) and Esri World Imagery, which shows the same roofs. No height is published. The sheds' eaves (7 m) and
ridge (9.8 m) are read from people at the door in the forecourt photographs and from the coaches under the trusses
inside; the aisle (4.5 m), the corner rooms (3.5 m) and the east range (5 m and 6 m) are estimates from the same two
photographs, where they show only in part, and from the aerial view.
The frame is at the record's pin, inside the eastern shed: `along` runs east by south across the sheds, `out` south
towards the forecourt.
"""


def draw(h):
    s = h.site(95)
    p = []
    for a0, a1, o1 in ((-15.0, -1.45, 11.7), (-1.45, 12.1, 9.9)):                # the two sheds
        p += [h.part(s.box(a0, a1, -25.9, o1), 0, 7.0),
              h.part(s.box(a0, a1, -25.9, o1), 7.0, 9.8, 2.8, 'gabled')]
    p += [h.part(s.box(-24.7, -15.0, -19.7, 13.6), 0, 4.5),                       # west aisle
          h.part(s.box(-26.7, -21.0, 13.6, 20.1), 0, 3.5),                        # rooms at the south-west corner
          h.part(s.box(-21.0, -14.5, 11.7, 16.6), 0, 3.5),
          h.part(s.box(12.1, 25.9, -25.9, 9.9), 0, 5.0),                          # east range
          h.part(s.box(12.2, 26.0, 9.9, 24.0), 0, 6.0)]
    mark = ['...........',
            '...#....#..',
            '..###..###.',
            '.####.#####',
            '###########',
            '###########',
            '####.##.###',
            '####.##.###']
    o = [s.ring([(-26.7, 20.1), (-21.0, 20.1), (-21.0, 16.6), (-14.5, 16.6), (-14.5, 11.7), (-1.45, 11.7), (-1.45, 9.9),
                 (12.2, 9.9), (12.2, 24.0), (26.0, 24.0), (26.0, 9.9), (25.9, -25.9), (-15.0, -25.9), (-15.0, -19.7),
                 (-24.7, -19.7), (-24.7, 13.6), (-26.7, 13.6)])]
    return {'o': o, 'p': p, 'v': 5, 'g': mark}
