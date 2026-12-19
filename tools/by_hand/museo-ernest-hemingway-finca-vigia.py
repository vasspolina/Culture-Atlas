"""Museo Ernest Hemingway, Finca Vigia, San Francisco de Paula, Havana (house by Miguel Pascual y Baguer, 1886;
Hemingway's home 1939 to 1960; the tower added for Mary Hemingway in 1946 to 1947; a museum since 1962).

A one-storey house on a hilltop, white, with flat roofs behind a parapet, raised on a plinth above its terraces. The
entrance is an arched portico with a raised attic over it, set on the long south-east front, which a pergola terrace
continues to the south-west (Wikimedia Commons, "Hemingways House (3204609340).jpg", "Finca Vigia Main Entrance.jpg",
"Casa di Ernest Hemingway a Cuba 01.jpg"). Behind the house to the left, seen from the front, stands the square tower:
three storeys over a lower ground floor, a skirt of red tiles at the eaves round a flat roof terrace, a stair head on
the roof and an outside spiral stair from a balcony up to it ("Hemingways Tower (3204472844).jpg").

Plan: OpenStreetMap maps the house as a 16.3 by 13.4 m main block with two wings running north-east from it round a
patio (a U open to the north-east), and the tower as a 6.0 by 6.7 m square; Esri and Bing aerial views show the same
U and the red tower roof, but both lie about 4 m east and 2 m north of the mapped outlines while the neighbouring
buildings match, so the whole drawing is moved by that much. Published: the tower about 12 m high (cubadecentel.com),
three storeys. Estimated from the photographs: the plinth 1.0 m, the house's parapet at 6.0 m (high ceilings), the
wings at 5.6 m, the portico's attic at 7.0 m, the tower's eaves at 11.4 m, its tiles to 12.2 m and the stair head to
13.6 m; the portico's place on the front (from the views either side of it) and the tower's exact place (the mapped
square and the aerial roof differ by about 3 m; it is set between them).

`along` runs north-east (bearing 37), with the long fronts of the house; `out` runs south-east, towards the front and
the drive, so the front is at out = 6.9, the back at out = -6.5, the south-west end at along = -8.5 and the wings end
at along = 17.2 and 19. The origin is the pin moved 4 m east and 2 m north; the pin stands on the house.
"""
import math


def draw(h):
    lat, lon = h.pin
    k = math.cos(math.radians(lat)) * 111320
    s = h.site(37, lat + 2.0 / 111320, lon + 4.0 / k)
    part = h.part
    p = []
    # The plinth in front of the house: the terrace before the south-west part of the front, a walk along the rest.
    p.append(part(s.box(-8.5, -0.6, 6.9, 11.0), 0, 1.0))
    p.append(part(s.box(3.6, 19.0, 6.9, 8.0), 0, 1.0))
    # The main block: the rooms round the living room, under one flat roof behind a parapet.
    p.append(part(s.box(-8.5, 7.8, -6.5, 6.9), 0, 6.0))
    # The two wings round the patio: the north-west one, and the south-east one that carries the front on.
    p.append(part(s.box(7.8, 17.2, -8.7, -4.9), 0, 5.6))
    p.append(part(s.box(7.8, 19.0, 1.6, 6.9), 0, 5.6))
    # The portico on the front, its raised attic over the arch, and the steps up to it.
    p.append(part(s.box(-0.6, 3.6, 6.9, 9.2), 0, 7.0))
    p.append(part(s.box(-0.6, 3.6, 9.2, 11.0), 0, 0.6))
    # The pergola over the terrace in front of the south-west rooms: a thin roof on posts.
    p.append(part(s.box(-8.3, -1.2, 7.1, 10.8), 3.6, 3.9))
    for a in (-8.0, -4.7, -1.5):
        p.append(part(s.box(a, a + 0.3, 10.5, 10.8), 1.0, 3.6))
    # The tower, behind the south-west end: walls to the eaves, a skirt of tiles round the roof terrace, the stair head.
    ta, to = -15.0, -5.5
    p.append(part(s.box(ta - 3.0, ta + 3.0, to - 3.35, to + 3.35), 0, 11.4))
    p.append(part(s.box(ta - 3.5, ta + 3.5, to - 3.85, to + 3.85), 11.4, 12.2, 0.8, 'mansard'))
    p.append(part(s.box(ta - 1.6, ta + 1.2, to - 2.0, to + 0.8), 12.2, 13.6))
    # The balcony on its south-west side and the spiral stair that climbs from it to the roof.
    p.append(part(s.box(ta - 4.4, ta - 3.0, to + 0.6, to + 3.35), 7.2, 7.6))
    p.append(part(s.circle(ta - 3.8, to + 2.2, 1.0, 16), 7.6, 12.4))
    house = s.ring([(-8.5, -6.5), (7.8, -6.5), (7.8, -8.7), (17.2, -8.7), (17.2, -4.9), (7.8, -4.9), (7.8, 1.6),
                    (19.0, 1.6), (19.0, 8.0), (3.6, 8.0), (3.6, 11.0), (-8.5, 11.0)])
    tower = s.box(ta - 3.0, ta + 3.0, to - 3.35, to + 3.35)
    # Its mark: the front with the arched portico and its attic, the tower standing behind at the left.
    mark = ['.###.......',
            '.#.#.......',
            '.###.......',
            '.###.......',
            '.###..###..',
            '###########',
            '###########',
            '#.#.#...#.#',
            '#.#.#...#.#',
            '###########']
    # Seen from the drive, as in the photographs: the camera looks north-west at the front.
    return {'o': [house, tower], 'p': p, 'v': 307, 'g': mark}
