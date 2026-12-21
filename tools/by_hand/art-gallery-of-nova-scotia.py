"""Art Gallery of Nova Scotia, Halifax: the Dominion Building (David Stirling, 1861 to 1868; the gallery since 1988).

The record's pin stands on the Dominion Building, 1741 Hollis Street, the gallery's main home: a three-and-a-half-storey
Italianate palazzo in Nova Scotia sandstone, built as the post office and customs house. The gallery also uses the
first two floors of the Provincial Building to the south, across Ondaatje Court; that office block is not drawn here.
OpenStreetMap outlines the building well (way 553574590, about 39.6 by 18 m, with shallow centre projections on both
long sides) but gives it no height. Sources: the Canadian Register of Historic Places entry (dates, architect; gable
ends with pediments to east and west, two stone chimney flues, the Britannia statue), and photographs on Wikimedia
Commons from Hollis Street (the west gable and the north side) and from the north-east (east gable, Britannia).
Published: dates, storeys, the plan from the mapped outline. Estimated from the photographs: the cornice at 17 m, the
pediments and roof ridge at 22 m, the chimneys at 25 m, the statue on the east gable's apex to about 25 m.
`along` runs from the Hollis Street gable (along = 0) east-north-east to the Bedford Row gable (along = 39.6); `out`
runs south-south-east, from the north side (out = -18) to the south side (out = 0), towards Ondaatje Court.
"""


def draw(h):
    s = h.site(70.5, 44.6483298, -63.5731097)
    part = h.part
    corners = [(0.0, 0.0), (-0.2, -18.0), (14.0, -18.0), (14.0, -19.0), (25.9, -19.0), (25.9, -18.4), (39.6, -18.1),
               (39.5, -0.1), (25.9, -0.1), (25.9, 0.6), (14.1, 0.6), (14.1, 0.0)]
    outline = [s.ring(corners)]
    p = [[outline, 0, 16.2, 0, '', None, 0]]
    # The heavy dentilled cornice, standing a little proud of the walls.
    p.append(part(s.box(-0.5, 40.0, -18.5, 0.5), 16.2, 17.0))
    # The sandstone plinth and the cornice over the ground floor.
    p.append(part(s.box(-0.3, 39.8, -18.3, 0.3), 0, 1.0))
    p.append(part(s.box(-0.3, 39.8, -18.3, 0.3), 6.0, 6.6))
    # The roof: a ridge from gable to gable, with a pediment at each end (the end walls stand up into the gable).
    p.append(part(s.box(0, 39.6, -18.0, 0), 17.0, 22.0, 5.0, 'gabled'))
    # The centre projections on the long sides rise a little above the cornice as parapets.
    p.append(part(s.box(14.0, 25.9, -19.0, -17.0), 17.0, 18.2))
    p.append(part(s.box(14.1, 25.9, -1.0, 0.6), 17.0, 18.2))
    # The two stone chimney flues, on the north slope near the east end and the south slope near the west end.
    p.append(part(s.box(30.0, 32.0, -14.5, -12.5), 17.0, 25.0))
    p.append(part(s.box(7.5, 9.5, -5.5, -3.5), 17.0, 25.0))
    # Britannia on the apex of the east gable.
    p.append(part(s.box(38.2, 39.6, -9.7, -8.3), 21.0, 25.2, 1.5, 'pyramidal'))
    # Its mark: the Hollis Street gable end, pediment over three rows of round-arched windows.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From Hollis Street at the corner of the north side, looking east-south-east at the west gable.
    return {'o': outline, 'p': p, 'v': 100, 'g': mark}
