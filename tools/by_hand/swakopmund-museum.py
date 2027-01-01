"""Swakopmund Museum, on the Strand below the lighthouse, by the Mole. Built on the site of the old harbour customs
shed and opened there in 1960; run by the Scientific Society Swakopmund.

From photographs of the entrance end with the word MUSEUM on the wall, the "Alte Brauereistube" cafe and the
lighthouse behind (de.wikipedia's article picture, travel pages), one of the long garden side behind the palms with
the same word over its door, and Esri's imagery at zoom 17 (nothing closer is published there). A long single-storey
flat-roofed hall. The plan is OpenStreetMap's outline (way 92440745, tagged as retail there; the white roof in the
imagery fills it), with the stepped bays of the garden side. The height is read from the entrance door in the
photographs: the wall is about two and a half doors high. The strip of high windows on the garden side is left out.
`along` runs east, `out` runs south, from the pin.
"""


def draw(h):
    s = h.site(90)
    ring = [(-32.7, -30.3), (30.3, 0.2), (29.0, 2.9), (22.7, 14.2), (15.2, 10.7), (12.7, 13.3), (7.6, 10.1),
            (4.1, 16.5), (-8.8, 10.3), (-11.9, 16.7), (-27.7, 8.9), (-25.9, 6.7), (-30.0, 5.0), (-26.2, -2.2),
            (-34.5, -6.9), (-39.6, -16.0)]
    p = [h.part(s.ring(ring), 0, 5.2)]
    mark = ['###########',
            '#.........#',
            '#.##.###..#',
            '#.##.###..#',
            '###########']
    # From the south-west, as in the photographs with the lighthouse behind.
    return {'o': [s.ring(ring)], 'p': p, 'v': 60, 'g': mark}
