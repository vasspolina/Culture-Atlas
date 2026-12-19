"""Grand Rapids Art Museum, 101 Monroe Center Street NW (wHY Architecture, Kulapat Yantrasast; opened October 2007).

From the photographs on ArchDaily's project page (the loggia at dusk from Rosa Parks Circle, the view from above the
circle, the view across the park, the Monroe Center side), the photograph on the Wikipedia article, the ground,
upper-floor and roof plans and the wall section published there, and Esri aerial imagery. The building faces
Rosa Parks Circle to the northwest: a flat concrete canopy on wall piers covers the entry stairs, café, lobby and two
courts (the dining court and the sculpture court, open to the sky through the slab); behind it a three-storey gallery
wing runs the full width with three glass lanterns on concrete boxes; the offices and education block stand on the
southwest with the reflecting pool between them and the lobby.

Published (wall section, from level one at 626'-6"): level three at 11.6 m, top of the gallery wing's concrete at
17.7 m, top of the lanterns at 22.5 m; lobby ceilings 38 ft. Estimated: the canopy slab 12.3 to 13.5 m (from the
photographs, against the lanterns), the office block 11.5 m and the low wing behind it 6 m, the east court gallery
5 m, the gallery wing's lower bays 16 m. Plan positions are scaled from the published plans onto OpenStreetMap's
outline (way 162916723), which fits the aerial view and is used as it is.

`along` runs northeast along the park front, from the corner at Louis Street (along = 0) to Monroe Center
(along = 44); `out` runs southeast, away from the park, from the canopy's front edge (out = 0) to the rear (71).
The office wing stands at along < 0.
"""


def draw(h):
    s = h.site(39, 42.9651588, -85.6714582)   # the canopy's west corner
    part = h.part
    p = []
    slab0, slab1 = 12.3, 13.5
    # Under the canopy: the café and stair block on Monroe Center, the lobby, the glazed band between the two courts,
    # and the museum shop behind the sculpture court. The front, along 0 to 31 and out 0 to 13, is the open loggia.
    p.append(part(s.box(31, 43, 1.5, 30), 0, slab0))
    p.append(part(s.box(0.5, 15, 13, 44), 0, slab0))
    p.append(part(s.box(15, 31, 28, 30), 0, slab0))
    p.append(part(s.box(30, 43, 30, 44), 0, slab0))
    # The wall piers of the loggia under the slab's front edge.
    for a in (1.0, 14.5, 28.5):
        p.append(part(s.box(a, a + 1.4, 1.5, 5.0), 0, slab0))
    # The canopy: one flat slab to the gallery wing, cut open over the dining court and the sculpture court.
    p.append(part(s.box(0, 44, 0, 15), slab0, slab1))
    p.append(part(s.box(0, 15, 15, 44), slab0, slab1))
    p.append(part(s.box(30, 44, 15, 44), slab0, slab1))
    p.append(part(s.box(15, 30, 28, 29.5), slab0, slab1))
    # The gallery wing across the back, three storeys, with three taller concrete boxes and their glass lanterns.
    p.append(part(s.box(-29.6, 44, 44, 64), 0, 16.0))
    for a0, a1 in ((-29.6, -15), (1, 15), (30, 44)):
        p.append(part(s.box(a0, a1, 44, 64), 16.0, 17.7))
        p.append(part(s.box(a0 + 0.5, a1 - 0.5, 45, 60), 17.7, 22.5))
    # The east court gallery, one storey, stepping out behind the wing.
    p.append(part(s.box(-28.5, 30.8, 64, 71.2), 0, 5.0))
    p.append(part(s.box(30.8, 44, 64, 66), 0, 5.0))
    # The southwest: the office and education block (white panels) and the low wing beside the reflecting pool.
    p.append(part(s.box(-29.6, -14.8, 17.2, 29.5), 0, 11.5))
    p.append(part(s.box(-29.6, -14.8, 29.5, 44), 0, 6.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[-85.6714582, 42.9651588], [-85.6711825, 42.9649884], [-85.6712906, 42.9648889], [-85.67141, 42.9649576],
         [-85.671524, 42.9648546], [-85.6710752, 42.9646027], [-85.6710103, 42.9646593], [-85.6709781, 42.9646387],
         [-85.6709392, 42.964673], [-85.6709003, 42.9646485], [-85.6705396, 42.9649694], [-85.6705758, 42.964991],
         [-85.6705382, 42.9650244], [-85.6705664, 42.965041], [-85.6705034, 42.9651009], [-85.6711163, 42.965465]]
    # Its mark: the view from the park, the slab on its piers with the three lanterns standing behind.
    mark = ['..##..##.##',
            '..##..##.##',
            '###########',
            '###########',
            '.#....#...#',
            '.#....#...#',
            '.#....#...#']
    # Seen from Rosa Parks Circle, as in the photographs: the camera looks southeast at the loggia.
    return {'o': [o + [o[0]]], 'p': p, 'v': 125, 'g': mark}
