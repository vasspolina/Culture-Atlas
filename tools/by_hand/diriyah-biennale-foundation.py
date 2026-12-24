"""Diriyah Biennale Foundation, JAX district, Diriyah: the foundation's headquarters, eight former warehouses on the
edge of the Wadi Hanifa escarpment converted by BRICKLAB (competition won 2021, opened 2023-24) into galleries, art
handling, workshops, offices, an auditorium and a plaza, 16,000 m2 in all (ArchDaily, "Diriyah Biennale Foundation /
BRICKLAB").

Which buildings: BRICKLAB's ground floor plan (ArchDaily drawing 16 of 21) was laid over OpenStreetMap's footprints in
JAX; the two match closely. The diagonal block running north-west to south-east holds buildings E (exhibitions 5 and 6,
with the loading area, OSM ways 888061190 and 888061191), D and C (exhibitions 4 and 3, way 888061187) and the offices
(rooms 10 and 11, way 888061194); building B (exhibition 2, way 888061186, where the pin stands) is the low wedge that
links it to building A (exhibition 1) and the office block north of A behind a covered court (both way 888061185); the
square hall east of them is the ticketing and administration building (9, way 888061183). Left out: the small
"rentable space" (7) north of building B, which the foundation lets, and the strip of warehouses south-west of
buildings D and C, which the plan does not shade as the foundation's.

Outlines: OpenStreetMap's (lon, lat) rings, kept as they are; building A and the office block are split out of one
mapped footprint at the proportions of the plan (A about 48 m deep, court about 9 m, office block about 39 m).
Heights: section AA (1:200) gives the roof ridge at +7.30 m and the mezzanine at +3.20 m; eaves of about 5.1 m are
scaled from it. Section FF gives building B, a flat box, at about 4.2 m and building A at about 5.5 m eaves and 6.8 m
ridge. The other warehouses are taken at the same 7.3 m ridge (photographs from the wadi show matching gabled sheds
clad in polycarbonate); the service boxes and the offices at 4 to 4.5 m are estimates.

Frame `s`: `along` runs south-east down the diagonal block (bearing 130), `out` runs square to it, to the south-west.
Frame `n`: `along` runs north, `out` east, for building A and the office block.
"""


R190 = [[46.536638, 24.747627], [46.536396, 24.74782], [46.535994, 24.747389], [46.536013, 24.747373],
        [46.536237, 24.747197], [46.536638, 24.747627]]
R191 = [[46.536013, 24.747373], [46.535903, 24.747258], [46.536141, 24.747068], [46.536147, 24.747063],
        [46.536094, 24.747007], [46.536369, 24.746794], [46.53653, 24.746958], [46.536237, 24.747197],
        [46.536013, 24.747373]]
R187 = [[46.537379, 24.746865], [46.537079, 24.74655], [46.536276, 24.747198], [46.536572, 24.747499],
        [46.536633, 24.747451], [46.536694, 24.747516], [46.536797, 24.747429], [46.536746, 24.747363],
        [46.536986, 24.747172], [46.537046, 24.747233], [46.537149, 24.747151], [46.537094, 24.747089],
        [46.537379, 24.746865]]
R194 = [[46.536922, 24.746657], [46.537174, 24.746453], [46.536955, 24.746222], [46.536888, 24.746278],
        [46.536697, 24.746434], [46.536801, 24.746543], [46.536922, 24.746657]]
R186 = [[46.537817, 24.746801], [46.537408, 24.746871], [46.537311, 24.746765], [46.537098, 24.746544],
        [46.537121, 24.74652], [46.537418, 24.746615], [46.537801, 24.746557], [46.537817, 24.746801]]
R185 = [[46.538429, 24.74738], [46.537855, 24.74736], [46.537817, 24.746801], [46.537801, 24.746557],
        [46.537799, 24.746523], [46.538355, 24.746484], [46.538429, 24.74738]]
R183 = [[46.539038, 24.746846], [46.538548, 24.746881], [46.538534, 24.746436], [46.539013, 24.746404],
        [46.539038, 24.746846]]


def draw(h):
    s = h.site(130, 24.7468, 46.5375)
    n = h.site(0, 24.7468, 46.5375)
    part = h.part
    p = []

    # The diagonal block: buildings E, D and C, gabled sheds with a 7.3 m ridge.
    p.append(part(R190, 0, 7.3, 2.2, 'gabled'))                 # building E: exhibitions 5, 6, loading area
    p.append(part(R191, 0, 7.0, 2.0, 'gabled'))                 # building E's south-west wing

    def ne(a):      # the north-east wall of way 888061187, as `out` at a given `along`
        return 0.8 + (a + 122.0) * 1.6 / 108.0

    def sw(a):      # its south-west wall
        return 45.6 + (a + 123.2) * 3.1 / 108.4

    def hall(a0, a1):
        return s.ring([(a0, ne(a0)), (a1, ne(a1)), (a1, sw(a1)), (a0, sw(a0))])

    p.append(part(hall(-122.6, -86.0), 0, 7.3, 2.2, 'gabled'))  # building D, north-west bay
    p.append(part(hall(-86.0, -50.0), 0, 7.3, 2.2, 'gabled'))   # building D, south-east bay
    p.append(part(hall(-50.0, -14.4), 0, 7.3, 2.2, 'gabled'))   # building C: exhibition 3
    p.append(part(s.box(-113.8, -99.5, -8.5, 1.0), 0, 4.0))     # service box on the north-east side
    p.append(part(s.box(-66.3, -52.2, -7.3, 1.8), 0, 4.0))      # second service box
    p.append(part(R194, 0, 4.5))                                # offices (rooms 10, 11)

    # Building B: the low wedge between the diagonal block and building A; the pin stands on it.
    p.append(part(R186, 0, 4.2))

    # Building A and the office block north of it, one mapped footprint split at the plan's proportions.
    def w(a):       # west wall, as `out` (east) at a given `along` (north)
        return 30.2 + (a + 30.9) * 5.7 / 93.3

    def e(a):       # east wall
        return 86.4 + (a + 35.1) * 7.5 / 99.6

    def strip(a0, a1, f0=0.0, f1=1.0):
        def x(a, f):
            return w(a) + (e(a) - w(a)) * f
        return n.ring([(a0, x(a0, f0)), (a0, x(a0, f1)), (a1, x(a1, f1)), (a1, x(a1, f0))])

    p.append(part(strip(-33.0, 15.0), 0, 6.8, 1.6, 'hipped'))           # building A: exhibition 1
    p.append(part(strip(15.0, 24.0, 0.05, 0.95), 0, 4.0))              # covered court
    p.append(part(strip(24.0, 63.5, 0.0, 0.5), 0, 7.3, 2.2, 'gabled'))  # office block, west span
    p.append(part(strip(24.0, 63.5, 0.5, 1.0), 0, 7.3, 2.2, 'gabled'))  # office block, east span

    # Building 9: ticketing, sponsors and administration.
    p.append(part(R183, 0, 7.0, 1.5, 'gabled'))

    outline = [R190, R191, R187, R194, R186, R185, R183]
    mark = [
        '...........',
        '..#.....#..',
        '.###...###.',
        '#####.#####',
        '#####.#####',
        '###########',
        '###########',
    ]
    return {'o': outline, 'p': p, 'v': 10, 'g': mark}
