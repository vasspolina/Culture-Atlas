"""Museo Provincial de Bellas Artes Emilio Pettoruti, Avenida 51 no. 525, La Plata: the former Cine Guemes, taken over for
the museum by a provincial law of 1959, with a closed ground floor and a glass front above it that steps up in the middle.

The province's page on the museum's history names the cinema. The press photographs of the May 2026 reopening show the
whole front with the museum's name across it. The lot is not on OpenStreetMap; it is read off Esri's aerial pictures
(2019 to 2026, good to about 1.5 m), and its 20.5 m along the avenue agree with the 20.3 m scaled from a passer-by in
the photograph. The same passer-by gives the heights of the front: glass from 4 m, 9.4 m at the sides, 10.4 m in the
middle. The hall behind is seen only from above; its height (9 m) is an estimate, kept just under the front.
`along` runs north-east up the avenue (bearing 48), `out` runs south-east to it, both from the record's pin.
"""


def draw(h):
    s = h.site(48, -34.913722, -57.947703)
    p = []

    def b(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    A, B = -1.6, 18.9
    b(A, B, -15.0, 8.8, 9.0)                    # the cinema hall
    b(A, B, 8.8, 13.2, 4.0)                     # the ground floor
    b(A, B, 8.8, 13.6, 9.4, 4.0)                # the glass front, a little forward
    b(A + 4.9, B - 4.2, 8.8, 13.6, 10.4, 9.4)   # its taller middle
    b(-0.6, 14.6, 13.2, 15.0, 4.2, 3.6)         # the long canopy
    mark = ['..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.########..',
            '######.#.##',
            '######.#.##']
    # Seen from the avenue, a little from the south: the camera looks north-north-west.
    return {'o': [s.box(A, B, -15.0, 13.6)], 'p': p, 'v': 335, 'g': mark}
