"""VDNKh, Moscow: the Central Pavilion (Pavilion No. 1), the exhibition's main building and its landmark
(Georgy Shchuko and Yevgeny Stolyarov, 1951-1954, on the site of the 1939 pavilion).

The record is the whole exhibition ground; it is drawn as its central building, which stands under the pin
(OpenStreetMap relation 12859332, "Павильон № 1 (Центральный)", Wikidata Q4139210). Sources: OpenStreetMap's outline
and its two tower parts; Esri World Imagery over the roof (the concave front court, the tower at the middle of the
block); Wikimedia Commons photographs "Главный павильон.jpg" (the front from the Central Alley), "VDNKh pavilion
from above, Moscow, Russia.jpg" (from above, from the south-east) and "Main Pavilion and Friendship of the Peoples
Fountain (2015).jpg" (the rear from the north-west). Published: the height with the spire and star, 97 m (mos.ru;
Russian Wikipedia gives 90 m). Measured from OpenStreetMap: the block, about 56 m across the front and 80 m deep, and
the colonnaded tier, 26.6 by 25.3 m. Estimated from the photographs, scaled to 97 m: the main block 23 m, the
colonnaded tier to 42 m, the square upper tower to 63 m, the bronze crown to 71.5 m, the gilded spire to 91.5 m and
the star above it. The upper tower's width (11.5 m) is taken from the photographs; OpenStreetMap maps it narrower.

`along` runs with the main front (bearing 47.7, to the north-east); `out` runs square to it towards the front and
the Central Alley (south-east); both are counted from the middle of the tower.
"""
import math


def draw(h):
    # The middle of the tower: 9.1 m west and 3.3 m north of the pin, the middle of OpenStreetMap's tier.
    k = math.cos(math.radians(h.pin[0])) * 111320
    s = h.site(47.7, h.pin[0] + 3.3 / 111320, h.pin[1] - 9.1 / k)
    part = h.part
    p = []
    # The main block with its colonnades and attic, on OpenStreetMap's outline (the concave court at the front).
    outline = [
        (-11.5, 47.1), (-13.9, 49.8), (-21.5, 43.0), (-50.3, 16.6), (-56.9, 10.7), (-54.3, 7.9), (-44.2, -3.2),
        (-45.4, -4.2), (-41.8, -8.0), (-32.7, -18.0), (-23.6, -28.0), (-20.3, -31.6), (-18.0, -29.5), (-4.3, -44.6),
        (-1.6, -47.5), (0.8, -45.3), (4.3, -42.2), (6.6, -40.1), (6.4, -39.3), (6.5, -33.8), (8.2, -28.5),
        (11.3, -24.0), (13.4, -22.2), (15.5, -20.5), (20.6, -18.3), (26.0, -17.6), (30.7, -18.4), (32.0, -17.1),
        (34.0, -15.3), (37.3, -12.1), (40.0, -9.6), (37.6, -7.0), (23.5, 8.5), (24.8, 9.6), (21.5, 13.2),
        (12.4, 23.1), (3.3, 33.1), (-0.3, 37.0), (-1.3, 36.0)]
    o = [[round(h.pin[1] + e / k, 6), round(h.pin[0] + n / 111320, 6)] for e, n in outline]
    o.append(o[0])
    p.append(part(o, 0, 23.0))
    # The tower, in steps: a solid plinth with the sculpture group, the colonnaded tier and its cornice.
    p.append(part(s.box(-15.5, 15.5, -15.0, 15.0), 23.0, 26.0))
    p.append(part(s.box(-13.3, 13.3, -12.65, 12.65), 26.0, 40.0))
    p.append(part(s.box(-14.3, 14.3, -13.6, 13.6), 40.0, 42.0))
    # The square upper tower with pilasters, and its attic step.
    p.append(part(s.box(-5.75, 5.75, -5.75, 5.75), 42.0, 60.0))
    p.append(part(s.box(-5.0, 5.0, -5.0, 5.0), 60.0, 63.0))
    # The bronze crown of sheaves, the gilded spire and the star facing the alley.
    p.append(part(s.circle(0, 0, 3.0, 24), 63.0, 71.5, 7.0, 'dome'))
    p.append(part(s.circle(0, 0, 1.2, 16), 71.5, 91.5, 20.0, 'cone'))
    p.append(part(s.box(-2.8, 2.8, -0.3, 0.3), 91.5, 97.0))
    # Its mark: the front as seen down the Central Alley, star, spire and tower over the colonnaded block.
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The camera looks north-west up the Central Alley at the front.
    return {'o': [o], 'p': p, 'v': 317, 'g': mark}
