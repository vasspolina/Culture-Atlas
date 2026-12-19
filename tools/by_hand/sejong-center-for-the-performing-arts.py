"""Sejong Center for the Performing Arts, 175 Sejong-daero, Seoul (Eom Deok-mun, 1974-78; opened 14 April 1978).

Granite halls under deep, overhanging eaves, after the main hall and the yard of a hanok, on the west side of Sejong-daero
facing Gwanghwamun Square. From photographs on Wikimedia Commons: the front from the square ("Sejong Center (세종문화회관) -
panoramio - 골뱅이.jpg", 2010), the south-east corner and its stair ("Night view of the Sejong Center in May 2025.jpg"),
the north side from across the avenue ("Sejong Center and MOFA along Sejong-daero in 2020.jpg"), the view up the avenue
("Sejong-daero, Seoul.jpg") and the night view from above, from the south ("Nightview of the Gwanghwamun Square 2024.jpg").
Published: the date, the floor area (53,202 m2), six storeys above ground and three below. No height is published: the
heights are estimates scaled from the 73 m width of the front in the photograph from the square: the square columns
to about 19 m, the eave's fascia from 24 to 30 m on the Grand Theater, the stage tower behind it to about 42 m, the
south hall's eave to 24 m. The 2022-26 rebuilding plan (conditionally approved Oct 2026) has not begun; the 1978 building
is drawn.

The footprints are OpenStreetMap's (ways 223158436 Grand Theater, 223158439 Chamber Hall, 543729862 Sejong Gallery),
which fit the photographs: the Grand Theater's square front block, the stage house behind it, the south hall (M Theater
and Chamber Hall) set back behind the gallery and the stair up to the yard between the halls. `along` runs north up
the avenue, with the front; `out` runs east, toward the avenue; the pin, on the Grand Theater, is the origin. The front
columns stand at out = 60, the gallery's front at out = 63.
"""


def draw(h):
    s = h.site(359.4, 37.57261, 126.9756)
    part = h.part
    box = s.box
    p = []
    # The Grand Theater: the walled hall behind the colonnade, and its colonnade of nine square columns on the front.
    p.append(part(box(-34, 31, -10, 55), 0, 19.0))
    for i in range(9):
        a = -25 + 7 * i
        p.append(part(box(a - 1.2, a + 1.2, 59.5, 62.0), 0, 19.0))
    # The granite pylon with its relief at the south-east corner, standing at the head of the stair.
    p.append(part(box(-41, -30, 50, 62.5), 0, 21.0))
    # The yard's level along the south side, and the four columns that stand on it.
    p.append(part(box(-41, -34, 18, 50), 0, 5.0))
    for o in (22, 29, 36, 43):
        p.append(part(box(-39.5, -37.1, o - 1.2, o + 1.2), 5.0, 19.0))
    # The beam over the columns, the band of brackets, and the eave's deep fascia with the flat roof inside it.
    p.append(part(box(-41, 33, -10, 62.5), 19.0, 22.0))
    p.append(part(box(-43, 35, -12, 64.5), 22.0, 24.0))
    p.append(part(box(-45, 37, -14, 66.5), 24.0, 30.0))
    # The stage house behind, and the fly tower that stands over the roof.
    p.append(part(box(-48, 27, -61, -10), 0, 24.0))
    p.append(part(box(-32, 18, -45, -12), 24.0, 42.0))
    # The stair up from the square to the yard between the halls, in three flights.
    p.append(part(box(-68, -41, 53, 62.5), 0, 1.7))
    p.append(part(box(-68, -41, 44, 53), 0, 3.4))
    p.append(part(box(-68, -41, 35, 44), 0, 5.0))
    # The south hall (M Theater, Chamber Hall): its walls, its eave set back behind the gallery, its stage box.
    p.append(part(box(-98, -44, -8, 20), 0, 19.0))
    p.append(part(box(-100, -42, -10, 22), 17.0, 19.0))
    p.append(part(box(-102, -40, -12, 24), 19.0, 24.0))
    p.append(part(box(-80, -50, -10, 4), 24.0, 30.0))
    # The front range beside the stair, with its terrace on top, and the Sejong Gallery on the corner.
    p.append(part(box(-75, -41, 20, 35), 0, 12.0))
    p.append(part(box(-104, -75, 20, 33.5), 0, 12.0))
    p.append(part(box(-104, -68, 33.5, 63), 0, 16.0))
    # The ground the halls cover, as OpenStreetMap outlines them.
    grand = [[126.976309, 37.572251], [126.976299, 37.57291], [126.97545, 37.572897], [126.975452, 37.572844],
             [126.975168, 37.57284], [126.975168, 37.572855], [126.974907, 37.572851], [126.974913, 37.572584],
             [126.974992, 37.572585], [126.974995, 37.572482], [126.974932, 37.572481], [126.974939, 37.572178],
             [126.975247, 37.572182], [126.975325, 37.572184], [126.975483, 37.572185], [126.975482, 37.572249],
             [126.975873, 37.572255], [126.975874, 37.572242], [126.976309, 37.572251]]
    south = [[126.976, 37.571671], [126.975999, 37.571939], [126.975981, 37.571939], [126.975876, 37.571939],
             [126.975874, 37.572242], [126.975873, 37.572255], [126.975482, 37.572249], [126.975483, 37.572185],
             [126.97549, 37.571668], [126.976, 37.571671]]
    gallery = [[126.975999, 37.571939], [126.976, 37.571671], [126.976318, 37.571674], [126.976308, 37.571942],
               [126.976199, 37.57194], [126.976198, 37.572], [126.97598, 37.572], [126.975981, 37.571939],
               [126.975999, 37.571939]]
    # Its mark: the front as seen from the square, the heavy eave over the row of columns.
    mark = ['###########',
            '###########',
            '.#########.',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.#########.']
    # Seen from the avenue's far side to the north-east, as in the photographs: the front and the north wall.
    return {'o': [grand, south, gallery], 'p': p, 'v': 255, 'g': mark}
