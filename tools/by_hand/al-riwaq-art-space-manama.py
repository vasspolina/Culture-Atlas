"""Al Riwaq Art Space, Manama: the Bank House, Al Guful (Gufool).

Al Riwaq (founded 1998 in a villa in Adliya, which it left in 2018) has occupied the whole of the Bank House since
2022: a detached villa in its own walled garden, formerly the residence of Standard Chartered Bank's directors
(reported 1955 to 2008). The record's text and pin both point here, and OpenStreetMap names the compound
"Al Riwaq Art Space" (way 1114705723); that way is the whole walled plot (about 4,500 m2, garden and a tennis court
included), not the house, so the outline here is the house only.

Sources: Esri World Imagery at zoom 19 (the only view of the outside found: flat roofs with parapets, a two-storey
main block with a lower wing along its south side and a small one at its east end); interior photographs on
bahrain.com (a full staircase, so two storeys; upper-floor windows over the garden). No published dimensions or
architect. Every figure is estimated: plan from the aerial image (about 0.27 m a pixel), heights from the storey
count (2 x 3.5 m plus parapet; the single-storey wings 4 m). The large white flat block east of the house, inside the
same compound, is left out: nothing shows that it is part of the art space.

Frame: `along` runs with the long side of the house, bearing 76 (west-south-west to east-north-east), from its
north-west corner; `out` runs square to it, towards the south-south-east and the street.
"""


def draw(h):
    s = h.site(76, 26.223198, 50.566093)
    P = h.part
    main = s.box(0, 21, 0, 10)
    south = s.box(-1.5, 20, 10, 15)
    east = s.box(21, 25, 1.5, 8.5)
    parts = [
        P(main, 0, 7.6),                         # two-storey main block
        P(s.box(0.4, 20.6, 0.4, 9.6), 7.6, 8.2),  # parapet line read as a thin roof step
        P(s.box(8, 11.5, 3, 6.5), 8.2, 10.2),     # stair head on the roof (seen in the aerial image)
        P(south, 0, 4.0),                        # single-storey wing / covered terrace along the south side
        P(east, 0, 4.0),                         # small single-storey wing at the east end
    ]
    outline = s.ring([(0, 0), (21, 0), (21, 1.5), (25, 1.5), (25, 8.5), (21, 8.5), (21, 10),
                      (20, 10), (20, 15), (-1.5, 15), (-1.5, 10), (0, 10)])
    return {
        'o': [outline],
        'p': parts,
        'v': 346,
        'g': [
            '...........',
            '....##.....',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
