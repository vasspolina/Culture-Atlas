"""Plug In ICA, in the Buhler Centre, 460 Portage Avenue, Winnipeg (DPA + PSA + DIN Collective: David Penner
Architect, Peter Sampson Architecture Studio and DIN Projects; opened August 2010), a building Plug In ICA shares with
the University of Winnipeg's Faculty of Business and Economics.

The building fills the south-west corner of Portage Avenue and Memorial Boulevard: a wedge in plan whose north side
runs along Portage and whose east side runs straight south along Memorial, so the two meet in a sharp prow of about
58 degrees at the north-east corner. Its four storeys are wrapped in white insulated metal panels set with small
projecting fins. At the south end, on Memorial, a lower block of two clad storeys carries a glazed lounge on the
third-floor terrace, below the top of the main block.

Sources: OpenStreetMap (assets/buildings/plug-in-ica.json), which outlines the wedge and the lower south block well
but stands the building at 12.8 m and the south block at 6.4 m, default heights of 3.2 m a storey; Esri World Imagery,
which shows one flat roof over the wedge and the lower stepped block to the south-east; and the Winnipeg Architecture
Foundation's photographs (winnipegarchitecture.ca, Buhler Centre page): the prow from Memorial, the south and west
fronts, the covered walkway and the glass lounge between the white volumes.

Published: four storeys; the three-storey atrium and the third-floor terrace. Plan positions come from the mapped
outline. Estimated from the photographs: the main block 18 m (a tall glazed ground floor and three upper storeys), the
south block 9 m, and the glazed lounge on it 13 m, set on its northern part against the main block. Two small parts
that OpenStreetMap maps at the north end from 3.2 m up are left out: no photograph shows them on the outside.

`along` runs north, `out` runs east, from the pin, which stands inside the main block.
"""

MAIN = 18.0       # top of the four-storey wedge
LOW = 9.0         # the two clad storeys of the south block
LOUNGE = 13.0     # the glazed lounge on the terrace


def draw(h):
    s = h.site(0)
    ring = s.ring
    outline = ring([(27.9, 21.0), (5.9, -19.2), (-4.5, -19.7), (-15.3, -4.5), (-15.7, 2.4), (-20.0, 2.2),
                    (-25.8, 10.4), (-26.3, 17.9)])
    wedge = ring([(27.9, 21.0), (5.9, -19.2), (-4.5, -19.7), (-15.3, -4.5), (-15.7, 2.4), (-8.5, 2.9),
                  (-9.5, 18.9)])
    south = ring([(-8.5, 2.9), (-15.7, 2.4), (-20.0, 2.2), (-25.8, 10.4), (-26.3, 17.9), (-9.5, 18.9)])
    lounge = ring([(-8.6, 3.2), (-16.0, 3.0), (-16.5, 16.4), (-9.6, 16.8)])
    parts = [
        h.part(wedge, 0, MAIN),
        h.part(south, 0, LOW),
        h.part(lounge, LOW, LOUNGE),
    ]
    mark = [
        '.....#.....',
        '...#####...',
        '.#########.',
        '.#.##.##.#.',
        '.#########.',
        '.##.###.##.',
        '.#########.',
        '.#.##.##.#.',
        '.#########.',
        '.#.......#.',
        '###########',
    ]
    return {'o': [outline], 'p': parts, 'v': 210, 'g': mark}
