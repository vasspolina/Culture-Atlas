"""Museum August Macke Haus, Bonn: the corner house of about 1878 where the painter lived from 1911 to 1914, and the
extension of 2015 to 2017 by Karl-Heinz Schommer with KKW Architekten (the museum's site and Bonn's heritage entry, as reported
in search results): a stair block behind the house, a narrow range, a block on Bornheimer Straße, and a tall glass screen that
closes the garden between them.

Measured: North Rhine-Westphalia's open surface model (0.5 m), terrain model, 20 cm aerial and LoD2 building model
(DENW36AL10009l7b, DENW36AL2MO000Fh). Heights are above the pavement: house ridge 15.0 m and street eaves 11.5, extension 11.4,
stair block 14.5, set-back top floor 14.5, glass screen 11.6. The state model still gives the house 9.3 m, which its surface
model and the photographs contradict. Photographs seen: the corner, both streets, the garden and the roof (Bing image search
thumbnails). Estimated: the head of the stair bay on the gable (16 m), the thickness of the glass screen, and the slope of the
house's garden-side roof. Left out: chimneys, dormers, rooflights, roof plant, the printed portrait on the glass.

Frame: h.site(19, 50.73745, 7.086314), the record's pin: `along` runs north-north-east beside Bornheimer Straße, `out`
east-south-east towards it.
"""


def draw(h):
    s = h.site(19, 50.73745, 7.086314)

    def lean(pts, base, top, fall, bearing):
        q = h.part(pts, base, top, fall, 'skillion')
        q[5] = bearing
        return q

    P = [
        lean(s.box(-4.5, 1, -4.5, 3.7), 0, 15, 3.5, 199),              # the house: street side of the roof
        lean(s.box(1, 4.8, -4.5, 3.7), 0, 15, .9, 19),                 # its upper garden side
        lean(s.box(4.8, 5.6, -4.5, 3.7), 0, 14.1, 2.8, 19),            # and the steep lower part
        h.part(s.box(-.8, 2, 3.0, 3.95), 0, 16),                       # stair bay on the gable
        h.part(s.box(-4.5, -1.5, -10, -4.5), 0, 11.4),                 # glazed block behind the house
        h.part(s.box(-1.5, 1.4, -10, -4.5), 0, 14.5),                  # its stair
        h.part(s.box(1.4, 19.8, -9.9, -4.5), 0, 11.4),                 # narrow range
        h.part(s.ring([(19.8, -9.8), (31.8, -9.7), (32.5, 6.9), (19.8, 7.2)]), 0, 11.4),   # block on Bornheimer Straße
        h.part(s.box(23.4, 31.9, -8.6, -.5), 11.4, 14.5),              # its set-back top floor
        h.part(s.box(6.2, 19.8, 6.9, 7.2), 0, 11.6),                   # glass screen along the street
        h.part(s.box(5.9, 6.2, 3.7, 7.2), 0, 11.6),                    # and back to the house
    ]
    return {
        'o': [s.ring([(-4.5, -10), (31.8, -9.7), (32.5, 6.9), (5.9, 7.2), (5.9, 3.7), (-4.5, 3.7)])],
        'p': P,
        'v': 320,
        'g': ['..#........',
              '.####......',
              '#####......',
              '###########',
              '#.#.#.#.#.#',
              '#####.#.#.#',
              '#.#.#######',
              '#####.#.#.#',
              '#.#.#.#.#.#',
              '###########'],
    }
