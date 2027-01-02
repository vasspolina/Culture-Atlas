"""Museum Prien (Heimatmuseum), Valdagno-Platz 2, Prien am Chiemsee, Bavaria.

An old craftsman's farmhouse in the market town (captions call it the historic joiner's house): one long white house of
two storeys and an attic under a single shallow gable roof that reaches far out over the walls on all sides. The painted
gable with the door faces south-west, to the little square.

Sources: OpenStreetMap way 115379761 (named Heimatmuseum, number 2), which follows the edge of the roof; Bavaria's state
aerial and its 20 cm surface model; the state's LoD2 building model, which follows the walls. Photographs of the front
with HEIMAT MUSEUM over the door: the town's tourism site, kultur-prien.de, whichmuseum, Alamy.
Measured: ridge 8.5, edge of the roof 5.1 at the sides, above the ground before the front (532.1 m above sea); the walls stand
1.3 to 2.1 m inside the edge of the roof. In the drawing the triangle of the front gable stands at the edge of the roof,
not under it: the page cannot draw a thin sloping roof.
Left out: chimneys, shutters, the painted surrounds, the fountain and the fenced garden.

`along` runs north-north-east from the front into the house (bearing 31.2), `out` south-east, from 47.856447, 12.343967.
"""


def draw(h):
    s = h.site(31.2, 47.856447, 12.343967)
    roof = h.part(s.box(-20.3, 20.5, -8.3, 8.2), 5.1, 8.5, 3.4, 'gabled')
    roof[5] = 121.2
    return {'o': [s.box(-20.3, 20.5, -8.3, 8.2)],
            'p': [h.part(s.box(-18.2, 19.6, -6.9, 6.5), 0, 5.1), roof],
            'v': 31.2, 'g': [
        '.....#.....',
        '...#####...',
        '.#########.',
        '####.#.####',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.##.##.#.',
        '.####.####.']}
