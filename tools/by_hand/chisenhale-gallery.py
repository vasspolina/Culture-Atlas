"""Chisenhale Gallery, London: the ground floor of Chisenhale Works (Chisenhale Art Place), 64-84 Chisenhale Road, Bow.

The record is an organisation, not a building of its own: the gallery is the ground floor of a former veneer factory
(CHN Veneers, built 1942-43, closed 1972), which it shares with Chisenhale Studios on the upper floors and Chisenhale
Dance Space. This draws that whole building, once; no other drawing covers it.

Sources: the OpenStreetMap outline (way 303003722, "Chisenhale Art Place", tagged wikipedia en:Chisenhale Gallery),
taken as it is; the Wikipedia article (dates, use); the Commons photograph of the street front (Chisehale_Gallery.jpg),
looking north-east along Chisenhale Road. It shows a red-brick range of a tall ground floor and two upper floors of
industrial windows, a steep tiled mansard storey with dormers, and a narrow stair bay near the north-east end rising
a little above the roof. No heights are published: ground floor 4.5 m, upper floors 3.9 m each (eaves 12.3 m) and the
mansard 3.5 m (15.8 m) are estimated from the photograph against the three-storey terrace beside it. The deeper
north-east half (towards the Hertford Union Canal) is taken from the outline; I saw no photograph of the canal side,
so its rear part is drawn flat at eaves height, an estimate.

Frame: `along` runs north-east along the street front from its south-west corner; `out` runs to the right of it,
south-east into Chisenhale Road, so the building lies at negative `out`.
"""


def draw(h):
    s = h.site(53.5, 51.5327758, -0.0401003)
    P = h.part
    eave, top = 12.3, 15.8
    outline = s.ring([(0, 0), (76.1, -0.1), (76.1, -8.1), (75.9, -21.9), (38.7, -22.5), (38.8, -12.2), (0, -11.8)])
    parts = [
        # the street range, three storeys of brick
        P(s.box(0, 76.1, -11.9, 0), 0, eave),
        # the mansard storey with its dormers along the street range
        P(s.box(0, 76.1, -11.9, 0), eave, top, top - eave, 'mansard'),
        # the deeper north-east half, behind the street range, towards the canal
        P(s.ring([(38.8, -11.9), (76.1, -11.9), (75.9, -21.9), (38.7, -22.5)]), 0, eave),
        # the stair bay near the north-east end, standing a little forward and above the roof
        P(s.box(64.5, 69.0, -4.0, 0.4), 0, top + 0.9, 1.6, 'gabled'),
    ]
    g = [
        "..#.#.#.#..",
        ".#########.",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
    ]
    return {'o': [outline], 'p': parts, 'v': 323.5, 'g': g}
