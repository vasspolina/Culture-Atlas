"""Musée Ariana, avenue de la Paix, Geneva: built between 1877 and 1884 by Émile Grobéty and Jacques-Élysée Goss for
Gustave Revilliod (German and French Wikipedia), a long two-storey palace crossed by an oval hall under a dome.

The plan is OpenStreetMap's outline; every height is measured on swisstopo's swissSURFACE3D and swissALTI3D (2019, 0.5 m
grid, height above ground): roof terrace 16 m, balustrade 17 m, skylights to 18.4 m, dome 26.6 m. The skylights were
placed on swisstopo's and Esri's aerial photographs, and the round front checked against one photograph on Wikimedia
Commons (Ariana Museum Geneva.jpg). The finial's height is an estimate; the back was seen only from above.
`along` runs with the long side towards the north-north-east (bearing 22.3), `out` runs from the round front to the back.
"""
import math


def draw(h):
    s = h.site(22.3, 46.2254, 6.1388)
    b, part = s.box, h.part

    def oval(r, o0, o1, a=2.0):
        """A ring with two round ends, `r` its half width, from out o0 to out o1."""
        t = [math.pi * i / 12 for i in range(13)]
        return s.ring([(a + r * math.cos(x), o1 - r + r * math.sin(x)) for x in t] + [(a - r * math.cos(x), o0 + r - r * math.sin(x)) for x in t])

    bay = s.ring([(-6.8, -7.0), (-6.5, -10.8), (-5.4, -13.2), (-3.1, -15.3), (0.2, -16.8), (2.2, -17.0), (5.3, -16.4), (7.6, -15.0), (9.5, -13.1), (10.6, -10.5), (10.6, -7.0)])
    top = s.ring([(-7.4, -7.0), (-7.1, -11.0), (-5.8, -13.6), (-3.4, -15.9), (0.1, -17.4), (2.2, -17.6), (5.5, -17.0), (8.0, -15.5), (10.0, -13.4), (11.2, -10.7), (11.2, -7.0)])
    p = [
        # The two wings, the roof terrace and the balustrade round it.
        part(b(-28.7, -6.8, -7.6, 15.0), 0, 15.9),
        part(b(10.4, 32.7, -7.5, 15.3), 0, 15.9),
        part(b(-30.2, -28.6, 0.0, 7.4), 0, 17.6),
        part(b(32.6, 34.0, 0.2, 7.8), 0, 17.6),
        part(b(-29.0, -6.8, -7.9, -7.1), 14.8, 17.0),
        part(b(-29.0, -6.8, 14.5, 15.3), 14.8, 17.0),
        part(b(-29.0, -28.2, -7.9, 15.3), 14.8, 17.0),
        part(b(10.4, 33.0, -7.8, -7.0), 14.8, 17.0),
        part(b(10.4, 33.0, 14.8, 15.6), 14.8, 17.0),
        part(b(32.2, 33.0, -7.8, 15.6), 14.8, 17.0),
        # The middle, with its round front, cornice, name stone and steps, and the straight front at the back.
        part(b(-7.0, 10.6, -7.6, 16.8), 0, 16.2),
        part(b(-7.2, 10.8, 15.6, 17.0), 14.8, 18.9),
        part(bay, 0, 16.2),
        part(top, 15.0, 16.6),
        part(b(-0.6, 4.6, -17.4, -16.2), 16.6, 18.8),
        part(b(-2.4, 6.6, -20.4, -16.4), 0, 1.2),
        part(s.arc(2.0, 16.8, 0.0, 4.6, 0, 180, 12), 0, 2.4),
        # The oval dome: its drum, then the curve in steps as measured, the ridge light and the finial.
        part(oval(7.2, -15.2, 13.0), 16.2, 18.6),
        part(oval(6.8, -14.8, 12.6), 18.6, 20.0),
        part(oval(6.1, -14.1, 11.9), 20.0, 21.6),
        part(oval(5.2, -13.2, 11.0), 21.6, 23.0),
        part(oval(4.1, -12.0, 9.8), 23.0, 24.2),
        part(oval(2.9, -10.6, 8.4), 24.2, 25.3),
        part(oval(1.7, -9.2, 7.0), 25.3, 26.0),
        part(oval(0.8, -8.0, 5.8), 26.0, 26.8),
        part(s.circle(2.0, -7.4, 0.3, 8), 26.8, 29.6),
    ]
    # The glazed skylights, hipped, in rows along both wings.
    for a0, a1, o0, o1 in ((-27.0, -8.6, -5.6, -0.8), (-27.4, -9.4, 2.6, 6.0), (-27.4, -9.6, 8.6, 13.0),
                           (20.0, 31.4, -5.8, -0.8), (12.2, 18.8, -6.0, -3.0), (11.6, 19.6, -2.0, 1.4), (11.8, 30.8, 2.6, 6.0), (11.8, 31.0, 8.6, 13.0)):
        p.append(part(b(a0, a1, o0, o1), 15.9, 18.4, 1.6, 'hipped'))
    outline = s.ring([(32.7, -7.5), (32.7, 0.2), (34.0, 0.2), (34.0, 7.8), (32.7, 7.8), (32.6, 15.3), (10.4, 15.3), (10.4, 16.8), (-7.1, 16.8),
                      (-7.0, 15.0), (-28.7, 15.0), (-28.7, 7.4), (-30.2, 7.4), (-30.2, 0.0), (-28.7, 0.0), (-28.7, -7.7), (-6.8, -7.6),
                      (-6.5, -10.8), (-5.4, -13.2), (-3.1, -15.3), (0.2, -16.8), (2.2, -17.0), (5.3, -16.4), (7.6, -15.0), (9.5, -13.1), (10.6, -10.5), (10.6, -7.5)])
    # The round front under the dome, between two wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 112, 'g': mark}
