"""Te Ara, Cook Islands Museum of Cultural Enterprise, Ara Tapu, Muri, Rarotonga (opened 2017).

A steel shed clad in white sheet under one low gable, two storeys inside. The long side faces the road with a timber
balcony on posts along its whole length, painted with hibiscus flowers; the balcony turns the corner onto the south
gable end, which carries the museum's name above the car park.

Sources: four photographs captioned with the museum's name (two on alamy.com, one on tripadvisor.com, one on
exhibitist.net, 2024): the road front, the front from both ends, the south gable end with its sign. Plan: the roof on
Esri's aerial, 22.8 by 30 m; OpenStreetMap's outline (way 800800317) has the same size and bearing but lies about 11 m
west of that roof, while its road lies within 4 m of the aerial's; the building is drawn where the aerial has it,
moved 4 m west with the road. Its place is sure to about 5 m.
Heights are read from the photographs, none is published: eaves 6.5 (two storeys; four and a half car heights on the
gable end), ridge 7.8, balcony floor 3.

`along` runs north-north-east (bearing 21.4) from the middle of the building, 13 m east of the record's pin; `out` runs
east-south-east, towards the road.
"""


def draw(h):
    s = h.site(21.4, -21.2591983, -159.733795)
    B = lambda a0, a1, o0, o1, b, t, r=0, shape='': h.part(s.box(a0, a1, o0, o1), b, t, r, shape)
    p = [B(-15, 15, -11.4, 11.4, 0, 7.8, 1.3, 'gabled'),
         # the balcony along the road front and round the south corner, on posts
         B(-15, 15, 11.4, 14.4, 2.8, 3.1),
         B(-18, -15, 2, 14.4, 2.8, 3.1)]
    p += [B(a - 0.1, a + 0.1, 14.1, 14.3, 0, 2.8) for a in (-17.8, -14.9, -10, -5, 0, 5, 10, 14.9)]
    p += [B(-17.9, -17.7, o - 0.1, o + 0.1, 0, 2.8) for o in (2.2, 8)]
    return {'o': [s.ring([(-18, 2), (-18, 14.4), (15, 14.4), (15, -11.4), (-15, -11.4), (-15, 2)])], 'p': p, 'v': 291, 'g': [
        '....###....',
        '.#########.',
        '###########',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}
