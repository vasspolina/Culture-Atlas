"""National Museum Cardiff, Cathays Park (Arnold Dunbar Smith and Cecil Brewer; begun 1912, opened 1922 and 1927; east
wing and lecture theatre 1932, west wing 1967, courtyard galleries 1993).

OpenStreetMap outlines the museum well (relation 11230494, about 80 m along the front and 115 m deep, with the round
lecture theatre on its north-east side) but stands it at one height of 19 m, with no dome. The outline is kept here,
simplified to 0.6 m, and the building is stood on it from photographs on Wikimedia Commons: the entrance front from
Gorsedd Gardens Road (two oblique views), the east side from the car park, and the view from the City Hall clock tower
over the roofs to the dome. Published (Cadw listing 13694): the entrance faces south-east; one storey on a basement; a
recessed portico of paired Doric columns with an attic above; three-bay wings either side whose middle bays project,
with columns in antis and sculpture groups on their attics; a semicircular dome on an octagonal drum, about 30 m high;
the semicircular lecture theatre in the east wing. Estimated from the photographs: walls to the cornice 13.5 m, the
portico 12.5 m, the attics 16.5 to 18.5 m, the drum 23 m and 22 m across, the dome 16 m across with its crown at 32 m
(a little over the listed 30 m, which the photographs suggest is the hall's), the rear corner blocks 15.5 m, the middle
galleries and courts 11 m, the lecture theatre 10 m.

`along` runs north-east along the entrance front (bearing 52.8), from the west wing towards the lecture theatre; `out`
runs south-east, towards the street: the front stands at out = 57, the steps reach out = 65, the back at out = -58.
The pin is the origin, inside the building.
"""

# The mapped outline (OpenStreetMap way 22821244), as (along, out) in metres from the pin.
OUTLINE = [(-40.2, -51.0), (-40.2, -36.4), (-38.7, -35.9), (-38.7, 5.0), (-40.4, 5.1), (-40.4, 20.0), (-38.8, 20.3),
           (-38.6, 23.5), (-39.1, 56.8), (-32.2, 57.2), (-31.7, 59.2), (-20.1, 59.1), (-19.6, 56.7), (-12.8, 56.9),
           (-12.8, 55.9), (12.6, 56.4), (11.1, 56.9), (11.1, 59.3), (13.6, 59.3), (13.7, 58.4), (18.9, 58.5),
           (18.9, 57.6), (17.0, 57.9), (17.1, 56.8), (19.6, 57.2), (20.0, 59.0), (31.4, 59.1), (32.0, 57.0),
           (38.8, 56.9), (39.0, 46.7), (37.8, 46.6), (38.2, 20.0), (40.4, 20.0), (40.4, 7.8), (42.5, 5.8), (42.3, 0.5),
           (49.0, -2.2), (53.0, -6.6), (54.7, -10.0), (55.8, -16.0), (54.9, -20.9), (50.9, -27.2), (48.1, -29.5),
           (42.6, -31.6), (42.6, -37.0), (40.5, -38.9), (40.7, -50.7), (39.1, -50.8), (39.1, -55.7), (31.9, -55.8),
           (31.9, -57.9), (27.5, -58.0), (27.5, -56.9), (24.5, -56.9), (24.5, -58.1), (20.4, -58.1), (20.4, -52.2),
           (18.4, -52.2), (18.2, -35.7), (15.3, -35.8), (15.3, -33.5), (6.4, -33.5), (3.9, -35.1), (-3.9, -35.1),
           (-6.2, -33.5), (-10.1, -33.5), (-10.1, -36.5), (-17.8, -36.7), (-17.5, -52.7), (-19.6, -52.8),
           (-19.6, -58.1), (-23.9, -58.1), (-23.9, -56.8), (-26.8, -56.8), (-26.9, -58.2), (-31.3, -58.3),
           (-31.3, -55.9), (-38.6, -55.9), (-38.5, -51.4)]
# The granite steps before the portico (OpenStreetMap way 1452854467).
STEPS = [(16.2, 58.4), (16.4, 64.8), (-16.5, 64.6), (-16.5, 61.6), (-11.4, 61.6), (-11.3, 57.0), (-12.8, 56.9),
         (-12.8, 55.9), (12.6, 56.4), (11.1, 56.9), (11.1, 59.3)]


def draw(h):
    import math
    s = h.site(52.8)
    part = h.part
    box = s.box
    p = []
    # The front range: the two three-bay wings, each with its projecting middle bay and sculpture attic.
    for a0, a1, b0, b1 in ((-39.0, -12.8, -31.7, -20.1), (12.6, 38.9, 20.0, 31.4)):
        p.append(part(box(a0, a1, 36, 57), 0, 13.5))
        p.append(part(box(a0 + 1.5, a1 - 1.5, 38, 55), 13.5, 16.5))
        p.append(part(box(b0, b1, 44, 59.1), 0, 13.5))
        p.append(part(box(b0 + 0.6, b1 - 0.6, 46, 58.4), 13.5, 18.5))
    # The recessed portico, and the attic with the inscription standing back over it.
    p.append(part(box(-12.8, 12.6, 44, 56.2), 0, 12.5))
    p.append(part(box(-13.5, 13.5, 38, 51.5), 0, 16.5))
    p.append(part(s.ring(STEPS), 0, 1.8))
    # The side ranges: the west wing (1967) and the east wing (1932).
    p.append(part(box(-39.5, -18, -36, 36), 0, 13.5))
    p.append(part(box(18, 40.5, -38, 36), 0, 13.5))
    # The rear corner blocks, with tall round-headed windows on their returns.
    for a0, a1 in ((-39.0, -17.6), (18.3, 39.5)):
        p.append(part(box(a0, a1, -57, -36), 0, 15.5))
        p.append(part(box(a0 + 1.5, a1 - 1.5, -55.5, -37.5), 15.5, 17.5))
    # The galleries round the hall, lower, leaving the two light courts open (along +-11..20, out 21..30).
    p.append(part(box(-18, 18, -35, 21), 0, 11.0))
    p.append(part(box(-18, 18, 30, 36), 0, 11.0))
    p.append(part(box(-11, 11, 21, 30), 0, 11.0))
    # The lecture theatre: a half round on the east wing.
    ring = [(42.4 + 13.4 * math.cos(math.radians(t)), -16.0 + 15.6 * math.sin(math.radians(t))) for t in range(-90, 91, 10)]
    p.append(part(s.ring(ring), 0, 10.0))
    # The entrance hall: the octagonal drum, 22 m across, and the semicircular dome on it.
    a, o = 0.0, 30.0
    drum = [(a + 11.9 * math.cos(math.radians(22.5 + 45 * i)), o + 11.9 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    p.append(part(s.ring(drum), 0, 23.0))
    p.append(part(s.circle(a, o, 8.6), 23.0, 24.0))
    p.append(part(s.circle(a, o, 8.0), 24.0, 31.5, 7.5, 'dome'))
    p.append(part(s.circle(a, o, 1.3, 12), 31.0, 32.0))
    # Its mark: the dome on its drum over the attic, the portico of columns between the two wings.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '..#######..',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Gorsedd Gardens Road, looking north-west at the entrance front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 323, 'g': mark}
