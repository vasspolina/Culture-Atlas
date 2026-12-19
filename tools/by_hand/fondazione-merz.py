"""Fondazione Merz, Via Limone 24, Borgo San Paolo, Turin: the former heating plant of the Officine Lancia (1936),
converted for the foundation by Giovanni Fassiano and Cesare Roluti and opened in 2005.

Sources: Divisare's project page (Beppe Giardino's photographs: the south front on Via Limone seen face on, with the
rounded corner and the two tiers of factory glazing, and the hall inside); Wikimedia Commons "Torino - Fondazione Merz
- esterno.JPG" (the rounded corner with Lawrence Weiner's lettering, seen from the south-west) and "Torino - Fondazione
Merz - cortile interno con la vasca.JPG" (the back, from the sunken tank court: lower wings with terraces and a white
stair tower that rises above the hall); Esri World Imagery (the hall's roof, 15 m across, and the strip of lower
volumes along its east side); OpenStreetMap's outline (way 182886373), which matches the aerial and is kept as it is.
Published: the hall about 10 m high inside and on average over 15 m wide (Divisare); 3,200 m2 in all. Estimated: the
parapet at 12.5 m (from the window tiers and the 10 m hall over a raised floor), the rounded corner's radius, the east
wings' heights (from the courtyard photograph), the stair tower at about 16.5 m and its flue at 18.5 m.
`along` runs up the west front on Piazzale Chiribiri, from the corner on Via Limone northwards (bearing 19); `out`
runs east along Via Limone. The frame's origin is the south-west corner.
"""
import math


def draw(h):
    s = h.site(19, 45.0619745, 7.6426032)
    part = h.part
    p = []

    def north(o):
        # The north end is skewed: it runs from along 36.1 at the west front to along 42.6 at out 22.
        return 36.1 + (o + 0.8) * (6.5 / 22.8)

    # The hall: one tall volume, its south-west corner rounded where the glazing wraps round it.
    r = 4.0
    arc = [(r + r * math.cos(math.radians(t)), r + r * math.sin(math.radians(t))) for t in range(180, 271, 10)]
    hall = arc + [(north(-0.8), -0.8), (north(15.0), 15.0), (0.8, 15.0)]
    p.append(part(s.ring(hall), 0, 12.5))
    # Plant on the hall's roof, towards its east side.
    p.append(part(s.box(20.0, 25.0, 10.0, 14.0), 12.5, 14.8))
    p.append(part(s.box(27.0, 31.0, 9.0, 13.5), 12.5, 14.5))

    # The east strip, lower: a tall block with big windows at the south, two-storey wings with terraces behind.
    p.append(part(s.ring([(0.8, 15.0), (1.2, 21.7), (14.0, 21.8), (14.0, 15.0)]), 0, 11.0))
    p.append(part(s.ring([(14.0, 15.0), (14.0, 21.8), (30.0, 21.9), (30.0, 15.0)]), 0, 7.5))
    p.append(part(s.ring([(30.0, 15.0), (30.0, 21.9), (36.9, 22.0), (north(22.0), 22.0), (north(15.0), 15.0)]), 0, 8.0))
    # The white stair and lift tower beside the tank court.
    p.append(part(s.box(22.0, 26.0, 17.0, 21.5), 0, 16.5))
    # The landing that joins the tower's top to the hall roof, and the steel flue that stands beside the tower.
    p.append(part(s.box(22.5, 25.5, 15.0, 17.0), 12.5, 13.1))
    p.append(part(s.box(26.4, 27.2, 20.6, 21.4), 0, 18.5))
    # The low wing at the north-east corner, by the tank court.
    p.append(part(s.ring([(36.9, 22.0), (38.1, 30.5), (44.4, 28.6), (north(22.0), 22.0)]), 0, 4.5))

    o = [[7.6426032, 45.0619745], [7.6428687, 45.0619214], [7.643021, 45.0622234], [7.6431273, 45.0622094],
         [7.6431315, 45.0622683], [7.6427426, 45.0622833], [7.6426032, 45.0619745]]
    # Its mark: the front on Via Limone, the rounded corner at the top left, two tiers of glazing over the plinth.
    mark = ['...########',
            '.##########',
            '###########',
            '#..#..#..##',
            '###########',
            '#..#..#..##',
            '###########',
            '###########']
    # Seen from the corner of Via Limone and Piazzale Chiribiri, looking north-east at the rounded corner.
    return {'o': [o], 'p': p, 'v': 45, 'g': mark}
