"""Wole Soyinka Centre for Culture and Creative Arts, the former National Arts Theatre, Iganmu, Lagos.

The ribbed drum with a saddle-shaped roof, like a military cap, on a wide round deck with four black fan-shaped canopies.
The contract with the Bulgarian builders dates from 1973 and it follows the Palace of Culture and Sports in Varna; it
reopened after renovation on 1 October 2025. Published: a height of a little over 31 m (the theatre's own site). The deck
and canopies are OpenStreetMap's outline (92 m to the canopies' edge). The drum is drawn concentric with the deck, radius
41.5 m, measured on a satellite view (Esri World Imagery); OpenStreetMap has it 15 m further south, where a leaning
aerial picture would put its roof. The other heights are scaled from the 31 m on photographs of the front and the side
(Flickr): deck 10.6 m, the rim 19.5 m at the sides, 24.5 m at the back. The high front faces north-northwest: a side
view from the Eko Bridge has it on the right with the railway station's long roof behind, which fixes the direction.
Drawn with 24 ribs; there are nearer 30.
`along` (0 degrees) runs from the middle to the front, bearing 337; angles run clockwise.
"""
import math


def draw(h):
    s = h.site(337)
    p = []

    def arc(r0, r1, d0, d1, base, top, n=6):
        p.append(h.part(s.arc(0, 0, r0, r1, d0, d1, n), base, top))

    def disc(r, base, top, n=48):
        p.append(h.part(s.circle(0, 0, r, n), base, top))

    def rim(deg):
        c = math.cos(math.radians(deg))
        return 19.5 + (10.5 if c > 0 else 5.0) * c * c

    # The round base and the deck that overhangs it.
    disc(56, 0, 9.2)
    disc(63, 9.2, 10.6)
    # The four fans of canopies, stepped down outwards, their edge lifted clear of the ground.
    for d0, d1 in ((-65, -17), (18, 66), (115, 163), (198, 247)):
        arc(56, 86, d0 + 1, d1 - 1, 0, 3.0, 8)
        arc(56, 92, d0, d1, 3.0, 6.8, 8)
        arc(56, 78, d0, d1, 6.8, 8.4, 8)
    # The ramps up to the front and back doors, on either side of a sunken way.
    for mid in (0, 180):
        for d0, d1 in ((mid - 16, mid - 6), (mid + 6, mid + 16)):
            for r1, top in ((92, 1.2), (82, 2.5), (72, 3.8)):
                arc(56, r1, d0, d1, 0, top, 3)
    # The drum: two glazed storeys, each wider than the one below, with a ledge over each.
    disc(37.2, 10.6, 14.0)
    disc(38.8, 14.0, 14.6)
    disc(38.0, 14.6, 17.8)
    disc(39.8, 17.8, 18.5)
    # The dark upper wall and the roof's edge, rising to the front and, less, to the back; the roof sags between them.
    N = 24
    for i in range(N):
        mid = 360 / N * i
        top = round(rim(mid), 1)
        arc(33, 40.6, mid - 7.5, mid + 7.5, 18.5, top - 0.9, 2)
        arc(33, 41.5, mid - 7.5, mid + 7.5, top - 0.9, top, 2)
    centre = 22.0
    for i in range(12):
        mid = 30 * i
        arc(18, 33, mid - 15, mid + 15, 18.5, round(centre + (rim(mid) - centre) * 0.5, 1), 4)
    disc(18, 18.5, centre, 24)
    # The white ribs, standing out from the wall and past the roof's edge.
    for i in range(N):
        d = 360 / N * (i + 0.5)
        arc(37.5, 42.8, d - 0.6, d + 0.6, 10.6, round(rim(d) + 1.0, 1), 1)

    def edge(d0, d1, r):
        return [(r * math.cos(math.radians(d0 + (d1 - d0) * k / 8)), r * math.sin(math.radians(d0 + (d1 - d0) * k / 8))) for k in range(9)]
    outline = s.ring(edge(-65, -17, 92) + edge(-17, 18, 63) + edge(18, 66, 92) + edge(66, 115, 63) + edge(115, 163, 92) + edge(163, 198, 63)
                     + edge(198, 247, 92) + edge(247, 295, 63))
    # Its mark: the cap on its ribs, over the long low deck.
    mark = ['...#####...',
            '.#########.',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '...........',
            '###########',
            '.#########.']
    # Opens on the high front, a little from its side, so that the roof's dip shows.
    return {'o': [outline], 'p': p, 'v': 190, 'g': mark}
