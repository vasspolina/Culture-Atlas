"""Teatro Sauto, Plaza de la Vigia, Matanzas (Daniel Dall'Aglio, opened 6 April 1863; restored 2010 to 2018).

A neoclassical theatre on the east side of the Plaza de la Vigia. Its front faces west onto the plaza: an arcaded
ground floor of five arches with two storeys of balconied windows above it and a pediment over the front, on a block
with a balustraded flat top. Behind the front block, the U-shaped hall (775 seats, three balconies) stands under one
long tiled gabled roof that runs back to a flat-topped block at the east end. Lower arcaded galleries of two storeys,
with balustraded flat tops, run along the north and south sides.

Sources: Wikimedia Commons photographs of the front and south side from the plaza ("Sauto Theater in the Matanzas
City.jpg"), a postcard of about 1910 of the same corner ("Matanzas - Teatro Sauto (1917).jpg"), a coloured postcard
of the north side from the plaza that shows the hall's long gabled roof above the gallery and the east block behind
it ("Matanzas - Theatre & Firemen's House.jpg"); Esri satellite imagery (red tiled roof over the middle, light flat
strips along the north and south sides, the front block's shadow falling on them); OpenStreetMap's outline (way
135472597, tagged Teatro Sauto), which is kept as drawn: 62 m from the plaza to the back, 33.5 m wide, with the
front 8 to 9 m narrowed to 23 m. No heights are published; all are estimated from the photographs against people
and the storeys: front block cornice about 16 m with its balustrade to 17 m, the pediment to about 19.5 m, the
galleries about 10.5 m, the hall's walls about 11.5 m and its ridge about 15.5 m, the east block about 13.5 m.
Where the front block ends (about 20 m back from the plaza) is estimated from the side bays and the shadow.

`along` runs from the plaza eastward to the back of the theatre (bearing 91); `out` runs to its right, southward.
The plaza front is at along = -31; the back is at along = 31; the north side at out = -16.8, the south at 16.7.
"""


def draw(h):
    s = h.site(91.1, 23.046105, -81.573815)
    part = h.part
    p = []
    # The front on the plaza, 23 m wide: the open arcade (its piers drawn as a ground storey set back a little),
    # two storeys of balconies over it, and the pediment, its ridge running back from the plaza.
    p.append(part(s.box(-30.0, -22.8, -11.0, 12.1), 0, 7.0))
    p.append(part(s.box(-31.0, -22.8, -11.0, 12.1), 7.0, 16.0))
    p.append(part(s.box(-31.0, -22.8, -11.0, 12.1), 16.0, 17.0))
    ped = part(s.box(-31.0, -22.8, -10.4, 11.5), 17.0, 19.6, 2.6, 'gabled')
    ped[6] = 1     # the ridge runs across the long side: back from the plaza, so the gable faces the plaza
    p.append(ped)
    # The front block behind it, the full width of the theatre, to its balustraded top.
    p.append(part(s.ring([(-22.2, -16.8), (-11.0, -16.8), (-11.0, 16.7), (-23.5, 16.7), (-23.5, 12.1), (-22.8, 12.1),
                          (-22.8, -11.0), (-22.2, -11.0)]), 0, 16.0))
    p.append(part(s.box(-23.5, -11.0, -16.8, 16.7), 16.0, 17.0))
    # The two arcaded galleries along the sides, two storeys with balustraded flat tops.
    p.append(part(s.box(-11.0, 25.0, -16.8, -12.4), 0, 10.5))
    p.append(part(s.box(-11.0, 25.0, 12.3, 16.7), 0, 10.5))
    # The hall between them under its long tiled gabled roof, running from the front block to the east block.
    p.append(part(s.box(-11.0, 25.0, -12.4, 12.3), 0, 15.5, 4.0, 'gabled'))
    # The flat-topped block at the back, across the whole width.
    p.append(part(s.box(25.0, 31.0, -16.8, 16.7), 0, 13.5))
    # The ground the theatre covers, as OpenStreetMap outlines it.
    o = s.ring([(-31.0, -11.0), (-22.2, -11.0), (-22.2, -16.8), (31.0, -16.8), (31.0, 16.7), (-23.5, 16.7), (-23.5, 12.1),
                (-31.0, 12.1)])
    # Its mark: the plaza front, the pediment over two storeys of windows and the five-arched arcade.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the south-west corner of the plaza, as in the photographs: the front and the south side.
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
