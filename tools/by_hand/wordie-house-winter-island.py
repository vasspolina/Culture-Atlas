"""Wordie House (Base F), Winter Island, Argentine Islands, Antarctica (built January 1947 by the Falkland Islands
Dependencies Survey, from timber, corrugated sheet and packing cases; no architect; Historic Site and Monument 62).

A one-storey timber hut on a small flat point on the south shore of Winter Island, with the sea just in front of it
to the south. It was put up and added to in several builds, and it reads as a row of black sheds under dark metal
roofs with pale green trim, about 21 m long east to west. Seen from the north, where most photographs are taken, the
tallest part stands in the middle of the row and turns its gable north, with a six-pane window, a little proud of
the rest; to the west of it a lower block runs east-west under its own ridge; to the east a low link with an almost
flat roof leads to a small block at the end of the row whose gable also faces north. The red double door under the
WORDIE HOUSE sign is in a south-facing gable, towards the landing. Two stove pipes rise from the roofs.

Sources: OpenStreetMap way 486213124, named Wordie House, a plain 20.5 by 6.1 m rectangle squared to the compass
(drawn in one edit in 2017); the Antarctic Treaty visitor site guide, whose site map puts the hut at the south-east
of Winter Island with the landing directly in front of the entrance; and Google's satellite image of the point,
where the roofs show at about 0.125 m a pixel: four roofs in a row 21 m long, the middle one standing 2 m further
north than the others, the corrugations of the middle and east roofs running east-west (ridges north-south) and
those of the west block and the link running north-south (ridges east-west). Photographs seen: the visitor site
guide's two views (from the north, and of the south door), and the Wikimedia Commons pictures "Wordie House 2" (from
the hill behind, looking over it to the water), "Wordie House 01", "02" and "06", "Wordie House, Antarctica" (the
middle gable straight on, with the link to its left and the west block to its right) and "Wordie House, Winter Island
(Base F)" (the north row).

No dimension of the hut is published. The plan (lengths along the row and depths) is measured on the satellite image
and is good to about half a metre; the heights are estimates scaled from the doors and windows in the photographs:
the middle gable 2.6 m to the eaves and 3.9 m to the ridge, the west block 3.6 m, the east block 3.4 m, the link
2.8 m. The satellite image lies about 10 m north-east of OpenStreetMap's rectangle (and of OpenStreetMap's
coastline, traced from other imagery); the model keeps OpenStreetMap's position, centred on its rectangle, so that it
sits right against the map's shore.

The pin of the record (-65.25, -64.2667) is a rounded position about 560 m west-north-west of the hut, in the sea
west of Winter Island; the hut stands at about -65.25112, -64.25435, where the model is drawn.

`along` runs east along the row (bearing 90) from the west end of the hut, `out` runs south, towards the shore and
the landing, from the north face of the middle gable.
"""

CENTRE = (-65.2511232, -64.2543487)     # centre of OpenStreetMap way 486213124
A0, O0 = -10.55, -3.5                    # the centre of the plan below, in along/out from its own origin


def draw(h):
    s = h.site(90, *CENTRE)
    P = h.part

    def box(a0, a1, o0, o1):
        return s.box(a0 + A0, a1 + A0, o0 + O0, o1 + O0)

    p = [
        P(box(0.0, 6.6, 2.3, 7.3), 0, 3.6, 1.3, 'gabled'),      # west block, ridge east-west
        P(box(6.6, 13.2, 0.0, 7.0), 0, 3.9, 1.3, 'gabled'),     # middle gable, ridge north-south, standing proud
        P(box(13.2, 16.2, 2.0, 6.4), 0, 2.8, 0.3, 'skillion'),  # the low link
        P(box(16.2, 21.1, 0.6, 6.6), 0, 3.4, 1.1, 'gabled'),    # east block, ridge north-south
        P(box(9.8, 10.1, 4.2, 4.5), 3.2, 5.0),                  # stove pipe on the middle roof
        P(box(16.9, 17.2, 3.5, 3.8), 2.8, 4.3),                 # stove pipe at the east end
    ]
    o = [s.ring([(a + A0, b + O0) for a, b in [
        (0.0, 2.3), (6.6, 2.3), (6.6, 0.0), (13.2, 0.0), (13.2, 2.0), (16.2, 2.0), (16.2, 0.6), (21.1, 0.6),
        (21.1, 6.6), (16.2, 6.6), (16.2, 6.4), (13.2, 6.4), (13.2, 7.0), (6.6, 7.0), (6.6, 7.3), (0.0, 7.3)]])]
    g = ['......#....',
         '.....###...',
         '.#..#####..',
         '###.#######',
         '###.#######',
         '#####...###',
         '#####...###',
         '###########',
         '###########']
    return {'o': o, 'p': p, 'v': 180, 'g': g}
