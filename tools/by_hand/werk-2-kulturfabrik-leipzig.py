"""WERK 2 - Kulturfabrik Leipzig, Kochstrasse 132: Halle A, the three-aisled iron foundry hall of 1886 in which the
association holds its large events (date and form: the chronicle on werk-2.de). Only this hall is drawn. The brick wings
round the yard are let to offices, associations and shops (list of tenants on werk-2.de), and no photograph shows the
outside of the smaller Halle D, which stands among them.

Sources: OpenStreetMap part 1518419391 ("Werk 2 Halle A"); the 1 m surface model, LoD2 model and aerial of the state of
Saxony; photographs of the yard gable, lettered HALLE A (lialo.com, leipzig.travel, kreative-produktionsstaedte.de).

Measured above the paving of the yard (7.7 m above the reader's zero): ridge of the nave 12.9 m, its eaves 10.4, the flat
aisles 8.7. A man at the door in one photograph gives about 12.4 m for the gable, which agrees. The ground is about 3 m
lower behind the hall. The mapped hall also takes in the strip south of the aisle, which the aerial shows as open ground.
The stepped top of the gable, its wheel and lettering are ornament and are left out.

`along` runs east-north-east (bearing 66) with the nave, towards the yard; `out` runs to the south-south-east.
"""


def plane(h, s, pts, low, high, fall):
    """A roof plane over a piece of ground: `low` to `high` metres, falling towards the compass bearing `fall`."""
    q = h.part(s.ring(pts), 0, high, round(high - low, 2), "skillion")
    q[5] = fall % 360
    return q


def draw(h):
    s = h.site(66, 51.31005, 12.37105)
    a0, a1 = -28.3, 29.2
    parts = [
        plane(h, s, [(a0, 1.0), (a1, 1.0), (a1, 6.2), (a0, 6.2)], 10.4, 12.9, 336),
        plane(h, s, [(a0, 6.2), (a1, 6.2), (a1, 11.4), (a0, 11.4)], 10.4, 12.9, 156),
        h.part(s.box(a0, a1, -5.2, 1.0), 0, 8.7),
        h.part(s.box(a0, a1, 11.4, 16.9), 0, 8.7),
    ]
    return {'o': [s.box(a0, a1, -5.2, 16.9)], 'p': parts, 'v': 246,
            'g': ['.....#.....', '...#####...', '..#######..', '..##...##..', '###########', '###########', '####...####', '####...####']}
