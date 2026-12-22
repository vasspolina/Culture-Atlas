"""Selasar Sunaryo Art Space, Jalan Bukit Pakar Timur 100, Dago Pakar, Bandung (Baskoro Tedjo with the artist
Sunaryo, designed from 1994, opened 1998; IAI Award 2002).

The art space is a group of buildings stepped down a wooded slope that falls west towards the Bandung valley. Drawn
here is only the main mass (Massa Utama), which holds the two main galleries, Ruang A on the upper level and Ruang B
below. It is a long range running roughly north-south. Along its uphill (east) side stands one tall, blank white wall
that runs past the volumes at both ends. The gallery roof leans on that wall and slopes down to the west, with a
flatter kick at the eave. The paper reads this as half of the Sundanese julang ngapak roof, built in a modern way.
A small court with a tree splits the roof about halfway along, and a lower strip runs along the back of the wall.
The south end is cut at an angle, off the main axis. The other buildings on the site are not drawn: the Ruang Sayap
wing, the mushola, the shop, the cafe under its glazed roof to the south-west and the amphitheatre.

Sources: OpenStreetMap way 731167227 (the outline, untagged; the gallery node named Selasar Sunaryo Art Space stands
at its south-west corner); the Esri satellite view (the long dark roof, the spine of the wall, the court gap, the
strip behind it); the drawings in "Acculturation Variety of Sundanesse and Modern Architecture at Selasar Sunaryo
Art Space in Bandung" (RISA, UNPAR, 2019): the site section (Gambar 1), the 3D sketch and upper plan of the main mass
(Gambar 7, 8) and the roof sketch (Gambar 9). No photograph of the building could be fetched (Wikimedia was rate
limited). Published: the two gallery levels, the tall wall and the one-sided julang ngapak roof. Estimated: every
height. Ruang B is about 4.5 m to the upper floor. The roof eave is about 6.4 m and rises to about 12 m at the wall.
The wall is about 13.5 m tall, taken from the section with no scale. The plan sizes come from the OSM outline and
the satellite view: the range is about 37 m long, the roofed galleries about 10 m wide, the strip behind the wall
about 3.5 m.

Frame: `along` runs north up the range (bearing 358); `out` runs east (bearing 88), from the line of the
OpenStreetMap west wall (out about 2) to its east side (out about 19); the origin is the record's pin, by the
south-west corner.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(358, lat, lon)
    part = h.part
    W = 268  # the gallery roof falls toward the west, the valley side
    p = []

    # Ruang B, the lower gallery level, under the whole range.
    p.append(part(s.box(1.5, 36.5, 2.6, 15.0), 0, 4.5))
    # The south end, cut at an angle off the axis.
    p.append(part(s.ring([(1.5, 2.6), (-4.6, 10.5), (1.5, 15.0)]), 0, 4.2))
    # Ruang A: two roofs leaning on the wall, split by the court.
    for a0, a1 in ((2.5, 17.5), (20.5, 35.5)):
        p.append(part(s.box(a0, a1, 5.2, 15.0), 4.5, 12.0, 5.6, 'skillion'))
        p[-1][5] = W
        # the flatter kick at the eave (julang ngapak)
        p.append(part(s.box(a0, a1, 2.4, 5.4), 5.6, 6.6, 0.8, 'skillion'))
        p[-1][5] = W
    # The court between the two roofs: a low glazed link over Ruang B.
    p.append(part(s.box(17.5, 20.5, 6.5, 15.0), 4.5, 6.8))
    # The north end: the stair and terrace block before the wall ends.
    p.append(part(s.box(35.5, 37.5, 3.5, 15.0), 0, 6.0))
    # The tall blank wall along the east side, running past the volumes at both ends.
    p.append(part(s.box(-0.5, 38.5, 15.0, 15.7), 0, 13.5))
    # A taller block behind the wall at the court (a cross piece on the satellite view).
    p.append(part(s.box(17.0, 21.0, 15.7, 19.2), 0, 7.0))
    # The lower strip behind the wall, on the uphill side.
    p.append(part(s.box(1.0, 17.0, 15.7, 18.8), 0, 4.0))
    p.append(part(s.box(21.0, 34.0, 15.7, 18.4), 0, 4.0))
    # The north-east corner of the outline, cut at an angle.
    p.append(part(s.ring([(34.0, 15.7), (34.0, 18.0), (38.5, 15.7)]), 0, 4.0))

    o = [[[107.6365345, -6.8582923], [107.6365399, -6.8586252], [107.6366163, -6.8586757], [107.6366981, -6.8586238],
          [107.636678, -6.8583282], [107.636623, -6.858275], [107.6365345, -6.8582923]]]

    g = ['........#..',
         '......###..',
         '.....####..',
         '...######..',
         '.########..',
         '##.######..',
         '...#.#.##..',
         '...#.#.##..',
         '...######..']

    return {'o': o, 'p': p, 'v': 80, 'g': g}
