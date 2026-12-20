"""Hvitträsk, Hvitträskintie 166, Luoma, Kirkkonummi (Gesellius, Lindgren and Saarinen, 1901-1903; north wing rebuilt
after the fire of 1922 to Eero Saarinen's design).

The studio home stands on a ridge above Lake Vitträsk, which lies to its west and north-west; the courtyard, with the
restaurant building across it, is to the east. Sources: OpenStreetMap's footprint (way 282791819, named Hvitträsk,
wikidata Q3609412), which is rectilinear and believable, and photographs on Wikimedia Commons: "Villa Hvittorp 05.2013.jpg"
and "Hvitträskin sisäpiha.jpg" (the courtyard side: the steep shingled gable of the south house, two white chimneys,
the long low roof running north), "Villa Hvittorp 19.05.2013.jpg" (the south house from the south-east), "Hvittrask-1.jpg"
(the lake side: the white two-storey north wing with a round corner bay, the low link on its stone wall) and
"Hvitträsk 2022-09-09.jpg" (the south house from the lake, hipped on that side). No heights are published; every
height here is estimated from the photographs, with the courtyard as ground (the lake side stands a storey lower on
rock, which the model does not show). Plan dimensions come from the footprint.

`along` runs north-north-east (bearing 19) along the house from the south house to the north wing; `out` runs east-
south-east, towards the courtyard. The pin is the frame's origin and lies inside the footprint.
"""

OUTLINE = [[24.5198482, 60.1815976], [24.5199219, 60.1815851], [24.5199341, 60.181583], [24.5199497, 60.1815803],
           [24.5200177, 60.1815688], [24.5200093, 60.1815565], [24.5201232, 60.1815372], [24.5201347, 60.1815352],
           [24.5201262, 60.1815228], [24.5201171, 60.1815096], [24.5199917, 60.1815309], [24.5199804, 60.1815145],
           [24.5198286, 60.1812934], [24.5199217, 60.1812776], [24.5199493, 60.1812729], [24.5198423, 60.181117],
           [24.5196742, 60.1811456], [24.5196576, 60.1811484], [24.51961, 60.1811565], [24.5195967, 60.1811588],
           [24.5195811, 60.1811614], [24.5196157, 60.1812117], [24.5196269, 60.1812281], [24.5195795, 60.1812362],
           [24.519696, 60.1814058], [24.5197434, 60.1813977], [24.5198074, 60.1814908], [24.5197782, 60.1814957]]


def draw(h):
    s = h.site(19, 60.181346, 24.519759)
    part = h.part
    p = []

    def ridge_out(q):
        q[6] = 1        # the ridge runs along `out`, the gable faces the courtyard
        return q

    # The south house (the Saarinens' wing): yellow ground floor, dark shingled upper floor and a steep gable to the
    # courtyard; a lower bay on its south side and a small porch on the lake side.
    p.append(ridge_out(part(s.box(-19.0, -6.5, -2.6, 12.7), 0, 13.5, 8.0, 'gabled')))
    p.append(part(s.box(-22.6, -19.0, -2.6, 12.7), 0, 7.0, 2.5, 'hipped'))
    p.append(part(s.box(-16.8, -14.8, -5.4, -2.6), 0, 4.0))
    # The studio block between the south house and the long wing: two storeys under a hipped roof.
    p.append(part(s.box(-6.5, 5.2, -5.5, 5.5), 0, 12.0, 6.0, 'hipped'))
    # Two white chimneys where the studio block meets the south house, and a third further north.
    p.append(part(s.box(-6.4, -5.2, 1.0, 2.6), 9.0, 15.0))
    p.append(part(s.box(-3.4, -2.2, 2.6, 4.2), 9.0, 14.5))
    p.append(part(s.box(1.5, 2.3, -1.0, -0.2), 9.0, 13.0))
    # The low link on its stone wall: one storey under the long roof seen from the courtyard.
    p.append(part(s.box(5.2, 16.1, -2.7, 5.5), 0, 8.5, 5.0, 'gabled'))
    # The north wing (rebuilt 1923-29): white, two storeys, hipped, with a round bay at its south-west corner and a
    # low porch to the courtyard at its north end.
    p.append(part(s.box(16.1, 28.1, -5.5, 5.5), 0, 11.0, 5.0, 'hipped'))
    p.append(part(s.circle(17.8, -5.3, 2.2, 16), 0, 7.5, 1.6, 'cone'))
    p.append(part(s.box(21.0, 22.0, 0.5, 1.5), 8.0, 13.0))
    p.append(ridge_out(part(s.box(23.7, 26.7, 5.5, 12.8), 0, 4.5, 1.5, 'gabled')))

    # Its mark: the courtyard view, the steep gable at the left, the chimneys, the long roof running away to the right.
    mark = ['..#........',
            '.###.#.#...',
            '.###.#.#...',
            '#####.###..',
            '##########.',
            '###########',
            '#.#.#######',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The camera stands in the courtyard and looks west-north-west at the gable and the long wing.
    return {'o': [OUTLINE + [OUTLINE[0]]], 'p': p, 'v': 285, 'g': mark}
