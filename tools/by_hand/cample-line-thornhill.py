"""CAMPLE LINE, Cample Mill, Cample (Closeburn parish, near Thornhill, Dumfriesshire): a contemporary art space,
open since 2016, in a two-storey red sandstone range of former millworkers' cottages. The range belongs to the
Cample Mill group, late 18th century, listed Category B (HES LB4001). Its own page says it is in "a building that was
once part of row of millworkers cottages". By the organisation rule only the building the record occupies is drawn.
The whitewashed three-storey mill to its east and the corrugated shed to its south-east are not drawn.

Identification: CAMPLE LINE's photographs 'Cample Mill, featuring CAMPLE LINE' and 'Cample-Line-Exterior' (2019
uploads on campleline.org.uk) show a two-storey range of red sandstone rubble with ashlar margins: four bays of
sash windows, a glazed entrance door and a second door, and a slate gabled roof. Behind it stands the whitewashed mill
front with its column of boarded hoist doors. The HES listing puts that hoist on the mill's west side, so the cottage
stands west of the mill and faces west. The red corrugated shed shows to the right (south-east). That is OpenStreetMap
way 1254302298 (12.6 by 8.3 m, ridge running north-north-west), immediately west of the mill (way 1254302299). The
Rosser1954 Commons photograph 'Closeburn Mill, Cample' shows the gable of a red sandstone range at the left edge,
the same building. The Esri aerial view shows a slate gabled roof there with its ridge running north-south.
No figures are published. Heights are estimated from the photographs: the entrance door about 2.1 m, the eaves about
5.2 m, a roof of about 35 degrees, so the ridge about 8.2 m, with end stacks. Plan positions are OSM's.

The record's pin (55.222, -3.745) is about 0.85 km south-west, near Trigony House. The building is at 55.22953,
-3.73355.

Frame: `along` runs north-north-west (bearing 347) along the west front, from its south corner. `out` runs east,
into the building. The range spans along 0 to 12.6, out 0 to 8.3.
"""


def draw(h):
    s = h.site(347, 55.2294651, -3.7335867)
    P = h.part
    parts = [
        # the two-storey cottage range, slate gabled roof, ridge along the front
        P(s.box(0, 12.6, 0, 8.3), 0, 8.2, 3.0, 'gabled'),
        # end stacks on the two gables
        P(s.box(0.0, 0.9, 3.5, 4.8), 6.5, 9.2),
        P(s.box(11.7, 12.6, 3.5, 4.8), 6.5, 9.2),
    ]
    o = [s.box(0, 12.6, 0, 8.3)]
    g = [
        '..#.....#..',
        '..#.....#..',
        '.#########.',
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.........#',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#...#.#.#',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 77, 'g': g}
