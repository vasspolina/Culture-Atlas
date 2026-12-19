"""Artspace Aotearoa, in the former Karangahape Road Post Office, 292-300 Karangahape Road at East Street, Auckland
(Mark-Brown Fairhead and Sang, for the Ministry of Works; early 1970s, Guy Ngan's mural of 1973 since removed).

Artspace leased the upper floor (entered at 300, by the stair tower) from 2005 and moved to the ground floor, 292, on
6 March 2020 (its own news page): a move within this one building, which it shares with K Road Mart and others, so the
whole building is drawn. A three-level concrete block (basement, ground, upper floor) on the corner, with a dark stair
tower rising above it at the East Street corner, carrying Guy Ngan's bronze star.
Sources: the OpenStreetMap outline (way 162091724, two levels; it holds the pin and the Artspace and 292 nodes), Esri
World Imagery of the roof (a raised roof box in the middle, a darker strip along East Street, a small low annex at the
back), a straight-on photograph of the Karangahape Road front with the tower (publicart.nz, Guy Ngan 'Star'), and the
NZ Herald sale report of 2018 (three levels, 1,288 m2 floor, 934 m2 land, Artspace upstairs 561.5 m2).
Published: three levels, floor and land areas, the stair tower with the bronze. Estimated: every height, scaled from the
photograph by the glass entrance door (main block 7.8 m, the recessed glazed strip by the tower 6.5 m, tower 11.6 m,
ground-floor canopy 3.2 to 4.5 m), the tower's depth (4.5 m, its side not seen), the roof box from the imagery. The
ground falls along East Street, so the back stands higher above the street than drawn; the base is the Karangahape
Road level.
`along` runs east-north-east along Karangahape Road from the East Street corner (0) to the neighbour at 290 (20.3);
`out` runs south-south-east down East Street from the Karangahape Road front (0) to the back wall (30.1) and annex (34).
"""

CORNER = (-36.8578074, 174.7578692)   # mapped corner of Karangahape Road and East Street


def draw(h):
    part = h.part
    s = h.site(68.6, *CORNER)
    outline = s.ring([(20.3, -0.1), (4.8, 0.0), (0.0, 0.0), (-0.5, 30.1), (1.7, 30.1), (1.7, 31.6), (0.0, 31.7),
                      (-0.1, 34.1), (6.3, 34.0), (6.3, 31.5), (5.4, 31.7), (5.3, 30.0), (19.7, 30.3)])
    p = [
        part(s.ring([(4.8, 0.0), (20.3, -0.1), (19.7, 30.3), (5.3, 30.0), (4.8, 30.0)]), 0, 7.8),   # main block
        part(s.ring([(0.0, 0.0), (4.8, 0.0), (4.8, 30.0), (-0.5, 30.1)]), 0, 6.5),                 # glazed strip on East Street
        part(s.box(6.5, 17.0, 6.0, 21.0), 7.8, 9.0),                                              # raised roof box
        part(s.box(0.0, 2.7, 0.0, 4.5), 0, 11.6),                                                 # stair tower with the bronze star
        part(s.box(4.9, 20.3, -2.5, 0.0), 3.2, 4.5),                                              # canopy over the footpath
        part(s.box(-0.1, 6.3, 30.0, 34.0), 0, 3.5),                                               # low annex at the back
    ]
    g = [
        '........###',
        '........#.#',
        '........###',
        '#######.###',
        '#######.###',
        '.......####',
        '#######.###',
        '#.#.#.#.###',
        '#######.###',
    ]
    return {'o': [outline], 'p': p, 'v': 140, 'g': g}
