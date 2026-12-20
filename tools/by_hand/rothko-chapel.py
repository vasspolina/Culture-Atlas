"""Rothko Chapel, 3900 Yupon Street, Houston (Mark Rothko with Philip Johnson, then Howard Barnstone and Eugene
Aubry; opened 1971; restored with a new louvred skylight by Architecture Research Office, 2020).

A windowless brick building: an irregular octagon (four wide walls alternating with four short angled ones) set in a
Greek cross, with a rectangular arm north (the apse) and south (the entrance). Every wall rises to one flat parapet;
the skylight sits inside it and cannot be seen from the ground. The only thing in front of the walls is the low
entrance porch with its dark flat canopy, in the middle of the south arm, which faces the plaza and Barnett Newman's
Broken Obelisk in its reflecting pool, 54 m to the south.

Sources: OpenStreetMap way 87657067 "Rothko Chapel" (wikidata Q2956755), an 18-corner cross-octagon about 21 m
east-west and 23 m north-south, arms 9.6 m wide. Its outline is used as mapped; it fits the published room of about
52 by 56 ft (Rothko Chapel fact sheet) inside the walls. Published: the architects, the dates, the octagon in a
Greek cross, the room size. Photographs seen: Wikimedia Commons "Rothko Chapel 2010-04-18" (south front, square on,
a person in the door), "Rothko Chapel, Houston, Texas LCCN2011631006" (Carol Highsmith, across the pool) and "Rothko
Chapel A" (the east side from the street: all walls at one height). No height is published. Estimated: the parapet
at 8 m, scaled from the 9.6 m south arm and the person in the doorway; the porch 5.4 m wide, 2.7 m high and 1.2 m
deep, scaled the same way (it is not in the mapped outline).

Frame: along runs east, out runs south, from the centre of the mapped outline. The camera looks north (v = 0), at
the entrance front as it is seen from the obelisk.
"""

RING = [
    [-95.3962524, 29.7377084],
    [-95.3962521, 29.7376846],
    [-95.3962816, 29.7376585],
    [-95.3963094, 29.7376582],
    [-95.3963083, 29.7375722],
    [-95.3962837, 29.7375725],
    [-95.3962512, 29.7375448],
    [-95.3962507, 29.7375025],
    [-95.3962019, 29.737503],
    [-95.3961514, 29.7375035],
    [-95.3961519, 29.7375473],
    [-95.3961211, 29.7375746],
    [-95.3960942, 29.7375749],
    [-95.3960953, 29.7376584],
    [-95.3961216, 29.7376581],
    [-95.3961536, 29.7376854],
    [-95.3961539, 29.7377094],
    [-95.3962524, 29.7377084],
]


def draw(h):
    s = h.site(90, 29.7376068, -95.3962020)
    porch = s.box(-2.7, 2.7, 11.3, 12.8)        # overlaps the south wall (at out 11.6) a little
    return {
        'o': [RING],
        'p': [
            h.part(RING, 0, 8.0, 0, 'flat'),
            h.part(porch, 0, 2.7, 0, 'flat'),
        ],
        'v': 0,
        'g': [
            '...........',
            '..#######..',
            '..#######..',
            '###########',
            '###########',
            '###########',
            '###.....###',
            '####...####',
            '####...####',
            '####...####',
        ],
    }
