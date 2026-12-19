"""Detroit Institute of Arts, 5200 Woodward Avenue (Paul Philippe Cret with Zantzinger, Borie and Medary, 1923-27;
south wing 1966 and north wing 1971 by Gunnar Birkerts; both wings refaced in white marble by Michael Graves and
SmithGroup, 2007).

Sources: OpenStreetMap's footprint (relation 1553447, one block at 11.73 m and 3 levels), which matches the Esri
aerial closely and is kept as the outline; the aerial for where the roofs lie (the tiled hipped roof of the Great Hall,
the glass hipped skylights of Rivera Court and Kresge Court, the green copper roof north of the Great Hall, the flat
wings and the south wing's court); and Wikimedia Commons photographs of the Woodward front ("Detroit institute of arts,
esterno 01", "DetroitInstituteoftheArts2010A/B", "Detroit Institute of Arts July 2018 1"). Published: the dates,
architects and materials (Wikipedia), the 11.73 m height (OpenStreetMap). Estimated: everything else. The entrance
pavilion's width (about 18.5 m) and height (about 13 m over the entrance terrace) come from people standing in front
of it; the terrace is taken as 2.5 m above the street, which puts the side ranges' cornice at OSM's 11.7 m. The Great
Hall's ridge reaches about the pavilion's top in the photographs. The wings cast shadows in the aerial about as long
as the Cret range's but look a little lower from Woodward, so they are put just under its cornice (11.5 m); the rear
block casts a longer shadow onto the drive beside it (14 m).

`along` runs up Woodward Avenue (north-north-west, bearing 333) from the south wing to the north wing; `out` runs away
from the avenue (east-north-east). The pin is at (0, 0), by Rivera Court. The Cret front stands at out = -52.6 from
along = -58.7 to 35.3; its middle axis (entrance, Great Hall, Rivera Court) is along = -12.
"""


def draw(h):
    s = h.site(333, 42.35951, -83.06452)
    part = h.part
    box = s.box
    p = []
    # The Cret building: the marble front range along Woodward and the galleries behind it, at the cornice.
    p.append(part(box(-58.7, 35.3, -52.6, -12.5), 0, 11.7))
    p.append(part(box(-38.0, 35.3, -12.5, 21.4), 0, 11.7))
    # The entrance pavilion: three arches under a tall attic, standing forward of the range.
    p.append(part(box(-21.3, -2.7, -57.5, -44.0), 0, 15.5))
    # The Great Hall behind it, its long axis running back from the entrance, under a tiled hipped roof.
    p.append(part(box(-24.5, -1.5, -44.0, -11.4), 0, 16.5, 4.0, 'hipped'))
    # Rivera Court behind the Great Hall, and Kresge Court to the south: courts under glass hipped skylights.
    p.append(part(box(-21.0, -3.0, -10.0, 16.0), 0, 14.5, 2.8, 'hipped'))
    p.append(part(box(-45.7, -25.7, -45.7, -20.0), 0, 14.0, 2.3, 'hipped'))
    # North of the Great Hall: the hall under a green copper hipped roof.
    p.append(part(box(1.0, 25.0, -37.0, -18.6), 0, 15.0, 3.0, 'hipped'))
    # The rear block on the east side, behind Rivera Court (the auditorium end of the Cret building), taller than the
    # galleries round it.
    p.append(part(box(-38.0, 11.6, 21.4, 50.5), 0, 14.0))
    # The north wing (1971): a flat box set back from the avenue, a low strip along its front, and a short link to
    # the Cret range.
    p.append(part(box(35.3, 44.0, -9.0, 21.4), 0, 11.0))
    p.append(part(box(44.0, 86.9, -7.7, 49.6), 0, 11.5))
    p.append(part(box(85.0, 90.4, 13.4, 27.1), 0, 11.5))
    p.append(part(box(52.2, 66.9, -10.9, -7.7), 0, 6.0))
    # The south wing (1966): a flat box set back from the avenue, with an open court in its north-east corner.
    p.append(part(box(-113.1, -58.7, -12.5, 20.0), 0, 11.5))
    p.append(part(box(-58.7, -38.0, -12.5, 20.0), 0, 11.5))
    p.append(part(box(-113.1, -55.6, 20.0, 48.8), 0, 11.5))
    p.append(part(box(-55.6, -38.0, 20.0, 29.7), 0, 11.5))
    p.append(part(box(-55.6, -38.0, 43.8, 48.8), 0, 11.5))
    p.append(part(box(-43.0, -38.0, 29.7, 43.8), 0, 11.5))
    # The ground it stands on: OpenStreetMap's outline (relation 1553447), in along/out, with its court.
    outer = [(-37.9, 47.8), (-61.3, 48.0), (-61.3, 49.6), (-67.4, 49.5), (-79.4, 49.3), (-83.5, 49.4), (-109.8, 48.8),
             (-109.6, 24.4), (-113.1, 24.2), (-113.1, 11.3), (-112.5, 11.3), (-112.5, -7.6), (-91.8, -6.8),
             (-91.7, -10.5), (-91.6, -12.5), (-77.3, -12.3), (-77.3, -9.2), (-61.9, -9.1), (-61.8, -7.6),
             (-59.4, -7.6), (-59.5, -9.1), (-58.1, -9.1), (-58.7, -52.7), (-25.9, -52.6), (-25.9, -58.2),
             (-0.4, -57.8), (2.0, -57.5), (2.0, -52.3), (34.9, -51.7), (36.1, -51.7), (35.2, -10.2), (35.1, -8.3),
             (34.5, -8.2), (34.4, -6.8), (36.9, -6.7), (36.7, -8.0), (52.2, -7.7), (52.2, -10.9), (66.9, -10.5),
             (66.8, -5.3), (85.3, -4.9), (85.0, 13.5), (90.4, 13.4), (90.4, 27.1), (86.8, 27.0), (86.9, 49.8),
             (43.5, 49.4), (43.7, 21.5), (23.7, 21.4), (23.6, 28.6), (15.9, 28.5), (15.6, 25.3), (12.0, 25.1),
             (11.6, 51.6), (-35.6, 51.0), (-35.7, 50.0), (-37.9, 49.9)]
    court = [(-55.4, 29.7), (-42.9, 29.8), (-43.0, 43.8), (-55.6, 43.6)]
    # Its mark: the Woodward front, the arched pavilion and its attic between the two lower marble ranges.
    mark = ['..#######..',
            '..#######..',
            '..#######..',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    # Seen from Woodward Avenue: the camera looks east-north-east at the entrance front.
    return {'o': [s.ring(outer), s.ring(court)], 'p': p, 'v': 63, 'g': mark}
