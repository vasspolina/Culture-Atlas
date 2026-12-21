"""Pinacoteca de Sao Paulo, Praca da Luz 2 (Ramos de Azevedo and Domiziano Rossi, 1897 to 1900, for the Liceu de Artes
e Oficios, never finished: the brick was never rendered; renovated by Paulo Mendes da Rocha, 1993 to 1998).

OpenStreetMap outlines the building well (way 231110974, its bays and the projecting portico) but stands it as one block
of 20.1 m. Here the outline is kept and stands as a brick block to the cornice, about 16 m (three floors, estimated);
over its four ranges the red tiled hipped roofs seen in the aerial views, ridges near the mapped 20.1 m; the four corner
pavilions a little higher; the white portico on the Avenida Tiradentes front; and in the middle the flat glass roofs
Mendes da Rocha laid over the two courts and the central hall, where the dome was planned and never built. Sources: the
Portuguese Wikipedia article (three floors, two inner courts, central hall, skylights of steel and laminated glass,
walkways), and Nelson Kon's photographs on ArchDaily (Tiradentes front, Praca da Luz front, park side, two aerials).
Published: the outline and the 20.1 m (OpenStreetMap); estimated: the cornice, roof and pavilion heights, the range depth
(12 m, the width of the corner pavilions in the outline) and the court and hall positions.

`along` runs north-north-east (bearing 16) down the Avenida Tiradentes front, from the Praca da Luz end (along = -41) to
the north end (along = 38); `out` runs east-south-east, toward the avenue (the portico at out = 24 to 30); the park
(Jardim da Luz) side lies at out = -29.
"""


def draw(h):
    s = h.site(16, -23.534274, -46.633916)
    part = h.part
    outline = [h.mapped['o'][0]] if h.mapped else [s.ring([
        (37.7, -26.4), (38.0, -16.7), (37.0, -15.9), (37.1, 13.0), (37.9, 13.6), (37.9, 23.1), (36.0, 24.7),
        (26.3, 24.8), (25.2, 23.7), (12.3, 23.7), (12.5, 27.3), (11.5, 28.2), (4.7, 28.2), (4.6, 29.8), (-7.6, 29.9),
        (-7.7, 28.4), (-14.4, 28.6), (-15.5, 27.4), (-15.6, 23.8), (-28.8, 24.1), (-28.8, 24.8), (-39.8, 24.8),
        (-40.8, 23.1), (-40.8, 14.3), (-40.1, 13.3), (-40.1, -15.6), (-40.9, -16.4), (-40.7, -25.9), (-39.5, -27.1),
        (-28.4, -27.0), (-28.3, -26.4), (-15.8, -26.3), (-15.7, -28.5), (12.5, -28.8), (12.6, -26.6), (25.7, -26.6),
        (26.1, -27.5), (36.3, -27.6)])]
    cornice = 16.0
    # The brick block, to the cornice; its courts are roofed over, so the whole outline stands.
    p = [[outline, 0, cornice, 0, '', None, 0]]
    # The tiled hipped roofs over the four ranges, 12 m deep.
    for box in ((-40.0, 37.0, 12.5, 24.5),     # the Tiradentes range
                (-40.0, 37.0, -27.0, -15.0),   # the park range
                (-40.0, -28.5, -27.0, 24.5),   # the Praca da Luz range
                (25.5, 37.0, -27.0, 24.5)):    # the north range
        p.append(part(s.box(*box), cornice, 20.1, 4.1, 'hipped'))
    # The middle blocks of the two long fronts, a bay forward of the ranges.
    p.append(part(s.box(-15.5, 12.3, 23.5, 28.2), cornice, 19.0, 3.0, 'hipped'))
    p.append(part(s.box(-15.7, 12.5, -28.4, -26.0), cornice, 19.0, 3.0, 'hipped'))
    # The four corner pavilions, a little higher, each under its own hipped roof.
    for a0, a1 in ((-40.8, -28.8), (26.0, 38.0)):
        for o0, o1 in ((13.3, 24.8), (-27.3, -15.8)):
            p.append(part(s.box(a0, a1, o0, o1), 0, 21.5, 3.5, 'hipped'))
    # The white portico on the Avenida Tiradentes front, flat-topped, standing above the cornice.
    p.append(part(s.box(-7.6, 4.6, 23.5, 29.9), 0, 19.5))
    # The glass roofs: the two courts, and the central hall between them, a little higher.
    p.append(part(s.box(-28.5, -12.0, -15.0, 12.5), cornice, 16.6))
    p.append(part(s.box(9.0, 25.5, -15.0, 12.5), cornice, 16.6))
    p.append(part(s.box(-12.0, 9.0, -15.0, 12.5), cornice, 17.6))
    # Its mark: the Tiradentes front, corner pavilions, the long brick ranges and the portico in the middle.
    mark = ['....###....',
            '##..###..##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the Avenida Tiradentes, looking west-north-west, the Praca da Luz end on the left.
    return {'o': outline, 'p': p, 'v': 300, 'g': mark}
