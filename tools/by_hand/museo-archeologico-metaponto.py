"""Museo Archeologico Nazionale di Metaponto, Via Dinu Adamesteanu 21, Metaponto: long stone-faced blocks whose roofs sweep up in hollow curves,
each to one tall wall, round a flat-roofed square hall, two garden courts and a small open well.

Measured: plan and heights from the Region of Basilicata's open survey (volumes and spot heights, rsdi.regione.basilicata.it), above the 4.1 m
ground at the entrance: entrance front 8.9, square hall 12.3, tall edge of the south block 10.9 and of the south-west strip 9.7, west corridors 7.2,
low north annex 3.8. The survey gives no tall edge for the three northern blocks: about 15 m (north arm), 11 and 9.6 m were worked out from
shadows and lean in Esri pictures of 2021 and 2024 and a photograph from the north-east, good to about 1.5 m. Estimated: the low ends of the curves, the
low roof in the middle and the exact curve. Seen: the entrance side and the profiles from the north-east and south-east; the west side only from above.
Inside the courts the ground lies 3 m higher; the model stands on level ground. The upright fins of the entrance front and the rooflights are left out.

`along` runs east-north-east (bearing 71) to the entrance front, `out` south-south-east, from 40.3735, 16.8067.
"""


def draw(h):
    s = h.site(71, 40.3735, 16.8067)
    part, b = h.part, s.box
    p = []

    def sweep(a0, a1, o0, o1, low, high, up, n=5):
        """A block whose roof climbs in a hollow curve to one side: up = 'n' (out falling) or 'e' (along rising)."""
        z = [low + (high - low) * (i / n) ** 1.8 for i in range(n + 1)]
        for i in range(n):
            if up == 'n':
                ring, falls = b(a0, a1, o1 + (o0 - o1) * (i + 1) / n, o1 + (o0 - o1) * i / n), 161
            else:
                ring, falls = b(a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n, o0, o1), 251
            q = part(ring, 0, round(z[i + 1], 2), round(z[i + 1] - z[i], 2), 'skillion')
            q[5] = falls
            p.append(q)
    sweep(26.7, 39.8, -3.9, 37.0, 4.0, 8.9, 'e')           # entrance block
    sweep(-6.0, 15.1, -29.0, -3.0, 4.6, 15.0, 'n', 6)      # north arm
    sweep(-5.2, 15.4, 21.6, 42.5, 5.5, 10.9, 'n')          # south block
    sweep(-42.9, -27.0, -22.6, 2.4, 7.2, 11.0, 'n')        # north-west blocks
    sweep(-27.0, -6.0, -17.7, 2.2, 7.0, 9.6, 'n')
    sweep(-41.9, -5.2, 27.5, 38.5, 7.2, 9.7, 'n', 4)       # south-west strip
    p += [part(b(-6.2, 8.1, -37.8, -29.0), 0, 3.8), part(b(8.1, 14.7, -34.3, -29.0), 0, 3.8),      # low annex
          part(b(-27.0, -6.9, 2.2, 22.3), 0, 12.3),                                               # square hall
          part(b(-42.9, -37.1, 2.4, 27.5), 0, 7.2), part(b(-37.1, -5.2, 22.3, 27.5), 0, 7.2),      # corridors round the west court
          part(b(-6.9, 1.9, -3.0, 21.6), 0, 4.8), part(b(7.8, 15.2, -3.0, 21.6), 0, 4.8),          # low middle, round the open well
          part(b(1.9, 7.8, -3.0, 8.9), 0, 4.8), part(b(1.9, 7.8, 14.8, 21.6), 0, 4.8),
          part(b(15.2, 26.7, 9.2, 14.4), 0, 4.0),                                                 # link to the entrance block
          part(b(15.1, 26.7, -3.9, -3.4), 0, 4.0), part(b(15.4, 26.7, 36.5, 37.0), 0, 3.5)]        # walls of the two east courts
    o = [s.ring([(-42.9, -22.6), (-27.0, -22.6), (-27.0, -17.7), (-6.0, -17.7), (-6.2, -37.8), (8.1, -37.8), (8.1, -34.3), (14.7, -34.3), (15.1, -3.9),
                 (39.8, -3.9), (39.8, 37.0), (15.4, 37.0), (15.4, 42.5), (-5.2, 42.5), (-5.2, 38.5), (-41.9, 38.5)])]
    mark = ['..........#',
            '.........##',
            '###.....###',
            '####...####',
            '###########',
            '#.#.#######',
            '#.#.#######',
            '###########',
            '..#########']
    # From the north-east: the entrance front on the left, the sweep of the north arm on the right.
    return {'o': o, 'p': p, 'v': 226, 'g': mark}
