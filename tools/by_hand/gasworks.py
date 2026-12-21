"""Gasworks, 155 Vauxhall Street, Kennington, London SE11: a three-storey Victorian warehouse painted white.

The record is the organisation (gallery, residencies and artists' studios, founded 1994). Gasworks has the building
to itself: it bought the freehold for about 1.1 million pounds and had HAT Projects refurbish the whole building
(2.1 million pounds, reopened September 2015) without extending it. The gallery is on the ground floor and the
studios are on the two floors above (Wallpaper, AJ Buildings Library, The Art Newspaper). The building was built as a
storage depot. Its architect and date were not found. It does not stand on Vauxhall Grove, which is a separate
street near Bonnington Square.

Sources: OpenStreetMap way 1119554312 (name Gasworks, 155 Vauxhall Street, entrance node on the street wall). The
footprint here is that outline as mapped: a 14.4 m front on Vauxhall Street and about 16.5 m deep, with a notch at
the south-west back corner where the southern strip is only 9 m deep. In the AJ Buildings Library photographs
(Hufton + Crow) the street front is white-painted brick, three storeys of arched windows, a flat parapet and the
black entrance and goods doors. An interior photograph of a top-floor studio shows a timber-trussed pitched ceiling,
so a low pitched roof sits behind the parapet. No height is published. The 10.5 m parapet (three warehouse storeys)
and the 1.5 m pitch above it are estimates. No aerial photograph was checked, so the ridge direction is a guess.

Frame: `along` runs north-north-west (bearing 344) along the Vauxhall Street wall from its south corner; `out` runs
east-north-east into the plot.
"""

OUTLINE = [[-0.1156250, 51.4852016], [-0.1156043, 51.4851565], [-0.1155681, 51.4850773], [-0.1154445, 51.4851010],
           [-0.1154655, 51.4851350], [-0.1153599, 51.4851574], [-0.1154003, 51.4852491], [-0.1156250, 51.4852016]]


def draw(h):
    part = h.part
    s = h.site(344, 51.4850773, -0.1155681)
    p = [
        # The whole warehouse to the parapet.
        part(OUTLINE, 0, 10.5),
        # The low pitched roof behind the parapet, over the deep part of the plan.
        part(s.box(4.6, 14.6, 0.5, 16.0), 10.5, 12.0, 1.5, 'gabled'),
        # The roof over the shallow southern strip.
        part(s.box(0.5, 4.6, 0.5, 8.5), 10.5, 11.5, 1.0, 'gabled'),
    ]
    # The mark: the white street front, a flat parapet, three rows of windows, the entrance below the middle.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '#.##...#..#',
            '####...#..#',
            '###########']
    # Seen from Vauxhall Street to the west-south-west, looking east-north-east at the front.
    return {'o': [OUTLINE], 'p': p, 'v': 74, 'g': mark}
