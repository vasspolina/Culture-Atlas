"""Rova of Antananarivo: Manjakamiadana, the Queen's Palace, at the top of the royal hill. Jean Laborde's wooden palace
of 1839-40 was cased in stone by James Cameron in 1867-69: three storeys of arcades between four square corner towers,
under a steep slate roof. Burnt out in 1995, the stone shell was repaired and the roof rebuilt; it now holds the
museum.

Only the palace is drawn; the chapel, the wooden royal houses and the new arena in the compound are left out. The
outline is OpenStreetMap's (way 53057916, 45 x 33.5 m over the towers), which agrees with the low buildings round it
in Esri's aerial picture. Photographs seen (travel sites, each captioned as the Rova or Manjakamiadana): the north
end, the long side from the city, two corner views and one from the air. Published: 37 m to the ridge (the figure
given for the wooden palace). Read from a level photograph of the long side against the towers' mapped width (7.4 m):
walls and balustrade 26 m, towers 33.5 m with low caps to 36 m, roof 11 m. OpenStreetMap's own heights (15, 20, 25 m)
are too low.
`along` runs north-north-east (24.3 degrees) with the long sides; `out` runs east-south-east.
"""


def draw(h):
    s = h.site(24.3)
    part, box = h.part, s.box
    a0, a1, o0, o1, t = -35.1, 10.0, -26.2, 7.2, 7.4       # over the towers; tower side
    p = [
        part(box(a0 + 3.9, a1 - 2.2, o0 + 1.9, o1 - 2.2), 0, 26.0),                          # arcaded walls
        part(box(a0 + 7.4, a1 - 5.7, o0 + 5.4, o1 - 5.7), 26.0, 37.0, 11.0, 'hipped'),    # roof behind the balustrade
    ]
    for a in (a0, a1 - t):
        for o in (o0, o1 - t):
            p.append(part(box(a, a + t, o, o + t), 0, 36.0, 2.5, 'pyramidal'))               # corner towers
    outline = [(a0, o0), (a0 + t, o0), (a0 + t, o0 + 1.9), (a1 - t, o0 + 1.9), (a1 - t, o0), (a1, o0), (a1, o0 + t),
               (a1 - 2.2, o0 + t), (a1 - 2.2, o1 - t), (a1, o1 - t), (a1, o1), (a1 - t, o1), (a1 - t, o1 - 2.2),
               (a0 + t, o1 - 2.2), (a0 + t, o1), (a0, o1), (a0, o1 - t), (a0 + 3.9, o1 - t), (a0 + 3.9, o0 + t),
               (a0, o0 + t)]
    # The north end: two towers, three rows of arches, the roof between.
    mark = ['.....#.....',
            '##..###..##',
            '##.#####.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 204, 'g': mark}
