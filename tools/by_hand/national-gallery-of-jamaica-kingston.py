"""National Gallery of Jamaica, Roy West Building, 12 Ocean Boulevard (Block C, Kingston Mall), downtown Kingston.

The gallery has been in the Roy West Building on the Kingston waterfront since 1982 or 1983 (sources differ). The
building is a two-storey former department store of the Kingston Mall, the Urban Development Corporation's waterfront
scheme of the early 1970s; its architect and exact date are not established. The gallery has the building to itself,
so no other space shares this drawing; the taller Office Centre Building to the west (12 Ocean Boulevard too) is a
separate block and is not drawn.

Sources: OpenStreetMap way 375098025 "National Gallery of Jamaica" (2 levels), whose outline matches the flat roof
on the Esri World Imagery aerial to a couple of metres and is used as it is; the aerial itself, for the roof plant
(seven boxes: four long air-handling units, two small ones and a larger central housing); two 2018 photographs of the
entrance front on the Orange Street side (adventuresfromelle.com): a cream upper floor of vertically ribbed panels
with a row of small windows, carried on square columns over a recessed, glazed ground floor with dark red panels.
Published: two storeys (OpenStreetMap, travel guides). Estimated: every height. The ground floor is taken as 4.8 m
(the columns in the photograph, with steps), the upper floor and parapet to 10.6 m; the aerial's shadows, set against
those of the ten-storey Ocean Tower across Orange Street, give about 9 to 10 m. The depth of the arcade (2.5 m) and
the roof plant heights are estimates.

Frame: h.site(95.2) at the building's south-west corner: `along` runs east along the Ocean Boulevard (south) face,
`out` runs south, so the building lies at out -61.8 to 0; the entrance front is the east side, along 43.5.
"""

LAT, LON = 17.9645164, -76.7948531

GROUND, TOP = 4.8, 10.6
ARCADE = 2.5   # the ground floor is set back under the upper floor on the entrance (east) side

# roof plant: (along centre, out centre from the north edge, size along, size out, height), from the aerial
PLANT = [
    (11.2, 13.0, 3.0, 11.0, 1.8),
    (34.8, 15.5, 3.0, 10.0, 1.8),
    (25.0, 15.5, 7.5, 8.5, 3.0),
    (9.0, 34.0, 3.0, 5.0, 1.6),
    (32.5, 34.5, 3.0, 5.0, 1.6),
    (8.2, 52.5, 4.0, 9.0, 1.8),
    (30.5, 54.5, 4.0, 9.0, 1.8),
]


def draw(h):
    s = h.site(95.2, LAT, LON)
    ring = [[-76.7947978, 17.9650697], [-76.7948145, 17.96491], [-76.794826, 17.9648004], [-76.7948375, 17.9646909],
            [-76.7948531, 17.9645164], [-76.7944449, 17.9644793], [-76.7943893, 17.9650325], [-76.7947978, 17.9650697]]
    north, east = -61.8, 43.5
    p = []
    # recessed ground floor, then the columns along the arcade, then the upper floor over the whole outline
    p.append(h.part(s.box(0, east - ARCADE, north, 0), 0, GROUND))
    for i in range(9):
        o = -0.6 + i * (north + 1.2) / 8.0
        p.append(h.part(s.box(east - 0.9, east - 0.3, o - 0.3, o + 0.3), 0, GROUND))
    p.append(h.part(ring, GROUND, TOP))
    for a, d, la, lo, z in PLANT:
        o = north + d
        p.append(h.part(s.box(a - la / 2, a + la / 2, o - lo / 2, o + lo / 2), TOP, TOP + z))
    return {
        'o': [ring],
        'p': p,
        'v': 275,   # looking west at the entrance front on Orange Street
        'g': [
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########',
        ],
    }
