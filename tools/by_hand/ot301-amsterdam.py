"""OT301, Overtoom 301, Amsterdam: the former Nederlandse Filmacademie building, squatted in 1999 by Eerste Hulp
Bij Kunst and bought by the association in 2006.

The building is one address and one BAG building (pand 0363100012138646, original building year 1896 in BAG) made of
two street fronts on the south side of the Overtoom: to the west a narrow four-storey brick house front with the
stone-clad ground floor and the big "301" over the entrance, and to the east a taller flat-roofed block of dark brick
with large square windows, which rises above its 19th-century neighbours. The architect and the date of the taller
block are not established from the sources seen; the BAG year is the plot's original one.

Sources: OpenStreetMap way 276420914 (the BAG outline, height 24.2 m from 3DBAG) and node 1688842867 "OT301"
(the pin, on the building); the 3DBAG LoD 2.2 model of the pand (api.3dbag.nl), whose six roof surfaces give every
volume and height here: the main block's flat roof at 21.2 m, a rooftop plant block to 24.1 m, the west front at
14.3 m, a strip beside it at 12.7 m, rear extensions at 10.3 m and 4.3 m. The roof outlines were converted from
RD New to WGS84 and agree with the OSM outline to about 0.3 m. Views seen: the PDOK 2024 aerial (the flat main roof
with plant on it, the lighter lower roof to its west), Wikimedia Commons "Overtoom 301, entrance" (stone cladding and
the 301 lettering), and the IamExpat 2013 "Go Green" picture of the street front, which shows the tall dark brick
block beside the narrower lower house front (its planted roof and tree are a proposal and are not drawn).
Published: the heights above (3DBAG, measured by lidar, rounded to 0.1 m). Estimated: nothing beyond merging the
roof outlines' sub-metre jogs. The parapets and the rooftop plant's exact shape are not drawn.

Frame: h.site(67.5) at the pin, 52.36014, 4.865692: `along` runs east-north-east with the Overtoom street front,
`out` runs square to it, away from the street (south-south-east), in metres. The front wall stands at out -2.5.
"""

# (ring in (along, out) metres, top in m); every part stands on the ground.
PARTS = [
    ([(3.2, -2.2), (22.1, -1.5), (21.5, 14.4), (2.5, 14.1), (2.8, 9.4)], 21.2),   # tall east block (old academy)
    ([(-2.5, -2.5), (3.2, -2.2), (2.8, 9.4), (-3.3, 9.0)], 14.3),                 # west street front, the 301 entrance
    ([(-7.5, -2.7), (-2.5, -2.5), (-3.3, 9.0), (-3.5, 10.3), (-7.9, 10.3)], 12.7),  # strip west of it
    ([(-7.9, 10.3), (-3.5, 10.3), (-4.9, 10.4), (-4.9, 11.6), (-8.0, 11.6)], 10.3),  # rear extension
    ([(-8.0, 11.6), (-4.9, 11.6), (-5.0, 12.8), (-8.0, 12.6)], 4.3),              # low rear outbuilding
]

PLANT = [(10.3, 3.7), (14.3, 2.7), (14.1, 12.3), (10.2, 12.3)]   # rooftop plant block, 21.2 to 24.1 m

OUTLINE = [(21.9, -1.4), (21.2, 14.8), (2.3, 14.2), (2.4, 9.4), (-1.3, 9.2), (-3.7, 9.1), (-3.7, 10.5), (-5.1, 10.5),
           (-5.2, 12.9), (-8.2, 12.7), (-7.7, -2.6), (-0.4, -2.3), (2.7, -2.1)]


def draw(h):
    s = h.site(67.5, 52.36014, 4.865692)
    parts = [h.part(s.ring(ring), 0, top) for ring, top in PARTS]
    parts.append(h.part(s.ring(PLANT), 21.2, 24.1))
    return {
        'o': [s.ring(OUTLINE)],
        'p': parts,
        'v': 157.5,   # the street front faces north-north-west; the camera looks south-south-east at it
        'g': [
            '######.....',
            '#.#.##.....',
            '######.....',
            '#.#.##.....',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '######..###',
        ],
    }
