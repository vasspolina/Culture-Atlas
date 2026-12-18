"""Pyongyang International Cinema House, Yanggak Island, Pyongyang: the hall of the Pyongyang International Film
Festival. No architect, date or dimension was found in the sources read.

The record is the festival; its pin (38.996, 125.748) falls on the building OpenStreetMap names Pyongyang International
Cinema House (way 23735531, amenity cinema), which a festival photograph confirms: the entrance carries the house's
name and the festival's banner. It is a round concrete building, about 130 m across: a tall podium whose outer wall
is a pinwheel of curved pieces, each stepping out from the last; over its back half a wide ribbed drum with a low
cone of a roof (the great hall); and out of the back of that drum a taller plain drum.
Sources: the mapped outline (one ring, no heights, no parts), used as it is for the ground and the podium; and
photographs on Wikimedia Commons: "North Korea-Pyongyang-Yanggakdo-0w.jpg" and "North Korea 011 (6160876102).jpg",
both from the Yanggakdo Hotel to the north-east, looking down on the north-east and east sides and all the roofs;
"Pyongyang International Film Festival 2014 (15326268396) (2).jpg", the entrance steps square on. The west and south
sides were not seen: there the podium follows the mapped outline at the lower height the hotel views show for the
back roofs.
Nothing is published, so every height and both drums are estimates from the first hotel view, scaled by the mapped
outline (about 116 m across as seen from the hotel): podium about 21 m at the front (four tall storeys over a
basement) and about 15 m behind; wide drum about 60 m across, its wall to 32 m, cone to 35 m; tall drum about 35 m
across, to 48 m. The drums' places come from the same view: the wide drum midway across and well back from the near
wall, the tall drum behind its middle and a little to the west.
`along` runs north-east (bearing 50) with the straight entrance wall, which faces the forecourt on the north-west;
`out` runs south-east. The frame's origin is the middle of the wide drum.
"""

# The mapped outline, [lon, lat], from OpenStreetMap way 23735531 (18 Dec 2026).
RING = [[125.748103, 38.995027], [125.748001, 38.995075], [125.747942, 38.995107], [125.747897, 38.995066],
        [125.747819, 38.995121], [125.747745, 38.995188], [125.747684, 38.995168], [125.747653, 38.995213],
        [125.747626, 38.995277], [125.747614, 38.995324], [125.747542, 38.995329], [125.74755, 38.995411],
        [125.747564, 38.995453], [125.747497, 38.995481], [125.747544, 38.995554], [125.747577, 38.995588],
        [125.747495, 38.995622], [125.747565, 38.995683], [125.74763, 38.99573], [125.747677, 38.995755],
        [125.747608, 38.995864], [125.747704, 38.995898], [125.747792, 38.995917], [125.74779, 38.99598],
        [125.747851, 38.995983], [125.747916, 38.995981], [125.747935, 38.996056], [125.747976, 38.996052],
        [125.748011, 38.996046], [125.748047, 38.996038], [125.748083, 38.996105], [125.748128, 38.996095],
        [125.748165, 38.996079], [125.748244, 38.996145], [125.74835, 38.996219], [125.748438, 38.996275],
        [125.748565, 38.996354], [125.74869, 38.996431], [125.74874, 38.996384], [125.748783, 38.996331],
        [125.748908, 38.996385], [125.748959, 38.996261], [125.748985, 38.996133], [125.748987, 38.996003],
        [125.748981, 38.99597], [125.749079, 38.995962], [125.749067, 38.995891], [125.749036, 38.995803],
        [125.748992, 38.99572], [125.748933, 38.995642], [125.748917, 38.995625], [125.748992, 38.995587],
        [125.748925, 38.995517], [125.748844, 38.995453], [125.748754, 38.995403], [125.748814, 38.995298],
        [125.748774, 38.995283], [125.748707, 38.995264], [125.748652, 38.995253], [125.748678, 38.995167],
        [125.74864, 38.995161], [125.748655, 38.995146], [125.74868, 38.995161], [125.748712, 38.99513],
        [125.74873, 38.995111], [125.748706, 38.995096], [125.748709, 38.995094], [125.74862, 38.995039],
        [125.748617, 38.995042], [125.748593, 38.995027], [125.748576, 38.995043], [125.748542, 38.995076],
        [125.748567, 38.995091], [125.748509, 38.995147], [125.748468, 38.995145], [125.748458, 38.995041],
        [125.748353, 38.99505], [125.74824, 38.995071], [125.7482, 38.994994], [125.748103, 38.995027]]

PODIUM_BACK, PODIUM_FRONT = 15, 21
WIDE_R, WIDE_WALL, WIDE_TOP = 30, 32, 35
TALL_R, TALL_TOP = 17.5, 48


def draw(h):
    s = h.site(50, 38.995641, 125.748208)      # the middle of the wide drum
    # The front half, as the hotel views show it at full height: from the entrance wall on the north-west round the
    # north-east and east to the office block on the south-east (corners 30 to 59 of the mapped ring).
    front = RING[30:60] + [RING[30]]
    parts = [
        h.part(RING, 0, PODIUM_BACK),
        h.part(front, 0, PODIUM_FRONT),
        h.part(s.circle(0, 0, WIDE_R, 48), 0, WIDE_TOP, WIDE_TOP - WIDE_WALL, 'cone'),
        h.part(s.circle(-14, 6, TALL_R, 36), 0, TALL_TOP),
    ]
    return {'o': [RING], 'p': parts, 'v': 214, 'g': [
        '...#####...',
        '...#####...',
        '...#####...',
        '.#########.',
        '.#########.',
        '###########',
        '###########',
        '###########',
    ]}
