"""Salzburg Museum in the Neue Residenz, Salzburg (begun 1588 for Archbishop Wolf Dietrich von Raitenau; the carillon
tower raised 1702).

Plan: OpenStreetMap's museum outline, the four wings round the north court. Heights: measured, from Austria's 1 m laser
surface model (BEV, ALS DSM 2023) above the squares at 424.2 m: eaves 20.5, ridges 23.3, the arcade and terrace
beside the tower 6, the tower's square shaft about 30, its lantern's top about 46. The steps between the tower's
stages are from the photographs of the museum and of salzburg.info. The museum is closed for building works until
2027; the new hall under the courts does not show and is left out, and so is the building's south half, round the
second court, which is not the museum. `along` runs east down Mozartplatz, `out` runs south up Residenzplatz.
"""


def draw(h):
    s = h.site(85, 47.7985, 13.0480)
    part = h.part
    p = []
    # Four wings, one roof line round the court.
    p.append(part(s.box(-38.4, -27.2, -22, 31), 0, 23.3, 2.9, 'gabled'))
    p.append(part(s.box(-6.1, 17, -21.9, 23.5), 0, 23.3, 2.9, 'gabled'))
    p.append(part(s.box(-38.4, 17, -22, -10.6), 0, 23.3, 2.9, 'hipped'))
    p.append(part(s.ring([(-30, 19.3), (17, 19.3), (17, 23), (6.3, 28.9), (-30, 28.8)]), 0, 23.3, 2.9, 'gabled'))
    # The terrace over the arcades beside the tower.
    p.append(part(s.box(-49, -38, 8.7, 21.1), 0, 6))
    p.append(part(s.box(-44.6, -38.2, 21, 33.9), 0, 6))
    # The tower: square shaft, octagon with round windows, the walk, the open bell lantern, dome and finial.
    a, o = -38.3, 2.3
    p.append(part(s.box(a - 6.1, a + 6.1, o - 6.5, o + 6.5), 0, 29.5))
    p.append(part(s.box(a - 6.6, a + 6.6, o - 7, o + 7), 29.5, 30.3))
    oct8 = lambda r: s.ring([(a + r * x, o + r * y) for x, y in ((1, .41), (.41, 1), (-.41, 1), (-1, .41), (-1, -.41), (-.41, -1), (.41, -1), (1, -.41))])
    p.append(part(oct8(5.4), 30.3, 36.2))
    p.append(part(oct8(5.9), 36.2, 37))
    p.append(part(oct8(3.3), 37, 42))
    p.append(part(oct8(4.1), 42, 42.7))
    p.append(part(oct8(3.9), 42.7, 45.6, 2.9, 'dome'))
    p.append(part(oct8(0.9), 45.4, 47.4, 1.4, 'dome'))
    out = s.ring([(-38.4, -22.1), (16.9, -21.8), (17, 23), (6.3, 28.9), (-26.5, 28.7), (-38.2, 33.9), (-44.6, 33.8), (-44.4, 21), (-49, 21),
                  (-48.9, 8.7), (-44.5, 8.7), (-44.4, -4.3), (-38.3, -4.2)])
    court = s.ring([(-6.1, -11.8), (-6.1, 19.4), (-27.2, 19.3), (-27.2, -10), (-19, -9.9), (-18.9, -11.8)])
    # Its mark: the long white block and the carillon tower at its right end.
    mark = ['.......###.',
            '......#####',
            '.......#.#.',
            '......#####',
            '......#####',
            '......##.##',
            '###########',
            '#.#.#.##.##',
            '###########',
            '#.#.#.##.##',
            '###########']
    # Seen from Mozartplatz and Residenzplatz, looking south-southeast at the corner with the tower behind it.
    return {'o': [out, court], 'p': p, 'v': 150, 'g': mark}
