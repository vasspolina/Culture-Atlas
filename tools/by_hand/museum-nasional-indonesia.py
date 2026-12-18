"""Museum Nasional Indonesia, Jalan Medan Merdeka Barat 12, Jakarta (Gedung Gajah 1862 to 1868, Dutch colonial
government; Gedung Arca begun 1994, opened 2007).

Sources: OpenStreetMap's museum outline (relation 9123397, one ring round both wings and the hall between them) and
its separate outline of the old portico; Esri satellite imagery; the 2025 photographs of the front from the elephant
fountain (Wikimedia Commons, "Front facade - National Museum Indonesia, Jakarta (2025)", img 01 to 08); the front of
Gedung Arca ("Tampak depan Gedung Arca Museum Nasional.jpg") and its south side over the amphitheatre ("Gedung Arca
Museum Nasional.jpg"); the views west and south-west from Monas ("View to the west from Monas.jpg"), which show the roofs
of all three parts. Wikipedia gives dates and floors (Gedung Arca: a basement and seven levels) but no dimensions.

Gedung Gajah, to the south: a single-storey white classical range on a plinth, 59.6 m along the street (from the
outline), with end pavilions, a six-column Doric portico (its outline: 14 m by 10 m) and behind it a taller gabled
hall with the second pediment lettered MUSEUM; hipped tiled roofs on the two wings, which run back from the street
round a peristyle court. Heights estimated from the photographs, scaled by the facade's width: cornice 8.5 m, portico
pediment 12 m, the MUSEUM gable 15.5 m, wing ridges 12.5 m. North of it the long hall with a pitched metal roof and a
glazed gable (eaves 11 m, ridge 18 m, estimated from the Monas views). Gedung Arca, to the north: a low classical front
with its own portico and gabled attic, mirroring the old one, before a stone tower of seven levels, about 36 m
(estimated: storeys and the front photograph), with a lower block behind it to the west (14 m, estimated). The tower's
place is the satellite roof moved back for lean; the old building's back annexes (partly burnt in September 2023) are
drawn as low flat blocks.

`along` runs north up Medan Merdeka Barat from the south-east corner of Gedung Gajah (bearing 2.4); `out` runs east,
to the street: the facades stand at out = 0, the buildings lie at negative out.
"""


def draw(h):
    s = h.site(2.4, -6.1767125, 106.8222817)
    part = h.part
    p = []

    def portico(a0, a1, front, cornice, apex):
        # six columns along the front, the entablature, and the pediment with its ridge running to the street
        step = (a1 - a0 - 1.6) / 5
        for i in range(6):
            p.append(part(s.circle(a0 + 0.8 + i * step, front - 0.9, 0.5, 12), 0, cornice - 1.3))
        p.append(part(s.box(a0, a1, 0, front), cornice - 1.3, cornice))
        p.append([[s.box(a0, a1, 0, front)], cornice, apex, apex - cornice, 'gabled', None, 1])

    # Gedung Gajah. The two wings, hipped, running back from the street.
    p.append(part(s.box(0, 21, -108, 0), 0, 12.5, 4.0, 'hipped'))
    p.append(part(s.box(41, 59.6, -92, 0), 0, 12.5, 4.0, 'hipped'))
    # The end pavilions, a little taller at the cornice.
    p.append(part(s.box(0, 10, -14, 0.5), 0, 9.3))
    p.append(part(s.box(49.6, 59.6, -14, 0.5), 0, 9.3))
    # The front range between the wings and the portico.
    p.append(part(s.box(21, 41, -14, 0), 0, 8.5))
    # The hall behind the portico, gabled towards the street: the MUSEUM pediment.
    p.append(part(s.box(22, 38, -32, 0), 0, 15.5, 3.5, 'gabled'))
    # The portico, 15 m wide and 9.5 m deep.
    portico(22.3, 37.3, 9.5, 9.5, 12.0)
    # The peristyle court lies open between out = -68 and -32; the range that closes it to the west.
    p.append(part(s.box(21, 41, -81, -68), 0, 12.0, 3.0, 'hipped'))
    # Low annexes at the back.
    p.append(part(s.box(21, 41, -108, -81), 0, 6.0))
    p.append(part(s.box(4.5, 38, -121, -108), 0, 6.0))
    p.append(part(s.box(41, 59, -144, -92), 0, 7.0))

    # The long hall between the two buildings, set back 5 m from the street, under one pitched roof.
    p.append(part(s.box(63.9, 79.3, -160, -5), 0, 18.0, 7.0, 'gabled'))

    # Gedung Arca. The low classical front, its gabled attic and its portico.
    p.append(part(s.box(79.3, 123.4, -12, 0), 0, 9.0))
    p.append([[s.box(94, 108.6, -12, -1)], 9.0, 17.0, 3.5, 'gabled', None, 1])
    portico(93.8, 108.8, 6.5, 9.0, 12.0)
    # The stone tower: lower shoulders either side of the glazed middle, then the full height, and the top storey.
    p.append(part(s.box(82, 95, -16, -12), 0, 19.0))
    p.append(part(s.box(107.5, 121, -16, -12), 0, 19.0))
    p.append(part(s.box(82, 121, -70, -16), 0, 30.0))
    p.append(part(s.box(83, 120, -69, -17), 30.0, 36.0))
    # The lower block behind it to the west, its north-west side slanting with the lot.
    p.append(part(s.ring([(79.3, -156.5), (79.3, -70), (122.5, -70), (118.5, -135.4)]), 0, 14.0))

    # The ground the museum covers, as OpenStreetMap outlines it.
    o = s.ring([(76.4, -156.5), (118.7, -135.4), (118.2, -69.5), (123.8, -69.5), (123.4, 0), (79.3, -0.3), (79.3, -4.9),
                (63.9, -5.0), (63.9, 0.5), (36.9, 0.2), (36.9, 10.0), (22.8, 10.1), (22.7, 0.1), (0, 0), (0.8, -108.2),
                (4.5, -108.1), (4.5, -121.4), (37.9, -121.1), (38.1, -144.2), (58.7, -143.8), (58.5, -157.9),
                (76.3, -158.2)])
    # Its mark: the front of Gedung Gajah, the MUSEUM gable above the portico's pediment and columns.
    mark = ['.....#.....',
            '...#####...',
            '...#...#...',
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the elephant fountain on Medan Merdeka Barat: the camera looks west at the front.
    return {'o': [o], 'p': p, 'v': 272, 'g': mark}
