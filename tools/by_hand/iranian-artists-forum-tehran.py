"""Iranian Artists Forum (Khaneh Honarmandan), Artists' Park, Iranshahr Street, Tehran: a brick army building of the
first Pahlavi reign, turned into the forum in 1998 (from the press and a draft encyclopedia article).

One long thin range with a cross wing at each end and a taller one in the middle, whose flat brick face over the pool is
the front; a narrower brick bay stands before it with a small round balcony. The cross wings have hipped metal roofs, the
links between them flat ones, the western with ten small pyramid roof-lights. On the park's side two rounded halls fill
the corners. The Iranshahr Theatre, in a like building 90 m to the east, is not part of it.

Measured: the outline from OpenStreetMap (way 841633654), which satellite imagery (Esri) confirms; the rounded halls and
the roofs from that imagery. OpenStreetMap's height, 30 m, is wrong. Estimated: the front 10.6 m and its bay 8.3 m, scaled
from a straight-on photograph; links 7 m, end wings 8 m to the eaves and the rounded halls 6.5 m are guesses, as trees
hide them. Seen: the middle of the south front, from above.

`along` runs east (bearing 88.9), `out` runs south to the pool; 0, 0 is the record's pin, in the middle of the building.
"""
import math


def draw(h):
    s = h.site(88.9, 35.7093302, 51.4208364)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape):
        p.append([[ring], base, top, rise, shape, None, 0])

    # The end wings and the two links.
    for a0, a1 in ((-41.1, -29.4), (29.4, 41.1)):
        roof(box(a0, a1, -11, 9), 0, 10, 2, 'hipped')
    p.append(part(box(-29.4, -5.8, -4.9, 4.7), 0, 7))
    p.append(part(box(5.8, 29.4, -4.9, 4.7), 0, 7))
    p.append(part(box(6, 11, -4.9, 4.5), 7, 7.8))
    # The middle: the tall front, its hipped roof behind the wall head, and the wide back.
    p.append(part(box(-5.9, 5.9, -5, 9), 0, 9.6))
    p.append(part(box(-6.1, 6.1, 8.2, 9.2), 0, 10.6))
    roof(box(-5.9, 5.9, -9, 8.2), 9.6, 11, 1.4, 'hipped')
    roof(box(-11, 11, -11.2, -4.6), 0, 10.6, 1.6, 'hipped')
    # The bay before the front, its balcony and the steps.
    p.append(part(box(-2.9, 2.9, 9, 10.6), 0, 8.3))
    p.append(part(s.arc(0, 10.6, 0, 1.6, 0, 180, 12), 2.9, 4))
    p.append(part(box(-3.4, 3.4, 9, 12.4), 0, .6))
    # The ten roof-lights of the western link.
    for a in (-26.8, -22.4, -18, -13.6, -9.2):
        for o in (-1.7, 2.5):
            roof(box(a - 1, a + 1, o - 1, o + 1), 7, 7.9, .9, 'pyramidal')
    # The rounded halls on the park's side: a round one under a low faceted roof, a drop-shaped one with a flat roof.
    p.append(part(box(-22.5, -14.5, -7.5, -4.9), 0, 6))
    roof(s.circle(-20.4, -10.6, 6.8, 14), 0, 7.4, 1.2, 'cone')
    drop = [(28.6 - 7.6 + 7.6 * math.cos(math.radians(t)), -9 - 7 * math.sin(math.radians(t))) for t in range(0, 121, 12)]
    p.append(part(s.ring([(28.6, -4.9)] + drop + [(12.6, -11.5), (15, -9), (17, -4.9)]), 0, 6.5))

    outline = [(41.1, -11), (29.4, -11), (28.6, -4.9)] + drop + [(12.6, -11.5), (15, -9), (17, -4.9), (11, -4.9), (11, -11.2),
               (-11, -11.2), (-11, -4.9), (-14.5, -4.9)] + [(-20.4 + 6.8 * math.cos(math.radians(t)), -10.6 - 6.8 * math.sin(math.radians(t))) for t in range(-30, 211, 20)] + [
               (-26.3, -4.9), (-29.4, -4.9), (-29.4, -11), (-41.1, -11), (-41.1, 9), (-29.4, 9), (-29.4, 4.7), (-5.9, 4.7), (-5.9, 9),
               (5.9, 9), (5.9, 4.7), (29.4, 4.7), (29.4, 9), (41.1, 9)]
    # The brick front: the bay with its sign, the round balcony over the door, a tall window either side.
    mark = ['###########',
            '###########',
            '##.......##',
            '##.#####.##',
            '#..##.##..#',
            '#..##.##..#',
            '#..#####..#',
            '#..##.##..#',
            '####...####']
    return {'o': [s.ring(outline)], 'p': p, 'v': 340, 'g': mark}
