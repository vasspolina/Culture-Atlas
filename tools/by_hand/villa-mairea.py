"""Villa Mairea, Pikkukoivukuja 20, Noormarkku (Alvar and Aino Aalto, for Maire and Harry Gullichsen, 1938-1939).

From the OpenStreetMap footprint (way 959169859, name 'Villa Mairea', 2 levels), the final ground plan on Wikimedia
Commons ("Esquema Espacios.jpg"), the 1939 aerial view ("Vista Aerea Villa Mairea.jpg"), the entrance front
("Villa Mairea Noormarkku.jpg", "Villa Mairea, Noormarkku, Finland.jpg"), the garden front seen from under the sauna
terrace ("Villa Mairea1.jpg") and a model of the studio ("Alvar Aalto,villa mairea model (424876503).jpg"). An L of two
storeys: the 14 m square living room (the one published figure, Wikipedia) on the south-west, the long dining and
service wing on the east, a covered terrace and the timber sauna closing the courtyard on the north; the kidney pool
(not drawn) lies in the angle. Over the living room the upper floor is set back behind a timber-faced terrace, and Maire
Gullichsen's wood-clad studio rises at the outer corner. The footprint is OSM's, which matches the plan. Every height is
an estimate from the photographs: ground floor 3.6 m (living room 4.0), parapet 7.2 m, studio 9.6 m, chimneys 9 m.
`along` runs north-north-west (bearing 335.5) up the service wing, from the entrance front (along = -21.5) to the
sauna; `out` runs east-north-east, from the garden side of the living room (out = -22.8) to the wing's east face (7.8).
"""


def draw(h):
    s = h.site(335.5)
    part = h.part
    p = []
    # The living room: one tall storey on the 14 m square, a terrace on its roof behind a timber parapet.
    p.append(part(s.ring([(-21.5, -22.5), (-13.9, -22.8), (-13.0, -26.6), (-6.3, -24.8), (-5.2, -7.7), (-21.5, -7.7)]), 0, 4.0))
    p.append(part(s.box(-21.5, -13.0, -15.0, -7.7), 4.0, 5.0))
    # The upper floor over the living room's courtyard half: children's rooms and guest rooms.
    p.append(part(s.box(-13.0, -5.2, -22.5, -7.7), 4.0, 7.2))
    # The studio at the outer corner, its south-west corner rounded, standing above the parapet.
    p.append(part(s.ring([(-13.0, -22.5), (-19.0, -22.5), (-20.6, -22.0), (-21.3, -20.8), (-21.5, -19.0), (-21.5, -15.0), (-13.0, -15.0)]), 4.0, 9.6))
    # The dining and service wing, two storeys to the north end of the house.
    p.append(part(s.box(-21.5, 9.1, -7.7, 7.8), 0, 7.2))
    # Chimneys on the wing.
    p.append(part(s.box(-7.5, -6.0, -3.5, -2.0), 7.2, 9.0))
    p.append(part(s.box(2.0, 3.5, 3.0, 4.5), 7.2, 9.0))
    # The entrance canopy on poles before the front, its free-form edge drawn as a rounded slab.
    p.append(part(s.ring([(-21.5, 0.0), (-24.5, 0.5), (-25.8, 2.5), (-25.5, 5.5), (-23.5, 7.2), (-21.5, 7.2)]), 2.7, 3.1))
    # The one-storey service range north of the wing, then the covered terrace's flat roof and the timber sauna.
    p.append(part(s.box(9.1, 16.2, -7.7, 0.2), 0, 3.4))
    p.append(part(s.box(16.2, 25.3, -8.0, 0.2), 2.6, 3.0))
    p.append(part(s.box(18.5, 25.3, -16.3, -8.0), 0, 3.4, 0.9, 'skillion'))
    # The ground the house covers, as OpenStreetMap outlines it.
    o = s.ring([(-21.5, -22.5), (-13.9, -22.8), (-13.0, -26.6), (-6.3, -24.8), (-5.2, -7.7), (16.2, -7.8), (16.2, -16.2),
                (25.2, -16.3), (25.3, 0.2), (9.1, 0.2), (9.1, 7.8), (-16.6, 7.8), (-21.4, 7.7)])
    # Its mark: the entrance front, the studio standing at the left, the long white wing, the canopy at the right.
    mark = ['##.........',
            '##.........',
            '##.###.#...',
            '###########',
            '###########',
            '###########',
            '.......####',
            '###....#..#',
            '###....#..#']
    # Seen from the south-south-west: the entrance front, the studio corner and the garden side together.
    return {'o': [o], 'p': p, 'v': 10, 'g': mark}
