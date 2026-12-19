"""Museu Nacional Soares dos Reis, Porto: the Palacio dos Carrancas (Joaquim da Costa Lima Sampaio, built from 1795 for
the Morais e Castro family; royal residence in the 19th century; museum since 1942; remodelled and extended round its
garden by Fernando and Jose Bernardo Tavora, about 1988 to 2001).

OpenStreetMap outlines it well (relation 3135010, Palacio dos Carrancas: one ring with one court) but stands it at one
height of 8 m with a single hipped roof over the whole ring. The outline is kept here and the volumes inside it are
drawn from an Esri World Imagery aerial view, laid over the mapped outline in this frame, and from street photographs
on Wikimedia Commons (the facade on Rua de Dom Manuel II, straight on and from both ends). What they show: the palace
is a U, a deep front range on the street with two short arms running back round a paved patio; behind the patio two
long galleries with glazed roof lights, and a rear range closing them round the garden, with a small pavilion on its
garden side. The facade is a rusticated base of two storeys (low windows below tall arched ones) under the noble floor,
a balustrade with urns, and a pediment over the three middle bays.

Published: the plan (U-shaped palace, three floors, patio, galleries round an inner garden; Wikipedia, SIPA). No
heights are published: the cornice at 16 m and the balustrade line are estimated from the photographs (people at the
door, the storey heights), the hipped roofs from the aerial view, and the galleries and rear range at 11 m from their
shadows in the aerial view. Plan positions are read from the mapped outline and the aerial view.

`along` runs east-south-east along the street facade from the palace's south-west corner; `out` runs square to it,
negative into the building (north-north-east), so depth into the plot is -out. The facade is 46 m long; the plot runs
74 m back (82 m at the rear range).
"""


def draw(h):
    s = h.site(101.225, 41.147667, -8.621817)
    part = h.part

    def west(d):        # the mapped west wall, along at depth d
        return -d / 73.8

    def east(d):        # the mapped east wall
        return 46.3 - 2.6 * d / 74.0

    def quad(a0, a1, d0, d1):
        """A box from along a0 to a1 (None: the mapped west or east wall) and depth d0 to d1."""
        pts = [((west(d0) if a0 is None else a0), -d0), ((east(d0) if a1 is None else a1), -d0),
               ((east(d1) if a1 is None else a1), -d1), ((west(d1) if a0 is None else a0), -d1)]
        return s.ring(pts)

    outline = [[s.at(46.3, 0), s.at(43.7, -74.0), s.at(35.1, -73.9), s.at(35.1, -82.0), s.at(7.5, -82.2),
                s.at(7.5, -73.8), s.at(-1.0, -73.8), s.at(0, 0), s.at(46.3, 0)],
               [s.at(36.0, -22.5), s.at(35.2, -69.6), s.at(7.9, -69.2), s.at(8.7, -22.0), s.at(36.0, -22.5)]]
    p = []
    # The front range on Rua de Dom Manuel II: cornice and balustrade at 16 m, a hipped roof behind to 22 m.
    p.append(part(quad(None, None, 0, 22.5), 0, 22.0, 6.0, 'hipped'))
    # The pediment over the three middle bays, its gable to the street (deeper than wide, so the ridge runs back).
    p.append(part(quad(17.2, 29.0, 0, 15.0), 16.0, 19.5, 3.5, 'gabled'))
    # The two arms of the U, back round the patio.
    p.append(part(quad(None, 8.7, 21.0, 37.5), 0, 20.0, 4.0, 'hipped'))
    p.append(part(quad(36.0, None, 21.0, 37.5), 0, 20.0, 4.0, 'hipped'))
    # The two long galleries along the garden, lit from the roof.
    p.append(part(quad(None, 8.5, 37.5, 73.9), 0, 11.0, 2.0, 'hipped'))
    p.append(part(quad(35.6, None, 37.5, 73.9), 0, 11.0, 2.0, 'hipped'))
    # The rear range closing the garden, and the small pavilion on its garden side.
    p.append(part(quad(7.5, 35.1, 69.4, 82.1), 0, 11.0, 2.5, 'hipped'))
    p.append(part(quad(17.5, 23.2, 67.6, 74.0), 0, 12.5, 3.0, 'hipped'))
    # Its mark: the street facade, pediment and urns over the noble floor and the arched base.
    mark = ['.....#.....',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The facade faces south-south-west onto the street: the camera looks north-north-east at it.
    return {'o': outline, 'p': p, 'v': 11, 'g': mark}
