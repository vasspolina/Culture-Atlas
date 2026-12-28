"""Museum Pfalzgalerie Kaiserslautern (mpk), Museumsplatz 1: the former Palatine trade museum, a red sandstone building
in Renaissance style of 1875-80 (Carl Spatz), with a gallery wing behind it (the state's monument list names an extension
of 1953).

Measured: Rhineland-Palatinate's open LoD2 building model (DERPLP160000tPsv and tOFi): front range 65 by 13 m, eaves 17.1 m, ridge
20.1 m; end pavilions 13 and 11 m wide, standing 3 m forward; central pyramid 23.1 m; back wing 15 by 36 m, 22.1 m at the
top. The state's 20 cm aerial shows the back wing's true roofs. Photographs seen: mpk.de, kaiserslautern.de (from the
air), pfalzcard.de, rheinpfalz.de (from the air), museumsportal-rlp.de. Estimated: the central attic at 20.6 m, scaled
from the front photograph against the eaves; the terrace and stair, from the photographs and aerial; how the back wing's
22 m divides into a low roof (17.6 m), the raised gallery light with its hipped roof (22.4 m) and the darker box (19.5 m).
Left out: the pediment crest, balustrades, roof windows, the two small pyramid lights at the back, the white school wing at the
east end, and the grey-roofed link to the neighbour at the west end, which the model counts with the museum.

Frame: h.site(70.3, 49.4492, 7.76917): `along` runs east-north-east with the front, `out` runs south-south-east towards
Museumsplatz, in metres from the record's pin (which stands on the middle of the building).
"""


def draw(h):
    s = h.site(70.3, 49.4492, 7.76917)
    b = lambda *q: s.box(*q)
    P = [h.part(b(-33.5, 32, -5.9, 6.9), 0, 20.1, 3, 'gabled'),              # front range
         h.part(b(-39.7, -28.6, -8.6, 9.9), 0, 20.1, 3, 'hipped'),           # end pavilions
         h.part(b(26.5, 37.6, -7.9, 9.9), 0, 20.1, 3, 'hipped'),
         h.part(b(-8.7, 6.6, 5.9, 8.3), 0, 20.6),                            # middle of the front with its attic
         h.part(b(-8.7, -7.5, 2.5, 5.9), 0, 20.6),
         h.part(b(5.4, 6.6, 2.5, 5.9), 0, 20.6),
         h.part(b(-7.7, 6.6, -5.9, 5.9), 17, 23.1, 5.9, 'pyramidal'),
         # terrace and stair
         h.part(b(-8.7, -3.6, 8.3, 11.5), 0, 3),
         h.part(b(1.5, 6.6, 8.3, 11.5), 0, 3),
         h.part(b(-3.6, 1.5, 8.3, 10.6), 0, 3)]
    for i in range(6):
        P.append(h.part(b(-3.6, 1.5, 10.6 + i * 1.15, 10.6 + (i + 1) * 1.15), 0, 2.5 - i * .42))
    P += [h.part(b(-8.5, 6.7, -41.9, -5.9), 0, 17.6, 2, 'hipped'),           # back wing
          h.part(b(-7.4, 6.1, -33, -24.2), 15.6, 22.4, 1.9, 'hipped'),
          h.part(b(-5.2, 6.5, -12.7, -5.9), 15.6, 19.5)]
    return {
        'o': [s.ring([(-39.7, -8.6), (-28.6, -8.6), (-28.6, -5.9), (-8.5, -5.9), (-8.5, -41.9), (6.7, -41.9), (6.7, -5.9), (26.5, -5.9),
                      (26.5, -7.9), (37.6, -7.9), (37.6, 9.9), (26.5, 9.9), (26.5, 6.9), (6.6, 6.9), (6.6, 11.5), (1.5, 11.5),
                      (1.5, 17.5), (-3.6, 17.5), (-3.6, 11.5), (-8.7, 11.5), (-8.7, 6.9), (-28.6, 6.9), (-28.6, 9.9), (-39.7, 9.9)])],
        'p': P,
        'v': 352,
        'g': ['.....#.....',
              '....###....',
              '...#####...',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.###.#.#',
              '####...####'],
    }
