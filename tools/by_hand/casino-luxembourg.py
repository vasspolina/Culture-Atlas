"""Casino Luxembourg - Forum d'art contemporain, 41 rue Notre-Dame, Luxembourg: the former Casino bourgeois (Pierre Funck
and Pierre Kemp, 1880 to 1882, neo-Baroque), turned into an exhibition house for the 1995 European Capital of Culture
(conversion from 1993), with the glass pavilion called the Aquarium on its garden side towards the boulevard Roosevelt.

Sources: OpenStreetMap (way 53087985, "Casino Luxembourg", 3 levels; way 557327264, the Aquarium), Esri World Imagery
(the roofs from above), and Wikimedia Commons photographs: the entrance front on the rue Notre-Dame ("Casino
Luxembourg rue Notre-Dame 01.jpg", seen from the east), the garden front square on ("Casino Luxembourg bd Roosevelt
01.jpg") and from the south-west ("Casino (Stad).jpg"). No published dimensions were found.

The mapped outline is right and kept: a range 37.4 m along the rue Notre-Dame and 17 m deep, with the festival hall
standing 2.6 m out of the garden side in the middle (along 13.7 to 28.1), and the Aquarium, 31.4 m by 6.4 m, in front
of it. The massing from the photographs and the aerial view: at the west end a three-storey block under a tall hipped
roof; on the street a two-storey range under a slate mansard with dormers, with the entrance bay in the middle rising
to a curved pediment; on the garden side the hall, five tall arched windows under a row of oculi, between two end
pavilions with curved pediments, the hall's own roof behind them, and lower two-storey bays with dormers either side.
All heights are estimates, scaled from the square-on garden photograph (the hall 14.4 m wide): the garden cornices of
the side bays 11.8 m, the west block's cornice 14.3 m and its roof 19 m, the hall's entablature 16.2 m and its
pediments 17.4 m, the hall roof 19.3 m, the main mansard 18.8 m over a 12 m street cornice, the entrance bay 16.2 m
with its pediment to 17.8 m, the Aquarium 4.5 m.

`along` runs east along the rue Notre-Dame (bearing 87.4) from the street front's west corner; `out` runs south, away
from the street, so the street front is at out = 0, the garden front at out = 17, the hall's front at 19.6 and the
Aquarium's outer face at 26.
"""


def draw(h):
    s = h.site(87.4, 49.6098521, 6.1269004)
    part = h.part
    p = []
    # The west block, three storeys under a tall hipped roof.
    p.append(part(s.box(0, 10.5, 0, 17.0), 0, 19.0, 4.7, 'hipped'))
    # The street range under its slate mansard, the full length east of the west block.
    p.append(part(s.box(10.5, 37.4, 0, 12.0), 0, 18.8, 6.8, 'mansard'))
    # The lower two-storey bays with dormers on the garden side, either side of the hall.
    p.append(part(s.box(10.5, 13.7, 12.0, 17.0), 0, 15.5, 3.7, 'mansard'))
    p.append(part(s.box(28.1, 37.4, 12.0, 17.0), 0, 15.5, 3.7, 'mansard'))
    # The festival hall, standing out of the garden front, and its roof behind the entablature.
    p.append(part(s.box(13.7, 28.1, 12.0, 19.6), 0, 16.2))
    p.append(part(s.box(14.5, 27.3, 12.5, 19.0), 16.2, 19.3, 3.1, 'hipped'))
    # The hall's two end pavilions with their curved pediments.
    for a in (13.7, 24.9):
        p.append(part(s.box(a, a + 3.2, 16.0, 19.8), 0, 16.6))
        p.append(part(s.box(a + 0.2, a + 3.0, 18.8, 19.8), 16.6, 17.4, 0.8, 'round'))
    # The entrance bay on the rue Notre-Dame, rising above the mansard's eaves to its curved pediment.
    p.append(part(s.box(17.0, 25.5, -0.3, 4.0), 0, 16.2))
    p.append(part(s.box(18.0, 24.5, -0.3, 1.5), 16.2, 17.8, 1.6, 'round'))
    # The Aquarium, the glass pavilion on the garden side.
    aquarium = s.ring([(13.7, 19.5), (1.5, 19.7), (1.6, 26.1), (32.9, 25.7), (32.8, 19.4), (28.1, 19.6)])
    p.append(part(aquarium, 0, 4.5))
    # The ground it covers, as OpenStreetMap outlines it.
    o = s.ring([(17.1, 0.0), (0.0, 0.0), (0.0, 16.9), (13.7, 16.9), (13.7, 19.5), (28.1, 19.6), (28.1, 17.0),
                (37.4, 17.0), (37.5, 0.1)])
    # Its mark: the garden front, the hall's five arches under the oculi between the two pediments, the Aquarium below.
    mark = ['.###...###.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '###########',
            '#.........#',
            '###########']
    # Seen from the boulevard Roosevelt: the camera looks north at the garden front.
    return {'o': [o, aquarium], 'p': p, 'v': 357, 'g': mark}
