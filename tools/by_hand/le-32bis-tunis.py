"""Le 32Bis, 32 bis rue Ali Ben Ghedhahem, Tunis: the former Philips headquarters (built 1953; original architect
not recorded), turned into an art space from 2015 and renovated by Mamia Taktak before it reopened as a contemporary
art centre in February 2022.

The building stands on the south side of Rue Ali Ben Ghedhahem, in the block between Rue du 18 Janvier 1952 and the
lane to the west. Its street front is a flat white box of four levels: a ground floor framed in grey stone and
concrete, with the entrance in the middle, under a projecting concrete band; above it two floors of continuous ribbon
windows between white spandrel bands (painted with a mural of workers and birds), and a tall blind band at the top.
Behind the street block the building runs back through the block under a white flat roof crossed by bands of
skylights. 32bis.org describes two renovated buildings, 4,000 m2 in all, the second over 2,000 m2 on three levels
for exhibitions; the press speaks of a ground floor and three floors.

Where it stands: OpenStreetMap maps the gallery as a point (node 9148150382, "Le 32Bis", 32 Rue Ali Ben Gedhahem)
3 m from the record's pin, but no building outline around it. The Esri World Imagery tiles at zoom 19 show there
the one bright white roof on that side of the street, a rectangle square to the street; the outline is traced from
it (corners good to a metre or two; the street front sits about 4 m from the street's centreline as OpenStreetMap
maps it). The pin falls on the roof, about 7 m in from the street front.

Sources: the centre's own photograph of the street front, taken straight on (32bis.org, "DSF_8149"); the Esri aerial
view. Published: the 1953 date, the four levels, the 4,000 m2 and the three exhibition levels of the second building.
Measured from the aerial view: 17.0 m of street front, 34 m deep; the line between the street block and the rear
part 11 m back from the street; the skylight bands. Estimated from the photograph, scaled to that width and to
the people in front of it: the ground floor 4.6 m, the front 14.5 m high. Estimated without a view from the side or
the back: the rear part 12 m high (three levels; the aerial view does not show whether it is lower than the street
block), and the skylights 0.6 m above the roof.

`along` runs east-north-east along the street front from its west corner; `out` runs south-south-east, from the
street front into the block.
"""


def draw(h):
    # The west corner of the street front, traced from the aerial view; the street runs at bearing 83.3.
    s = h.site(83.3, 36.7951445, 10.1837093)
    part = h.part
    W, D, F = 17.0, 34.0, 11.0      # street front, depth, depth of the street block
    p = []
    # The street block: the ground floor, set back a little behind its stone frame.
    p.append(part(s.box(0.6, W - 0.6, 0.3, F), 0, 4.6))
    # The stone frame of the ground floor: its two ends and the piers beside the entrance.
    for a0, a1 in [(0, 0.6), (W - 0.6, W), (6.6, 7.2), (10.6, 11.2)]:
        p.append(part(s.box(a0, a1, 0, F if a0 in (0, W - 0.6) else 0.6), 0, 4.6))
    # The projecting concrete band over the ground floor.
    p.append(part(s.box(-0.1, W + 0.1, -0.3, 1.0), 4.3, 4.9))
    # The white upper floors and the blind top band of the street front.
    p.append(part(s.box(0, W, 0, F), 4.6, 14.5))
    # A skylight in the roof of the street block.
    p.append(part(s.box(7.0, 11.4, 5.5, 10.5), 14.5, 15.0))
    # The rear part, the exhibition floors, through the block.
    p.append(part(s.box(0, W, F, D), 0, 12.0))
    # The bands of skylights across its roof, as the aerial view shows them.
    for a0, a1, o0, o1 in [(7.0, 12.6, 13.0, 15.5), (2.5, 9.5, 19.0, 21.5), (6.0, 11.0, 27.5, 30.0)]:
        p.append(part(s.box(a0, a1, o0, o1), 12.0, 12.6))
    ring = s.box(0, W, 0, D)
    # Its mark: the street front, the top band, two ribbon windows, the framed ground floor and the door.
    mark = ['###########',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#...#.#...#',
            '#...#.#...#']
    # Looking south-south-east across Rue Ali Ben Ghedhahem at the street front.
    return {'o': [ring], 'p': p, 'v': 173, 'g': mark}
