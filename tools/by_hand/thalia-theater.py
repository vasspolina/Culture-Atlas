"""Thalia Theater, Alstertor / Gerhart-Hauptmann-Platz, Hamburg (Lundt & Kallmorgen, 1911-12; stage house rebuilt after
1945, house reopened 1960). The second stage in der Gaussstrasse (Altona) is a separate building and is not drawn.

Sources: OpenStreetMap way 27326725 (name "Thalia Theater", the ALKIS-based outline, kept as it is); Hamburg's LoD2-DE
building model (api.hamburg.de, lod2_hamburg), which puts the roofs at 20-23 m above the street and the highest roof,
about 24 m, in the strip at the back on Hinter der Markthalle; Esri World Imagery at zoom 19 for the roofs; the Commons
photographs "Hh-thalia.jpg", "Hamburg - Thalia Theater.jpg", "Thalia-Theater am Alstertor.jpg",
"Thalia theater - panoramio.jpg" (from the Alstertor / Raboisen corner), "Hamburg Thalia-Thetaer 2010.jpg" (from the
square corner) and "Thalia-Gerhard-Hauptmann-Platz.jpg" (the long side on the square).
What they show: on Alstertor a temple front of eight Ionic columns standing on a rusticated ground storey, under an
entablature and a low pediment, between two six-storey corner pavilions; the glass canopy over the doors; along the
square a long six-storey wing with a set-back top floor; behind the pediment a gabled roof over the auditorium; at the
back a flat-roofed stage house, 33 m by 22 m on the aerial view, with a smaller raised square (the fly loft) on it.
Published: the outline; the LoD2 roof heights (+/- 1 m). Estimated from the photographs: the ground storey (7.5 m),
the columns (to 20 m), the entablature (22.5 m), the pediment's apex (26.5 m), the pavilions (23 m), the stage house
(26 m, a little above the LoD2 figure, since nothing of it shows over the pediment from the street) and its cap.
`along` runs up the Alstertor front from the south corner on the square (0) to the corner of Raboisen (41); `out` runs
from that front back into the block, to the stage end at 56.5-61 m.
"""


def draw(h):
    s = h.site(319.5, 53.5518314, 9.9985403)
    part = h.part
    p = []
    # The wing along the square: six storeys, the top one set back.
    p.append(part(s.box(0, 11, 12, 56.5), 0, 19.0))
    p.append(part(s.box(0.8, 11, 12.8, 55.7), 19.0, 21.5))
    # The two corner pavilions on Alstertor, with low hipped roofs.
    p.append(part(s.box(0, 14.1, -0.2, 12), 0, 23.0, 1.5, 'hipped'))
    p.append(part(s.box(35.2, 41.2, 0.7, 14), 0, 23.0, 1.5, 'hipped'))
    # The wing along Raboisen, between the pavilion and the stage house.
    p.append(part(s.box(35.2, 41.2, 14, 56.6), 0, 21.5))
    # The temple front: the rusticated ground storey, eight columns, the entablature.
    p.append(part(s.box(14.1, 35.2, -1.9, 0), 0, 7.5))
    for i in range(8):
        p.append(part(s.circle(15.4 + i * 18.5 / 7, -1.0, 0.6, 12), 7.5, 20.0))
    p.append(part(s.box(14.1, 35.2, -1.9, 0), 20.0, 22.5))
    # Behind the columns the wall and the auditorium under the long gabled roof that the pediment closes.
    p.append(part(s.box(11, 35.2, 0, 35), 0, 22.5))
    p.append(part(s.box(14.1, 35.2, -1.9, 35), 22.5, 26.5, 4.0, 'gabled'))
    # The glass canopy over the doors.
    p.append(part(s.box(17.6, 32.2, -5.4, -1.9), 4.6, 5.3))
    # The stage house at the back, its fly loft, and the higher strip on Hinter der Markthalle.
    p.append(part(s.box(0, 41.2, 35, 56.6), 0, 21.5))
    p.append(part(s.box(5, 38, 35, 56.5), 21.5, 26.0))
    p.append(part(s.box(17, 26, 44, 52), 26.0, 27.5))
    p.append(part(s.box(16.5, 41.1, 56.4, 60.8), 0, 24.0))
    # The ground the building covers, as OpenStreetMap (ALKIS) outlines it, in metres along and out.
    outline = [(40.9, 56.6), (42.1, 55.6), (42.1, 50.4), (42.5, 50.4), (42.5, 45.7), (41.7, 45.7), (41.6, 38.5),
               (42.2, 38.5), (42.1, 34.2), (41.2, 34.2), (40.9, 13.9), (41.4, 13.9), (41.2, 0.7), (40.2, 0.7),
               (40.2, -1.0), (35.2, -0.9), (35.2, -2.1), (32.2, -2.0), (32.2, -5.6), (17.6, -5.4), (17.7, -1.9),
               (14.1, -1.9), (14.1, -0.2), (0.0, 0.0), (0.2, 12.9), (0.4, 12.9), (0.4, 14.3), (0.7, 34.9),
               (-0.6, 35.0), (-0.2, 56.5), (4.5, 56.5), (16.5, 56.3), (16.6, 61.0), (41.1, 60.6)]
    # Its mark: the temple front between the two pavilions, under the pediment.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '###########']
    # Seen from the corner of Alstertor and the square, as in the photographs: the camera looks north-east at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 35, 'g': mark}
