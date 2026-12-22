"""The Rooms, 9 Bonaventure Avenue, St. John's, Newfoundland and Labrador (PHB Group: Philip Pratt, Charles Henley,
Paul Blackwood; finished 2004, opened 29 June 2005), on the site of Fort Townshend above the harbour.

The building takes its form from the gable-roofed sheds of the outport fishing "rooms": three big gabled halls clad in
pale stone under red metal roofs, joined by a flat-roofed central block and a stepped glass atrium, with a small stone
gabled porch at the entrance on the plaza side (north-west). From the harbour and downtown the halls read as a row of
gables over the roofs of the town; that is the side it is known from.

Sources: OpenStreetMap way 39694944 "The Rooms" (one outline, building:levels 5, no heights), which matches the
Esri World Imagery 0.1 m aerial (leaf-off, near vertical) to about 1 m; its outline is kept. The halls, the flat roofs
and the skylight box are placed from that aerial. Photographs seen: Wikimedia Commons "The Rooms (North face), St.
John's, Newfoundland, Canada", "The Rooms (Southeast face)...", "The Rooms Main Entrance side", "The Rooms St John's NL
Canada", "The Rooms, St John's NL", "The Rooms.JPG" (from the harbour), "TheRoomsStJohnsNewfoundland". Published: five
storeys and a basement (SkyscraperPage); no height is published. Estimated: every height, from the photographs scaled
by doors, people and a pickup truck: the north hall's eave about 16 m above the plaza and its ridge about 26 m, the
west hall a little lower, the glass tiers about 9 and 13 m, the central block about 17.5 m (just above the halls' eaves, as the glass reads in the north views) with a skylight box to 20 m.
The south-east hall stands on ground falling toward Harvey Road and its ridge runs into the central block, so it is
drawn lower. Hall plans from the aerial: north hall 33 x 24 m (ridge east-west), west hall 34 x 20.5 m (ridge
north-east), south-east hall 22 m wide (ridge north-west to south-east, gable on Harvey Road). The dark lower flat
roof on the east side is drawn at 15 m, a low strip along the north at 8 m.

Frames: `n0` is h.site(0) at the pin: `along` runs north, `out` east. `d45` is h.site(45) at the pin: `along` runs
north-east (with the west hall's ridge), `out` south-east (toward the harbour). Metres.
"""

OUTLINE = [[-52.7119733, 47.5661453], [-52.7122465, 47.5659492], [-52.712075, 47.5658234], [-52.7120046, 47.5657718],
           [-52.7118176, 47.5659028], [-52.711603, 47.565758], [-52.7115086, 47.5658101], [-52.7114142, 47.5657464],
           [-52.7112082, 47.5659028], [-52.7109507, 47.5660939], [-52.7110022, 47.5664472], [-52.7115257, 47.5664182],
           [-52.7117541, 47.5662307], [-52.7119168, 47.5661077], [-52.7119733, 47.5661453]]


def gable(s, a0, a1, o0, o1, eave, ridge):
    """A gabled hall; the page runs the ridge with the box's longer side."""
    return [[s.box(a0, a1, o0, o1)], 0, ridge, ridge - eave, 'gabled', None, 0]


def draw(h):
    n0 = h.site(0)
    d45 = h.site(45)
    part = h.part
    p = []

    def ne(pts):          # (east, north) pairs in the north frame
        return n0.ring([(n, e) for e, n in pts])

    # The three gabled halls.
    p.append(gable(n0, 8.2, 31.9, -4.5, 28.6, 16, 26))         # north hall, ridge east-west, eave to the plaza
    p.append(gable(d45, -57.0, -23.3, -28.3, -7.7, 15, 24))    # west hall, ridge north-east, gable to the atrium
    p.append(gable(d45, -24.0, -2.0, 5.0, 31.3, 12, 21))       # south-east hall, gable to Harvey Road

    # The flat-roofed central block, between the halls, and the skylight box on it.
    central = d45.ring([(-21.8, -21.2), (-2.4, -23.2), (7.7, -13.6), (21.5, 0.7), (10.3, 11.9), (7.2, 8.9),
                        (6.7, 17.5), (-9.0, 18.0), (-15.2, 12.9), (-27.9, 14.4), (-25.8, -10.0)])
    p.append(part(central, 0, 17.5))
    p.append(part(d45.box(-17.0, -8.0, 3.0, 12.0), 17.5, 20))

    # The dark lower flat roof on the east side, from the north hall round to the south-east hall.
    p.append(part(ne([(28.6, 31.9), (39.1, 31.9), (40.6, -0.4), (20.7, -23.5), (7.1, -9.9), (15.7, -1.2),
                      (15.7, 8.2), (28.6, 8.2)]), 0, 15))
    # A low strip along the north side of the north hall.
    p.append(part(n0.box(31.9, 37.8, -2.0, 37.5), 0, 8))

    # The stepped glass atrium on the plaza side, and the stone porch at the entrance.
    p.append(part(d45.box(-22.0, -2.4, -25.0, -21.2), 0, 9))
    p.append(part(d45.box(-2.4, 8.0, -26.0, -13.6), 0, 13))
    p.append(part(d45.box(-2.4, 4.0, -22.0, -13.6), 13, 17))
    p.append([[d45.box(-13.5, -6.5, -29.0, -20.0)], 0, 11, 4, 'gabled', None, 0])

    # Its mark: the row of gables seen from the harbour, the middle one standing behind and above.
    mark = ['.....#.....',
            '....###....',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '###########',
            '###########']
    # Seen from the harbour side, looking north-north-west up the hill.
    return {'o': [OUTLINE], 'p': p, 'v': 320, 'g': mark}
