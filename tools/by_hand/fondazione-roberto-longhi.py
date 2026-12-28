"""Fondazione Roberto Longhi, Villa Il Tasso, Via Benedetto Fortini 30, Florence: a plain two-storey villa across the north end of its plot, a small
belvedere on its roof, a long narrow wing behind and the library, with round windows and a hipped south end, at the far end.

Place: OpenStreetMap maps the villa by name and number 30 of the street, about 385 m south of the record's pin.
Measured, from Tuscany's open data: the plan (building survey, 2011) and the roofs (1 m surface model, 2021). Heights count from the entrance court,
67.2 m above the sea. Villa: eaves 8 on the court and 7.5 on the street side, ridge 10.1; belvedere 11.9. Long wing: eaves 8.4, ridge 9.6. Library:
eaves 8.7, ridge 10.3; the garden climbs behind, so that only about 4.3 m of its walls stand clear at the south end.
Photographs seen: the court front through the gate (ilgiornaledellarte.com, thearkofgrace.com), the library's south end and both its long sides
(fondazionelonghi.it and press). Estimated: the reach of the eaves, 0.9 m, and the slope of the belvedere's roof.

Frame: h.site(74, 43.75605, 11.2784): `along` runs east on the court front, `out` south, away from the court.
"""


def draw(h):
    s = h.site(74, 43.75605, 11.2784)
    E, S, W, N = 74, 164, 254, 344

    def lean(pts, base, high, low, falls):
        q = h.part(s.ring(pts), base, high, high - low, 'skillion')
        q[5] = falls
        return q
    villa = [(-3.3, -7.1), (11.2, -7.1), (12.1, .2), (12.2, 8.8), (5.5, 9.2), (-2.9, 9.2)]
    wing = [(-2.9, 9.2), (5.5, 9.2), (6.4, 11.9), (6.8, 23.4), (5.9, 29.9), (-2.1, 29.9)]
    library = [(-5.6, 29.9), (5.9, 29.9), (4.5, 40.1), (3, 50.7), (-5.1, 51.9)]
    return {
        'o': [s.ring(villa), s.ring(wing), s.ring(library)],
        'p': [h.part(s.ring([(-3.3, -7.1), (4.6, -7.1), (4.6, 9.2), (-2.9, 9.2)]), 0, 8),
              h.part(s.ring([(4.6, -7.1), (11.2, -7.1), (12.1, .2), (12.2, 8.8), (4.6, 9.2)]), 0, 7.6),
              lean([(-4.2, -8), (4.6, -1), (4.6, 9.6), (-3.8, 9.6)], 7.9, 10.1, 8, W),
              lean([(4.6, -1), (12.1, -8), (13, .2), (13.1, 9.6), (4.6, 9.6)], 7.4, 10.1, 7.5, E),
              lean([(-4.2, -8), (12.1, -8), (4.6, -1)], 7.8, 10.1, 7.9, N),
              # belvedere
              h.part(s.box(2.1, 5.1, -.1, 2.8), 9, 11.3),
              h.part(s.box(1.6, 5.6, -.6, 3.3), 11.2, 11.9, .6, 'pyramidal'),
              h.part(s.ring(wing), 0, 8.4),
              h.part(s.ring([(-3.8, 9.6), (7.4, 9.6), (7.6, 23.4), (6.8, 29.9), (-3, 29.9)]), 8.3, 9.6, 1.2, 'gabled'),
              h.part(s.ring(library), 0, 8.7),
              lean([(-6.4, 29.5), (.2, 29.5), (-.9, 47), (-6, 52.8)], 8.6, 10.3, 8.7, W),
              lean([(.2, 29.5), (6.8, 29.5), (3.9, 51.5), (-.9, 47)], 8.6, 10.3, 8.7, 82),
              lean([(-.9, 47), (3.9, 51.5), (-6, 52.8)], 8.6, 10.3, 8.7, 156)],
        'v': 198,
        'g': ['....###....',
              '....#.#....',
              '###########',
              '#.........#',
              '#.#..#..#.#',
              '#.........#',
              '#.........#',
              '#.#.##..#.#',
              '#.#.##..#.#',
              '###########'],
    }
