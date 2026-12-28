"""Kunstmuseen Krefeld, the Kaiser Wilhelm Museum, Joseph-Beuys-Platz 1: Hugo Koch's palace-like stone building of 1894-97,
made into a horseshoe by the wings of 1905-12, rebuilt inside in 1966-68 (Paul Alfred Kesseler) and 2012-17 (Brenne
Architekten) (architekturguide-krefeld.de). The museum's two other houses, Haus Lange and Haus Esters, stand elsewhere in
the town and are not drawn here.

Measured: North Rhine-Westphalia's open surface model (0.5 m) and 20 cm aerial. Heights are above the square: middle
glass roof 22.9 m, west part of the north wing 22.4 m, rest of it 21.3 m, south front wing 19.6 m, south-west wing 20.6 m with a corner
tower of 21.7 m; eaves from 17 m on the south side to 18.7 m on the north. Photographs seen: baukunst-nrw.de, artjunk.de, rausgegangen.de,
kunstmuseenkrefeld.de, whichmuseum.nl, kanu-dm.de, rp-online.de (front, both front corners, south side). Estimated: the front attic at 18.6 m (the
surface model is ragged there because of the sculptures). Left out: the bronze group and flagpoles on the front, balustrades,
half-columns, roof plant.

Frame: h.site(76.5, 51.33026, 6.55935): `along` runs east-north-east towards the square, so the front stands at along = 16; `out` runs
south-south-east; in metres from a point 7 m west of the record's pin (which stands on the building).
"""


def draw(h):
    A = 76.5
    s = h.site(A, 51.33026, 6.55935)
    b, r = s.box, s.ring

    def turned(ring, base, top, roof, shape):       # ridge along `out`, or a single slope falling towards the square
        q = h.part(ring, base, top, roof, shape)
        q[5] = A
        return q
    P = [h.part(b(-28.2, -14, -20, -6.4), 0, 22.4, 3.7, 'hipped'),        # north wing
         h.part(b(-24, 13.3, -19.5, -6.8), 0, 21.3, 2.6, 'hipped'),
         h.part(b(-15.6, -7.8, -22.4, -15), 0, 18.8),                     # its projecting bay
         h.part(b(-2.5, 2.8, -11.5, -8), 18, 22),
         h.part(b(-12.2, 9, -7, 10.3), 0, 19.4),                          # middle block
         turned(b(-3.7, 8.8, -9.5, 10.4), 19.4, 22.9, 2.7, 'hipped'),     # its glass roof
         turned(b(9, 14.8, -9.9, 9.2), 0, 19.2, 1.2, 'skillion'),         # front, with the attic
         h.part(b(14.8, 16.3, -9.9, 9.2), 0, 18.6),
         h.part(b(-5.5, 15, 10, 20), 0, 19.6, 2.6, 'hipped'),             # south front wing
         h.part(b(-27, -5.5, 10.6, 23.5), 0, 20.6, 3.7, 'hipped'),        # south-west wing and tower
         h.part(b(-27.2, -20.3, 16.8, 24.6), 0, 21.7, 1.6, 'pyramidal')]
    return {
        'o': [r([(-28.2, -20), (-15.6, -20), (-15.6, -22.4), (-7.8, -22.4), (-7.8, -19.5), (13.3, -19.5), (13.3, -9.9), (16.3, -9.9), (16.3, 9.2),
                 (15, 9.2), (15, 20), (-5.5, 20), (-5.5, 23.5), (-20.3, 23.5), (-20.3, 24.6), (-27.2, 24.6), (-27, 10.6), (-12.2, 10.3),
                 (-12.2, -6.4), (-28.2, -6.4)])],
        'p': P,
        'v': 276,
        'g': ['...#####...',
              '###########',
              '...#####...',
              '####.#.####',
              '####.#.####',
              '###########',
              '#.##.#.##.#',
              '#.##.#.##.#',
              '####.#.####',
              '####.#.####'],
    }
