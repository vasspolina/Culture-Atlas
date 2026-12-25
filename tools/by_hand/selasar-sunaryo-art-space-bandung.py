"""Selasar Sunaryo Art Space, Jalan Bukit Pakar Timur 100, Dago Pakar, Bandung (Baskoro Tedjo with the artist
Sunaryo, designed from 1994, opened 1998; IAI Award 2002).

The art space is a group of buildings stepped down a wooded slope that falls west towards the Bandung valley. Drawn
here is only the main mass (Massa Utama), which holds the two main galleries, Ruang A on the upper level and Ruang B
below. One tall, blank wall runs north-south along its uphill (east) side and stands out past the roof at the south,
where the entrance path passes it. The gallery roof leans on that wall and slopes down to the west, with a flatter kick
at the eave, half of the Sundanese julang ngapak roof; its south edge over the entrance is cut at an angle, longest at
the wall. A small court with a tree splits the roof. Opposite the court, on the uphill side, a cross piece rises the
other way, from the wall up to its east end. The north gallery ends in glass on a small terrace closed by one
free-standing wall with a sloping top. The other buildings on the site are not drawn: Bale Tonggoh with its pale roof
to the north-east, the Ruang Sayap wing, the mushola, the shop, the cafe under its glazed roof and the amphitheatre.

Sources. Photographs: the south entrance front with the wall, the kicked roof and its slanted edge (figures 2, 9 and 15
of "Kajian Prinsip Arsitektur Kontemporer pada Elemen Fasad Galeri Seni Selasar Sunaryo", AGORA 20:2, 2022, and
Indonesia Design, 2017); the lawn east of the wall with the sloping cross piece (AGORA figure 10); the glazed north end
and the sloping wall beyond it (Indonesia Design). Aerial: Esri satellite view and the site's own block plan (AGORA
figure 1) give the roofs, the court, the cross piece and the terrace. Drawings: the south elevation (AGORA figure 16)
and the sections and roof plan in "Acculturation Variety of Sundanesse and Modern Architecture at Selasar Sunaryo Art
Space in Bandung" (RISA, UNPAR, 2019; figures 1, 8 and 11). OpenStreetMap way 731167227 gives the position and the west
and north sides; its pointed south end and its strip along the east side are open garden in the photographs.

Heights are scaled from the elevation and the sections, which carry no figures, on a roof about 9 m wide: upper floor
3.7 m above the floor of Ruang B, eave 6.6 m, roof 12 m at the wall, wall 13.5 m, cross piece 8 to 12 m. Still
estimated: those heights to within about a metre, the link across the court and the height of the north wall. The slope
is not drawn: everything stands on the level of Ruang B, although the entrance is on the upper level. The open space
under the roof at the entrance is drawn solid.

Frame: `along` runs north up the range (bearing 358); `out` runs east (bearing 88); the origin is the record's pin, by
the south-west corner.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(358, lat, lon)
    part = h.part
    W = 268  # the gallery roof falls toward the west, the valley side
    p = []

    def lean(ring, base, top, roof):
        p.append(part(s.ring(ring), base, top, roof, 'skillion'))
        p[-1][5] = W

    # Ruang B, the lower gallery level, with the terrace at the north end.
    p.append(part(s.box(0.8, 37.5, 2.6, 15.0), 0, 3.7))
    # The ground floor under the slanted south end of the roof.
    p.append(part(s.ring([(0.8, 6.0), (-2.4, 15.0), (0.8, 15.0)]), 0, 3.7))
    # Ruang A: the south roof, cut at an angle over the entrance, and the north roof. Each has its kick at the eave.
    lean([(-0.1, 8.6), (-2.4, 15.0), (19.4, 15.0), (19.4, 8.6)], 3.7, 12.0, 4.1)
    lean([(0.8, 6.0), (-0.1, 8.6), (19.4, 8.6), (19.4, 6.0)], 3.7, 7.9, 1.3)
    lean([(22.7, 8.6), (22.7, 15.0), (29.2, 15.0), (29.2, 8.6)], 3.7, 12.0, 4.1)
    lean([(22.7, 6.0), (22.7, 8.6), (29.2, 8.6), (29.2, 6.0)], 3.7, 7.9, 1.3)
    # The low link across the court, beside the wall; the rest of the court is open.
    p.append(part(s.box(19.4, 22.7, 11.5, 15.0), 3.7, 6.5))
    # The free-standing wall with the sloping top, across the terrace from the glazed north end.
    lean([(33.0, 5.5), (33.5, 5.5), (33.5, 15.0), (33.0, 15.0)], 3.7, 11.0, 4.6)
    # The tall blank wall along the east side, standing out past the roof at the south.
    p.append(part(s.box(-3.6, 30.8, 15.0, 15.7), 0, 13.5))
    # The cross piece on the uphill side, rising away from the wall.
    lean([(18.9, 15.7), (18.9, 20.9), (23.3, 20.9), (23.3, 15.7)], 0, 12.0, 4.0)

    o = [s.ring([(0.8, 2.6), (0.8, 6.0), (-2.4, 15.0), (-3.6, 15.0), (-3.6, 15.7), (18.9, 15.7), (18.9, 20.9),
                 (23.3, 20.9), (23.3, 15.7), (30.8, 15.7), (30.8, 15.0), (37.5, 15.0), (37.5, 2.6)])]

    # Its mark: the entrance front from the south, the roof rising to the tall wall.
    g = ['.........#.',
         '........##.',
         '......####.',
         '....######.',
         '..########.',
         '###.....##.',
         '..#.###.##.',
         '..#.###.##.',
         '..#.###.##.']

    return {'o': o, 'p': p, 'v': 80, 'g': g}
