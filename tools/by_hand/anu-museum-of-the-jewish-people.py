"""ANU - Museum of the Jewish People (formerly Beit Hatfutsot), Tel Aviv University campus, Ramat Aviv (Eli Gvirtzman
with Isaac Yashar, design from a 1960s competition, front wing finished by 1969, opened 15 May 1978; new wing 2016,
renewed and reopened 2021).

A brutalist stone box: the main exhibition hall, a blind block clad in stone panels, held up over a recessed glazed
ground floor. On the west it faces Schreiber Square across a flight of steps, with a deep portico of square columns under
the hall; a lower stone block with the museum's inscription stands forward of it to the north and a stair tower closes
it to the south. North of the hall a narrow dark glass tower rises above the roof beside lower dark-glazed and stone
wings. On the east, towards the Einstein lawn, the hall overhangs a set-back ground floor.

Sources: photographs on Wikimedia Commons ("ANU - Museum of the Jewish People, February 15, 2026.jpg", "Beth
Hatefutsoth3.JPG", "Tel Aviv University Diaspora Museum.jpg" and "TAU ANU 01.jpg" from the square on the west; "TAU ANU
03.jpg" and "Tel Aviv-Yafo P1100470" from the south-west; "Beth Hatefutsoth2.JPG", "PikiWiki Israel 6869" and "ANU
museum.jpg" from the east lawn), Esri satellite imagery for the roof plan, and OpenStreetMap's outline (way 48071619),
which is right in shape: the satellite picture sits about 11 m west and 4 m south of the mapped campus here, and every
position below is taken in the mapped frame. Published: the architects and dates only. Estimated from the photographs
(people on the steps for scale): the hall's top at 22 m, its soffit at 8.5 m, the inscribed west block at 13 m, the stair
tower at 24.5 m, the glass tower at 27 m, the dark link north of the hall at 17 m, the north wings at 11 to 12 m. The glass tower's place is read from the views
from the square and its shadow on the roof below; the tower and the north wings are the least certain parts.

The frame is set at the pin with bearing 0: `along` runs north up the west front, `out` runs east, both in metres.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    # The hall's recessed ground floor (glazed on the east, the portico's back wall on the west): an L, since the portico
    # stands open in the south-west corner under the hall.
    p.append(part(s.ring([(-52.7, 1.2), (-52.7, 27.0), (4.0, 27.0), (4.0, -9.0), (-29.7, -9.0), (-29.7, 1.2)]), 0, 8.5))
    # The hall: one blind stone box over the whole, overhanging the ground floor on the east and the portico on the west.
    p.append(part(s.box(-52.7, 4.0, -9.0, 30.0), 8.5, 22.0))
    # On the roof: the plant enclosure and the white fins that crown the west front.
    p.append(part(s.box(-47.0, -3.0, -3.0, 16.0), 22.0, 24.5))
    # The portico: its canopy beam just ahead of the hall's face, and two free square columns.
    p.append(part(s.box(-51.0, -30.5, -12.0, -9.0), 7.0, 8.5))
    for a in (-44.5, -36.5):
        p.append(part(s.box(a - 0.6, a + 0.6, -11.2, -10.0), 0, 7.0))
    # The stair tower at the south-west corner, rising a little above the hall.
    p.append(part(s.box(-60.0, -52.7, -6.0, 2.0), 0, 24.5))
    # The inscribed stone block forward of the hall to the north of the portico, as far as the square.
    p.append(part(s.box(-29.7, 4.0, -30.7, -9.0), 0, 13.0))
    # North of the hall: the dark-clad link with its rounded east end, below the hall's top.
    p.append(part(s.ring([(4.0, -14.0), (4.0, 30.0), (10.4, 30.4), (14.0, 28.6), (18.6, 26.0), (21.0, 22.0), (21.0, -14.0)]), 0, 17.0))
    # The narrow dark glass tower that stands above the roof at the north end of the hall.
    p.append(part(s.box(5.0, 15.0, -14.0, -5.0), 0, 27.0))
    # The dark-glazed north-west wing on the square, and the lower stone north wing.
    p.append(part(s.box(4.0, 33.0, -30.7, -14.0), 0, 12.0))
    p.append(part(s.ring([(21.0, -14.0), (21.0, 17.5), (46.8, 17.5), (46.8, -10.5), (33.1, -10.5), (33.1, -14.0)]), 0, 11.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[34.805672, 32.113526], [34.805373, 32.113526], [34.805371, 32.113733], [34.805151, 32.113733], [34.805037, 32.113732],
         [34.805035, 32.114025], [34.805037, 32.114187], [34.805035, 32.114297], [34.805247, 32.114298], [34.805249, 32.114362],
         [34.805248, 32.114421], [34.805546, 32.114419], [34.805545, 32.114169], [34.805636, 32.114167], [34.805682, 32.114094],
         [34.80568, 32.113966], [34.805676, 32.113766], [34.805673, 32.113614], [34.805672, 32.113526]]
    # Its mark: the west front from the square, the glass tower on the left, the blind hall over the columned portico,
    # the inscribed block forward of it, the stair tower on the right.
    mark = ['.#.........',
            '.#........#',
            '.##########',
            '.##########',
            '###########',
            '####......#',
            '####.#..#.#',
            '####.#..#.#',
            '###########']
    # Seen from Schreiber Square, as in the photographs: the camera looks east, a little north, at the portico.
    return {'o': [o], 'p': p, 'v': 80, 'g': mark}
