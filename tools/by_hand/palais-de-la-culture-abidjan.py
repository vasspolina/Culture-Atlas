"""Palais de la Culture Bernard Binlin Dadié, Treichville, Abidjan: built by China, opened 1999, on the lagoon facing
the Plateau. An open-air theatre under a fan-shaped canopy on columns stands on the water's edge, its white stage tent
at the hub of the fan; a three-storey crescent wraps round the back of it; behind the crescent stand the main hall
with its fly tower, an octagonal hall to the south and a low pavilion with a glass octagon to the north.

Sources: the Esri aerial (zoom 19) for every position and plan size; OpenStreetMap ways 184806009 (the halls) and
336759033 (the open-air theatre) agree with it. Photographs: the palace's own site (abidjan-palaisdelaculture.net),
a drone view from the lagoon (pouvoirsafrique.com, 2023) and views across the lagoon (mangalis.com, rezoivoire.net).

No height is published. Read from the photographs: the crescent has three storeys (13 m); the canopy's edge stands
level with its top; the auditorium roof is about one and a half times, the fly tower a little over twice the
crescent; the octagonal hall steps up in three (5, 12, 18 m). The long shed on the shore is a guess at 7 m.

along runs east, out runs south (bearing 90), from 5.31246, -4.01282. The fan's hub is at (-40, 20).
"""
import math


def draw(h):
    s = h.site(90, 5.31246, -4.01282)
    P = []
    hub = (-40, 20)
    A0, A1 = -73, 118          # the fan opens to the east-south-east

    def ring(pts, base, top, roof=0, shape=''):
        P.append(h.part(s.ring(pts), base, top, roof, shape))

    def arc(r0, r1, d0, d1, base, top):
        P.append(h.part(s.arc(hub[0], hub[1], r0, r1, d0, d1), base, top))

    def octagon(a, o, r, turn):
        return [(a + r * math.cos(math.radians(turn + 45 * i)), o + r * math.sin(math.radians(turn + 45 * i))) for i in range(8)]

    # Open-air theatre: the stepped seats, the canopy on its columns, the stage tent at the hub.
    arc(16, 27, A0, A1, 0, 2)
    arc(27, 37, A0, A1, 0, 5)
    arc(37, 46, A0, A1, 0, 8)
    for i in range(9):
        t = math.radians(A0 + 6 + (A1 - A0 - 12) * i / 8)
        P.append(h.part(s.circle(hub[0] + 45 * math.cos(t), hub[1] + 45 * math.sin(t), .7, 8), 8, 11.5))
    arc(10, 47, A0, A1, 11.5, 13)
    P.append(h.part(s.circle(hub[0], hub[1], 10, 24), 0, 12.5))
    arc(0.1, 24, A1, A0 + 360, 0, 1.5)           # the stage platform over the water

    # The crescent behind the seats, and the glazed drum where it meets the main hall.
    arc(50, 62, -19, 68, 0, 13)
    P.append(h.part(s.circle(17, 47, 5.5, 16), 0, 17, 3, 'dome'))

    # Main hall: the lower wings round it, the auditorium, the fly tower and the blocks against it.
    ring([(21, 27), (63, 47), (45, 83), (5, 63)], 0, 14)
    ring([(24, 34), (55, 50), (41, 77), (11, 62)], 14, 20)
    ring([(60, 50), (74, 58), (61, 84), (46, 77)], 0, 28)
    ring([(61, 39), (75, 46), (71, 55), (57, 48)], 0, 20)
    ring([(41, 79), (53, 85), (47, 95), (36, 89)], 0, 16)
    ring([(73, 42), (85, 62), (78, 75), (71, 59)], 0, 5)

    # Octagonal hall to the south: terrace, hall, lantern.
    ring([(-37, 95), (3, 79), (15, 125), (-22, 137)], 0, 5)
    ring(octagon(-10, 107, 21, 6), 5, 12)
    ring(octagon(-5, 112, 11, 6), 12, 18, 2, 'pyramidal')

    # Pavilion to the north with its glass octagon.
    ring([(22, 1), (39.8, -4.5), (43.1, -12.3), (56.5, -17.6), (65.7, 7.9), (30, 19)], 0, 8)
    ring(octagon(55, -3, 10, 0), 8, 12, 4, 'pyramidal')

    # Shed on the shore.
    ring([(-93, 49), (-79, 44), (-63, 90), (-77, 94)], 0, 7, 2, 'gabled')

    halls = [(13.6, 118.8), (-20.6, 130.7), (-30.1, 124.8), (-37.8, 101.6), (-34.7, 90.6), (-18.6, 82.7), (-21.3, 75.0),
             (-5.7, 66.8), (9.8, 53.2), (16.0, 37.7), (19.3, 18.0), (17.4, 2.7), (39.8, -4.5), (43.1, -12.3), (56.5, -17.6),
             (65.7, 7.9), (28.0, 20.2), (49.2, 32.7), (74.9, 33.5), (84.1, 59.1), (72.5, 66.2), (63.3, 86.8), (66.0, 98.1),
             (46.3, 105.8), (35.3, 100.7), (39.4, 91.8), (7.4, 69.8), (-1.5, 77.5)]
    theatre = [(hub[0] + 47 * math.cos(math.radians(a)), hub[1] + 47 * math.sin(math.radians(a))) for a in range(A0, A1 + 1, 10)] + \
              [(hub[0] + 24 * math.cos(math.radians(a)), hub[1] + 24 * math.sin(math.radians(a))) for a in range(A1, A0 + 360, 12)]
    return {
        'o': [s.ring(theatre), s.ring(halls), s.ring([(-93, 49), (-79, 44), (-63, 90), (-77, 94)])],
        'p': P,
        'v': 112,           # from the lagoon, into the fan
        'g': ['.....###...',
              '.....###...',
              '...#####...',
              '..#######..',
              '.#########.',
              '###########',
              '#..#####..#',
              '#...###...#',
              '#...###...#'],
    }
