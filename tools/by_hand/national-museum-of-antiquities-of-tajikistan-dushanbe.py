"""National Museum of Antiquities of Tajikistan, Dushanbe: a white two-storey house on a U plan under red hipped roofs,
with a tall portico of three arches, paired columns and a pediment on its south-east front, towards Rajabov Street.

Sources: OpenStreetMap way 662687406 (outline), the Esri satellite view (roof ridges, the depth of the steps) and
photographs of the front from eurasia.travel, koryogroup.com and Flickr. No plan or published height was found.
Measured from the outline and the satellite view: plan sizes. Estimated: every height, from the storeys and the portico's
own proportions in the photographs (eaves 8.2 m, cornice 9.6 m, top of the pediment 12.6 m). The court side at the back is
known only from above.
`along` runs north-east with the front, `out` runs south-east, towards the street; zero is the record's pin.
"""


def draw(h):
    s = h.site(50)
    def gable(ring, base, top, roof):
        q = h.part(ring, base, top, roof, 'gabled')
        q[6] = 1      # wider than it is deep: the gable faces the street
        return q
    p = [
        h.part(s.box(-26.3, 13.8, -8.8, 8.8), 0, 11.4, 3.2, 'hipped'),      # main range
        h.part(s.box(-26.3, -14.0, -18.9, 8.8), 0, 10.8, 2.6, 'hipped'),    # south-west wing
        h.part(s.box(1.5, 13.8, -19.4, 8.8), 0, 10.8, 2.6, 'hipped'),       # north-east wing
        h.part(s.box(-16.5, 4.5, 8.8, 13.2), 0, 1.1),                       # floor of the portico
        h.part(s.box(-16.5, 4.5, 13.2, 14.1), 0, 0.75),                     # steps
        h.part(s.box(-16.5, 4.5, 14.1, 15.1), 0, 0.4),
        h.part(s.box(-16.5, 4.5, 8.8, 12.0), 7.4, 8.6),                     # wall over the arches
        gable(s.box(-16.8, 4.8, 1.0, 13.0), 8.6, 12.6, 3.0),                # entablature and pediment
    ]
    for k in range(4):
        a = -16.5 + k * 6.13
        p.append(h.part(s.box(a, a + 2.6, 8.8, 12.0), 1.1, 7.4))            # piers between the arches
        for c in (a + 0.7, a + 1.9):
            p.append(h.part(s.circle(c, 12.4, 0.45, 10), 1.1, 8.6))         # paired columns
    o = s.ring([(-26.2, 8.9), (-26.4, -18.9), (-14.0, -18.9), (-13.9, -8.8), (1.5, -8.9), (1.5, -19.4), (13.7, -19.4),
                (13.9, 8.8), (4.4, 8.9), (4.5, 15.0), (-16.5, 15.2), (-16.6, 8.8)])
    return {'o': [o], 'p': p, 'v': 320, 'g': [
        '.....#.....',
        '...#####...',
        '.#########.',
        '###########',
        '.##.#.#.##.',
        '##..#.#..##',
        '#...#.#...#',
        '###.#.#.###',
        '###########',
    ]}
