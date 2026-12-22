"""Kim? Contemporary Art Centre, Sporta iela 2 k-1, Riga.

By the organisation rule the record is drawn as the building it occupies: the two-storey corner house k-1 of the former
industrial quarter Sporta 2, at the corner of Sporta iela and Vesetas iela. Kim.lv gives the address (Sporta iela 2,
k-1) and its title photograph shows the house with the Kim? sign over the door on the Sporta iela front; OpenStreetMap
puts the arts-centre node 'Kim? Laikmetīgās mākslas centrs' inside way 524495220 (Sporta iela 2 k-1, 2 levels). No
architect or building date was found.

A plain rendered house of two storeys with a tall ground floor, under a low hipped roof of rusted sheet metal with a
row of skylights; the hip turns the corner over the short Vesetas iela end. The footprint is OpenStreetMap's (way
524495220): a range 53.6 m along Sporta iela, 9.1 m deep in the middle, deepening to about 15 m at the south-east
corner end and 16 m at the north-west end, round a yard on the south-west side. Heights are estimated from the photograph
(a door about 2.4 m high): eaves about 7.7 m, ridge about 10.2 m. The north-west end's roof is not seen in any photograph
and is drawn as a lower hip over the deeper part.

`along` runs north-west (bearing 314.9) along the Sporta iela front from the corner with Vesetas iela; `out` runs
north-east, toward Sporta iela, so the house lies at out -16 to 0. The front faces north-east and the photograph is
taken from the corner, so the camera looks along 240.
"""

CORNER = (56.9627675, 24.1200575)   # the Sporta iela / Vesetas iela corner, [lat, lon]

# OpenStreetMap way 524495220 in (along, out)
FOOT = [(0.0, 0.0), (0.0, -13.9), (1.0, -15.3), (10.4, -15.3), (10.4, -9.2), (33.2, -9.1), (33.2, -16.1),
        (53.6, -16.1), (53.6, 0.0)]

EAVE, RIDGE = 7.7, 10.2


def draw(h):
    s = h.site(314.9, *CORNER)
    ring = s.ring(FOOT)
    parts = [
        h.part(ring, 0, EAVE, 0, 'flat'),                                   # the walls
        h.part(s.box(0, 53.6, -9.1, 0), EAVE, RIDGE, RIDGE - EAVE, 'hipped'),   # the street range
        h.part(s.box(0, 10.4, -15.3, 0), EAVE, RIDGE, RIDGE - EAVE, 'hipped'),  # the corner end
        h.part(s.box(33.2, 53.6, -16.1, -9.1), EAVE, EAVE + 1.8, 1.8, 'hipped'),  # the deeper north-west end
    ]
    return {
        'o': [ring],
        'p': parts,
        'v': 240,
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.##.#.#.##',
            '#.##.#.#.##',
            '###########',
            '#.##.#.#.##',
            '#.##.#.#.##',
            '#.##.#.#.##',
            '###########',
        ],
    }
