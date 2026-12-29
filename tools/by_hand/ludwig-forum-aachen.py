"""Ludwig Forum für Internationale Kunst, Aachen, Jülicher Straße 97-109: the former Emil Brauer umbrella factory, designed
by Josef Bachmann in 1928, turned into a museum by Fritz Eller's office and opened in 1991 (ludwigforum.de/museum/architektur).
A three-storey brick range with a rounded corner on Jülicher Straße, two-storey ranges on the other three sides, and a hall
under a sawtooth roof inside the ring.

Measured: North Rhine-Westphalia's open surface model (0.5 m), terrain model, 20 cm aerial and LoD2 building model
(DENW39AL1000Mj5T). Heights are above the pavement of Jülicher Straße: front range 14.3 m, ranges 10.5 m, sawteeth 6.8 to
9.2 m, eight of them about 7.75 m apart, entrance wing 11.5 m. The yard behind lies about 2.5 m above the street, so the
back ranges look lower from there. Photographs seen: nrw-tourismus.de, baukunst-nrw.de, aachener-zeitung.de,
verycontemporary.org, architektur-bildarchiv.de. Estimated: the width and height of the driveway under the entrance wing
and the radius of the rounded west corner, from the photographs. Left out: lettering, flags, solar panels, roof plant.

Frame: h.site(51.3, 50.78111, 6.10194): `along` runs north-east with Jülicher Straße, `out` south-east towards it, in metres
from the record's pin (which stands on the building).
"""


def draw(h):
    s = h.site(51.3, 50.78111, 6.10194)
    r = s.ring
    front = [(-41.2, 2), (50.2, 2), (50.7, 10.1), (50.0, 11.8), (49.1, 13.3), (47.8, 14.1), (46.8, 14.3), (-38.2, 15.6), (-39.8, 15.1),
             (-40.8, 14), (-41.1, 12.4)]
    P = [h.part(r(front), 0, 14.3),                                                          # range on Jülicher Straße
         h.part(r([(-42, -56.3), (45.8, -57.6), (46.4, -43.5), (-41.8, -43)]), 0, 10.5),     # back range
         h.part(r([(-41.8, -43), (-28.6, -43), (-28.6, 2), (-41.2, 2)]), 0, 10.5),           # west range
         h.part(r([(36.4, -43.5), (46.4, -43.5), (50.2, 2), (36.4, 2)]), 0, 10.5),           # east range
         h.part(s.box(33.4, 36.4, -43, 2), 0, 6.9),                                          # flat strip beside the last tooth
         h.part(r([(-53.4, 3.1), (-41.2, 3.1), (-41.1, 15.6), (-53.4, 15.7)]), 4.4, 11.5),   # entrance wing over the driveway
         h.part(s.box(-44.2, -41.2, 3.1, 15.6), 0, 4.4)]
    for i in range(8):                                                                       # the hall's sawtooth roof
        q = h.part(s.box(-28.6 + 7.75 * i, -28.6 + 7.75 * (i + 1), -43, 2), 0, 9.2, 2.4, 'skillion')
        q[5] = 231.3
        P.append(q)
    return {
        'o': [r([(-42, -56.3), (45.8, -57.6), (50.2, 2)] + front[2:7] + [(-38.2, 15.6), (-53.4, 15.7), (-53.4, 3.1), (-41.3, 3.1)])],
        'p': P,
        'v': 285,
        'g': ['.....######',
              '..#########',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#####.#####',
              '#####.#####'],
    }
