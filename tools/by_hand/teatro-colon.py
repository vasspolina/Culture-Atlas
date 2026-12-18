"""Teatro Colon, Buenos Aires (Francesco Tamburini, Vittorio Meano and Julio Dormal, 1888 to 1908).

OpenStreetMap outlines the block well (Libertad to Cerrito, Tucuman to the pasaje Toscanini; about 115 by 60 m, as
published), but stands it all at 18.5 m with one gabled part. Here the outline is kept (its corners copied below, in
metres) and stands to the cornice and
attic, 23.5 m (the Libertad facade's three bands are published as 8.5, 9.2 and 5.5 m: 23.2 m). On it, the long gabled
block over the hall and stage, its pediments facing Libertad and Cerrito; its length and width (64 by 35 m) are read
from Esri World Imagery (the grey roof and its two rows of cornice urns, allowing for the lean of the image), its eave
(29.5 m) and ridge (38 m) are estimated from the photographs: the facade on Plaza Lavalle (Commons, "Teatro Colon, Plaza
Lavalle, Buenos Aires.jpg"), the rear from Cerrito, and the night aerial views from 9 de Julio ("Vistas aereas nocturnas
del Teatro Colon" 01 and 02), which show one level ridge and a lower stepped attic along both sides. On the flat roof
of the Libertad block, the foyer's octagonal cupola; at the door, the iron and glass marquee over the steps, the
projection of the mapped outline. `along` runs east from Libertad to Cerrito (the stage end); `out` runs south, to
Tucuman. The Libertad facade is at along = -49.5, Cerrito at 57.5.
"""


def draw(h):
    s = h.site(87, -34.60109, -58.38319)
    part = h.part
    outline = [[s.at(a, o) for a, o in (
        (55.4, -29.2), (57.8, -26.8), (57.6, -0.8), (58.0, 26.9), (56.0, 29.7), (-19.4, 29.0), (-19.4, 23.4),
        (-50.5, 23.4), (-49.8, 7.2), (-57.2, 7.0), (-56.9, -8.0), (-49.5, -7.8), (-49.3, -24.2), (-35.1, -23.9),
        (-35.1, -26.0), (-16.9, -25.9), (-16.9, -27.5), (55.4, -29.2))]]
    p = []
    # The palace to its cornice and attic, without the marquee's projection on Libertad.
    p.append(part(s.ring([(55.4, -29.2), (57.8, -26.8), (57.6, -0.8), (58.0, 26.9), (56.0, 29.7), (-19.4, 29.0),
                          (-19.4, 23.4), (-50.5, 23.4), (-49.8, 7.2), (-49.5, -7.8), (-49.3, -24.2), (-35.1, -23.9),
                          (-35.1, -26.0), (-16.9, -25.9), (-16.9, -27.5)]), 0, 23.5))
    # The marquee over the steps at the main door.
    p.append(part(s.box(-57.0, -49.6, -7.9, 7.1), 0, 6.0, 1.5, 'round'))
    # The stepped attic along both sides of the hall.
    p.append(part(s.box(-13, 47, -20.0, -15.5), 23.5, 27.5))
    p.append(part(s.box(-13, 47, 19.5, 24.0), 23.5, 27.5))
    # The hall and stage under one long gabled roof, its ridge running from Libertad to Cerrito.
    p.append(part(s.box(-13, 51, -15.5, 19.5), 23.5, 38.0, 8.5, 'gabled'))
    # The foyer's octagonal cupola, on the roof of the Libertad block.
    p.append(part(s.circle(-33, -3.5, 5.0, n=8), 23.5, 28.5, 3.0, 'pyramidal'))
    # Its mark: the Libertad facade, the pediment over the attic, the arched windows and the marquee.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from Plaza Lavalle, looking east at the Libertad facade.
    return {'o': outline, 'p': p, 'v': 87, 'g': mark}
