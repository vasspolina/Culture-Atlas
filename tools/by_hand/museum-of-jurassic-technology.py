"""Museum of Jurassic Technology, 9341 Venice Boulevard, Culver City, Los Angeles (founded by David Wilson and Diana
Drake Wilson in 1988; in this building since 1989). The building is a 1924 two-storey stucco shopfront (OpenStreetMap,
from the Los Angeles County building data). The museum fills it, with the Tula Tea Room and a garden upstairs.

The record has a building of its own: OpenStreetMap way 323743997 is named "Museum of Jurassic Technology", address
9341 Venice Boulevard, Wikidata Q1954749. Its tags give 2 levels, height 7.5 m and start date 1924. The pin and
Wikipedia's coordinates fall inside it. The outline is a narrow strip, 7.6 m along the boulevard and about 22 m deep.
On the Esri World Imagery aerial it matches a white flat roof with a red-tiled roof over the front bay, between the
two-storey corner block at 9345 (south-west) and a larger flat-roofed 1924 block (way 425571801, no name, 7.9 m). That
neighbour shares the white roof on the aerial, but nothing published says the museum uses it, so it is not drawn.

Photographs seen: Wikimedia Commons "Outside Museum of Jurassic Technology Los Angeles" (the shopfront: a deep
square-framed recess with the red scroll sign above it, a wall fountain under an arch and a narrow door, and a green
upper storey with tall windows under a tiled eave). The other Commons files in the museum's category show exhibits.
Published: 2 storeys, 7.5 m and the outline (OpenStreetMap / LA County). Estimated: the tiled front roof (5.5 m deep,
eaves at 6.8 m, ridge 8.2 m), read from the aerial and the eave in the photograph. Also estimated: the dark strip on
the roof along the south-west wall behind the front bay, drawn as a lower terrace at 4.5 m. It reads as a roof
terrace or light well on the aerial; what it is was not established.

Frame: h.site(57.4) at the front south-west corner of the outline: `along` runs north-east along the Venice Boulevard
front, `out` runs south-east toward the street, so the building lies at negative `out`.
"""

RING = [[-118.3949775, 34.0257989], [-118.3950473, 34.0257614], [-118.3950864, 34.0258114], [-118.3950852, 34.0258121],
        [-118.395115, 34.0258503], [-118.3951544, 34.0258996], [-118.395153, 34.0259004], [-118.3951732, 34.0259263],
        [-118.3951056, 34.0259626], [-118.3949775, 34.0257989]]   # OpenStreetMap way 323743997
FRONT = 5.5          # depth of the tiled front bay
EAVE, RIDGE = 6.8, 8.2
TOP = 7.5            # flat roof behind (OpenStreetMap height)
TERRACE = 4.5


def draw(h):
    s = h.site(57.4, RING[1][1], RING[1][0])
    part = h.part
    pts = [s.of(p) for p in RING[:-1]]
    width = max(a for a, o in pts)            # about 7.6 m of front
    depth = -min(o for a, o in pts)           # about 22 m deep
    p = []
    # The outline is a rectangle to 0.15 m, so the parts are boxes in it.
    # Front bay under the tiled hipped roof seen on the aerial and in the photograph.
    p.append(part(s.box(0, width, -FRONT, 0), 0, RIDGE, RIDGE - EAVE, 'hipped'))
    # The lower dark strip along the south-west wall behind the front bay.
    p.append(part(s.box(0, 2.0, -12.0, -FRONT), 0, TERRACE))
    # The rest of the body, flat roof at 7.5 m.
    p.append(part(s.box(2.0, width, -12.0, -FRONT), 0, TOP))
    p.append(part(s.box(0, width, -depth, -12.0), 0, TOP))
    # Its mark: the shopfront: tiled eave, upper windows, the scroll sign, the framed recess with the arched fountain
    # and the door.
    mark = ['###########',
            '#.........#',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '#.........#',
            '#.#######.#',
            '#.........#',
            '#.##...##.#',
            '#.#.#..##.#',
            '#.#.#..##.#',
            '###########']
    # The camera looks north-west at the Venice Boulevard front (facing south-east).
    return {'o': [RING], 'p': p, 'v': 327, 'g': mark}
