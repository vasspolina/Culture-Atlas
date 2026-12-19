"""New National Theatre Tokyo, 1-1-1 Hon-machi, Shibuya, beside Tokyo Opera City at Hatsudai (Takahiko Yanagisawa /
TAK Architects, competition 1986, opened October 1997).

A long low block, 197 m by 95 m, between Opera-dori (south-west) and Opera City's glazed galleria (north-east), which
holds three theatres: the Opera Palace (1,814 seats, a four-sided stage with side and rear stages), the Playhouse
(about 1,000 seats) and The Pit below ground. At its south-east end, towards Koshu-kaido, a white stone frame stands
round a glazed entrance court and a sunken water garden: on the Opera-dori side the frame's upper band oversails the
entrance on one round pillar, and the end wall facing the avenue has a large square opening, with the theatre's name
along its top. North-west of it the white band runs on along Opera-dori over a two-storey glazed wing with planted
roofs; behind rise the opera house's auditorium, its stage tower and rear stage, the roof monitors over the foyers,
and at the north-west end the Playhouse, a fan-shaped auditorium in front of its own stage tower.

Sources: the views from Opera-dori and from the corner at Koshu-kaido (Wikimedia Commons, "New National Theatre,
Tokyo 2010.jpg", "New National Theatre 201904a.jpg" to "201904c.jpg", "2024 Tokyo Opera City.jpg",
"Shinkokuritsugekujyo.jpg"); the GSI seamless aerial photograph and an Esri aerial for the roofs; OpenStreetMap's
outline (relation 8110598), which is kept as the ground; PLATEAU's survey (MLIT, via the plateau-lod2-mvt tiles),
which gives the building one measured top of 43.1 m and leaves the entrance court and the water garden open.
Published: 5 storeys above ground and 4 below, 43.1 m at the top (the opera stage tower). Plan positions of the
auditoria, stage towers, monitors and courts are read from the aerial photograph. Estimated from the photographs, by
the scale of people and the 2-storey glazed wing (OpenStreetMap: 12.8 m, which fits): the white frame and band 21 m,
the band's soffit over the entrance 15.5 m, the glazed wing 13 m, the opera auditorium 30 m, the rear stage 28 m, the
Playhouse stage tower 33 m and its auditorium 24 m; that the 43.1 m tower is the box behind the opera auditorium is
read from the photographs, where it alone stands well above the band.

`along` runs north-west (bearing 323) along the Opera-dori front from the south corner at Koshu-kaido; `out` runs
north-east, into the building, so the Opera-dori front is at out = 0 (the glazed wing to -19.6), the galleria side at
out = 94 and the end wall to Koshu-kaido at along = 0 to 5. The pin stands on the opera house, near its rear stage.
"""

TOP = 21.0           # the white frame and the band along Opera-dori
SOFFIT = 15.5        # the underside of the band over the entrance

# OpenStreetMap's outline of the building (relation 8110598) in metres along and out of the south corner, without its
# two courts, which are left open here (the entrance court is a glass roof below the frame, the garden is sunk).
OUTLINE = [(0.0, 0.0), (17.8, -0.3), (17.3, -12.3), (22.8, -12.5), (22.8, -0.3), (32.8, -0.6), (32.9, -10.4),
           (61.6, -10.7), (61.9, -19.5), (72.4, -19.6), (72.4, -21.0), (77.9, -20.8), (77.9, -19.3), (157.0, -19.8),
           (157.0, -15.5), (163.7, -15.3), (164.0, -19.7), (187.0, -19.9), (186.7, -15.0), (193.8, -14.9), (193.7, -0.9),
           (196.9, -0.9), (196.9, 29.6), (194.3, 29.6), (194.5, 58.9), (191.0, 59.0), (191.8, 93.8), (189.8, 94.2),
           (3.4, 94.1), (-0.4, 94.8)]
COURT = [(121.1, -13.6), (145.2, -13.8), (145.1, -0.6), (121.3, -0.4)]
GARDEN = [(14.2, 30.0), (34.7, 29.6), (34.8, 88.6), (14.7, 88.7)]

# The curved front of the opera auditorium's foyer and of the Playhouse, as OpenStreetMap maps them.
OPERA_CURVE = [(49.6, 33.7), (45.9, 40.8), (43.6, 49.2), (42.6, 57.1), (43.1, 66.7), (44.9, 73.4), (50.0, 85.2)]
PLAYHOUSE_CURVE = [(136.1, 20.0), (141.2, 14.6), (148.4, 9.9), (156.1, 7.1), (163.9, 6.3), (171.2, 7.1), (178.8, 10.3),
                   (185.5, 15.4), (190.3, 21.4)]


def draw(h):
    s = h.site(323, 35.681544, 139.686223)
    part = h.part
    p = []
    # The white frame at the south-east end. The end wall to Koshu-kaido: a corner pier, then a bridge across the
    # entrance court with the big square opening above it, then a solid wall in front of the sunken garden.
    p.append(part(s.box(0, 5, 0, 4), 0, TOP))
    p.append(part(s.box(0, 5, 4, 24), 8.5, 11.5))
    p.append(part(s.box(0, 5, 4, 24), 19.0, TOP))
    p.append(part(s.box(0, 5, 24, 94.5), 0, TOP))
    # Along Opera-dori: the band over the entrance on its round pillar, and the lower sign block at the corner.
    p.append(part(s.box(5, 35, 0, 4), SOFFIT, TOP))
    p.append(part(s.circle(22, 2, 1.2, 16), 0, SOFFIT))
    p.append(part(s.box(5, 16, 0, 5), 0, 13.5))
    # Between the entrance court and the garden, and on the galleria side of the garden.
    p.append(part(s.box(5, 35, 24, 30), 0, TOP))
    p.append(part(s.box(5, 35, 88.7, 94.3), 0, TOP))
    # The entrance court's glass roof, under the frame.
    p.append(part(s.box(5, 35, 4, 24), 14.5, 15.5))
    # The body behind: the lower roofs on the galleria side and round the stages, at about 16 m.
    p.append(part(s.ring([(35, 0), (121.3, -0.4), (145.1, -0.6), (193.7, -0.9), (196.9, -0.9), (196.9, 29.6),
                          (194.3, 29.6), (194.5, 58.9), (191.0, 59.0), (191.8, 93.8), (35, 94.2)]), 0, 16.0))
    # The two-storey glazed wing along Opera-dori, with planted roofs, either side of the light court.
    p.append(part(s.ring([(32.9, -10.4), (61.6, -10.7), (61.9, -19.5), (72.4, -19.6), (72.4, -21.0), (77.9, -20.8),
                          (77.9, -19.3), (121.1, -19.5), (121.2, 0), (32.9, 0)]), 0, 13.0))
    p.append(part(s.ring([(145.2, -19.7), (157.0, -19.8), (157.0, -15.5), (163.7, -15.3), (164.0, -19.7),
                          (187.0, -19.9), (186.7, -15.0), (193.8, -14.9), (193.7, 0), (145.1, 0)]), 0, 13.0))
    # The white band runs on north-west along Opera-dori over the wing, and round the garden's north-west side.
    p.append(part(s.box(35, 82, 0, 36), 0, TOP))
    p.append(part(s.box(35, 42, 36, 94.2), 0, TOP))
    # The foyer roof with the row of six monitors behind the band's north-west end.
    p.append(part(s.box(82, 121, 0, 20), 0, 18.0))
    for i in range(6):
        a = 84.0 + 4.8 * i
        p.append(part(s.box(a, a + 2.6, 1, 19), 18.0, 25.0))
    # The opera house: the curved foyer front, the auditorium, the proscenium, the stage tower (the top of the
    # building, 43.1 m), the side stages and the rear stage.
    p.append(part(s.ring(OPERA_CURVE + [(50.0, 87.5), (50.0, 33.7)]), 0, 22.0))
    p.append(part(s.box(50, 71, 38, 87.5), 0, 30.0))
    p.append(part(s.box(71, 82, 42, 85), 0, 33.0))
    p.append(part(s.box(82, 107, 44, 86), 0, 43.1))
    p.append(part(s.box(71, 107, 18, 44), 0, 24.0))
    p.append(part(s.box(82, 135, 86, 94), 0, 24.0))
    p.append(part(s.box(107, 135, 52, 86), 0, 28.0))
    # The Playhouse at the north-west end: its fan-shaped auditorium towards Opera-dori, its stage tower behind, and
    # the stage's back-house towards the galleria; the glazed foyer in front on Opera-dori.
    p.append(part(s.ring(PLAYHOUSE_CURVE + [(190.3, 24), (136.1, 24)]), 0, 24.0))
    p.append(part(s.box(150, 180, 22, 60), 0, 33.0))
    p.append(part(s.box(150, 180, 60, 82), 0, 26.0))
    p.append(part(s.box(145.2, 193.7, -15, 0), 0, 18.0))
    o = s.ring(OUTLINE)
    # Its mark on the map: the view from the corner at Koshu-kaido: the stage tower above the long white band, which
    # stands over the glazed wing, the entrance on its pillar, the sign block and the corner pier.
    mark = ['..###......',
            '..###......',
            '###########',
            '###########',
            '###.#.....#',
            '###.#.###.#',
            '###.#.###.#',
            '###.#.###.#']
    # Seen from the south corner, as in the photographs: the camera looks north-north-east along the Opera-dori front
    # towards Opera City's tower, with the frame's end wall on the right.
    return {'o': [o, s.ring(COURT), s.ring(GARDEN)], 'p': p, 'v': 15, 'g': mark}
