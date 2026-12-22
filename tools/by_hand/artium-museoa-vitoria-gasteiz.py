"""Artium Museoa, Basque Museum-Centre of Contemporary Art, Frantzia kalea 24, Vitoria-Gasteiz (Jose Luis Caton,
opened 26 April 2002, on the site of the old bus station).

About three quarters of the museum lies under a trapezoidal plaza between Frantzia, Esperantza, Paloma and Prudencio
Maria Berastegi streets. Above ground stand two things: on the west, by Frantzia kalea, the white concrete "cube"
(entrance, lobby, auditorium, Sala Plaza, restaurant), and on the east, closing the plaza, a long grey granite block
(workshops, library, offices). OpenStreetMap maps both (relation 17770250, ways 44556930 and 61096550) with no
heights, and its cube outline leaves out the eastern half of the tall part.

Sources: es.wikipedia (layout, materials, the 7 m descent to the galleries); Wikimedia Commons photographs "Vitoria -
Museo Artium 01.jpg" (from the north-west: the tall front with its grid of square windows and the overhanging roof
slab, the lower tall half behind it with the glazed prism, the low north block with the round window), "Vitoria - Museo
Artium 02.jpg" and "Gasteizko Artium.JPG" (from the west and south-west: the entrance front under the slab, the low
south block), "Artium - panoramio.jpg" (from above, south-west, at night); Esri World Imagery for the plan: the cube is
a tall middle band of two halves side by side, with a low block to the north and a larger low block to the south.

Published: nothing in metres. Estimated from the photographs (the entrance door about 3 m against the front): the west
half of the tall part 20 m, with its roof slab 20 to 21.2 m overhanging the entrance front by about 5 m; the east half
17 m; the glazed prism on the line between the halves to 22 m; the low blocks 6.5 m (north) and 6 m (south); the
granite block 12 m. Plan positions from the aerial image, checked against the mapped cube outline, which they match
on the north, west and south; the granite block keeps the mapped outline.

`along` runs east by north (bearing 80), square to Frantzia kalea, from the cube towards the granite block; `out`
runs south by east. The pin stands on the west half of the tall part.
"""


def draw(h):
    s = h.site(80, 42.849323, -2.667932)
    part = h.part
    p = []
    # The cube: the low north block, the two tall halves, the low south block.
    p.append(part(s.box(-6.0, 12.0, -25.5, -12.0), 0, 6.5))
    p.append(part(s.box(-11.5, 3.8, -12.0, 2.5), 0, 20.0))
    p.append(part(s.box(3.8, 17.5, -12.0, 2.5), 0, 17.0))
    p.append(part(s.box(-8.0, 11.0, 2.5, 20.0), 0, 6.0))
    # The roof slab over the entrance front, overhanging to the west and a little to either side.
    p.append(part(s.box(-16.5, 1.0, -13.5, 4.0), 20.0, 21.2))
    # The glazed prism on the line between the two halves, from the lower roof.
    p.append(part(s.box(1.8, 7.8, -12.5, 1.0), 17.0, 22.0, 5.0, 'gabled'))
    # The granite block closing the plaza on the east (mapped outline).
    granite = [[-2.6673804, 42.8497777], [-2.6671856, 42.8498031], [-2.6670283, 42.8491005], [-2.6672171, 42.8490778],
               [-2.6672512, 42.8492302], [-2.6673381, 42.8496181], [-2.6673804, 42.8497777]]
    p.append(part(granite, 0, 12.0))
    cube = s.ring([(-6.0, -25.5), (12.0, -25.5), (12.0, -12.0), (17.5, -12.0), (17.5, 2.5), (11.0, 2.5),
                   (11.0, 20.0), (-8.0, 20.0), (-8.0, 2.5), (-11.5, 2.5), (-11.5, -12.0), (-6.0, -12.0)])
    return {
        'o': [cube, granite],
        'p': p,
        'v': 80,
        'g': [
            '...........',
            '.......#...',
            '######.##..',
            '.####..###.',
            '.####.####.',
            '.####.####.',
            '.####.####.',
            '.##########',
            '.##########',
            '.####.#####',
            '###########',
        ],
    }
