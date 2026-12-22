"""New Taipei City Art Museum, No. 300 Guanqian Road, Yingge (Kris Yao | Artech, completed 2023, opened 25 April 2025).

A long box wrapped in vertical aluminium tubes and round steel columns, the "reeds" of the competition scheme, their
tops ragged above the roof line. The box stands over a glazed ground floor and a plaza, with two small white boxes
pushed out of it: the second-floor lobby and the fifth-floor cafe. To the south-east, at the foot of the long face,
lies the Art Street (藝術街坊), a low maze of concrete walls, stairs and brick alleys stepping down to a creek.
OpenStreetMap maps the box (way 1153980337, 8 levels, 3 underground, about 104 by 38.5 m) and the Art Street
(way 1302656970, 2 levels) without heights; both outlines are kept here. The museum's other buildings on the
site (the dome art space and the small pavilions north-east of it) are left out.
Sources: ArchDaily's project page and its photographs (the south-east long face over the Art Street, the north-east
end at night with the entrance stair and canopy, a corner with the cantilevered white box), Architectural Record
(eight storeys, two double-height gallery floors, 72-ft column-free galleries, lobby on 2F, cafe on 5F), the
museum's site (3 floors below ground, 8 above, the main building and the Art Street).
Published: 8 storeys above ground, 32,641 m2. Estimated from the photographs: the glazed base 7 m, the tube-clad box
to 46 m with tube tops to 50 m, the lobby box 9 to 17 m, the cafe box 27 to 34 m, the Art Street walls 4 to 7 m.
Where the cafe box sits on the box is a guess from one cropped photograph.
`along` runs north-east (bearing 53) with the long faces, from the river end to the entrance end towards the
footbridge; `out` runs south-east, from the north-west long face (out -36.1) to the face over the Art Street (out 2.4)
and on across the Art Street. The pin stands just inside the south corner of the box.
"""

ART_STREET = [(-30.4, 23.2), (8.5, 52.7), (10.6, 49.9), (21.8, 58.4), (25.2, 54.0), (43.6, 68.0), (45.6, 65.3),
              (52.2, 70.3), (58.6, 61.8), (68.4, 69.4), (78.5, 56.2), (76.6, 54.7), (79.5, 50.9), (77.9, 49.6),
              (83.4, 42.4), (85.9, 39.1), (76.3, 31.7), (74.8, 33.6), (70.3, 30.2), (76.3, 22.3), (71.0, 18.2),
              (73.4, 15.0), (78.0, 8.9), (69.4, 2.4), (-14.6, 2.4)]
BOX = [(69.4, 2.4), (-14.6, 2.4), (-23.7, 2.4), (-23.7, 12.0), (-34.8, 12.0), (-34.8, -36.1), (69.4, -36.1)]

A0, A1, O0, O1 = -34.8, 69.4, -36.1, 2.4


def draw(h):
    s = h.site(53)
    part = h.part
    box = s.ring(BOX)
    art = s.ring(ART_STREET)
    p = []
    # The Art Street: low concrete walls and terraces, a few higher blocks on it.
    p.append(part(art, 0, 4.0))
    for a0, a1, o0, o1, top in ((0, 14, 8, 20, 7.0), (22, 34, 12, 26, 6.5), (40, 52, 8, 22, 7.0), (56, 68, 12, 28, 6.0),
                                (30, 44, 34, 48, 6.0), (58, 70, 38, 52, 5.5), (10, 20, 30, 40, 5.5)):
        p.append(part(s.box(a0, a1, o0, o1), 0, top))
    # The low block at the south corner, and the glazed ground floor under the box, set in from the tubes.
    p.append(part(s.box(-34.8, -23.7, 2.4, 12.0), 0, 5.0))
    p.append(part(s.box(A0 + 3, A1 - 3, O0 + 3, O1 - 3), 0, 7.0))
    # The tube-clad box, lifted over the base.
    p.append(part(s.box(A0, A1, O0, O1), 7.0, 46.0))
    # The tube tops standing above the roof, as a thin ragged rim.
    for a0, a1, top in ((A0, A0 + 30, 50.0), (A0 + 30, A0 + 64, 48.5), (A0 + 64, A1, 50.0)):
        p.append(part(s.box(a0, a1, O0, O0 + 1.2), 46.0, top))
        p.append(part(s.box(a0, a1, O1 - 1.2, O1), 46.0, top))
    p.append(part(s.box(A0, A0 + 1.2, O0, O1), 46.0, 49.0))
    p.append(part(s.box(A1 - 1.2, A1, O0, O1), 46.0, 49.0))
    # The second-floor lobby box, pushed out over the Art Street near the entrance end.
    p.append(part(s.box(44, 58, O1, O1 + 6), 9.0, 17.0))
    # The fifth-floor cafe box, cantilevered at the river end of the north-west face.
    p.append(part(s.box(A0 + 4, A0 + 18, O0 - 7, O0), 27.0, 34.0))
    # The entrance stair and canopy at the north-east end, towards the footbridge.
    p.append(part(s.box(A1, A1 + 12, -24, -6), 0, 4.0))
    p.append(part(s.box(A1, A1 + 8, -26, -4), 7.0, 8.0))
    # Its mark: the long face, the box of reeds over its base and the Art Street walls.
    mark = ['#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '...........',
            '##.#.##.###',
            '###########']
    # Seen from the south-east, over the Art Street, as in the photographs: the camera looks north-west.
    return {'o': [box, art], 'p': p, 'v': 323, 'g': mark}
