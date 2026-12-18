"""Espace doual'art, Place du Gouvernement, Bonanjo, Douala: the former cinema of the Palace of the Douala Kings
(owned by the Douala Bell family), opened as doual'art's exhibition space in 1995 and restored by Danièle Diwouta-Kotto,
who added offices, an exhibition space, a cafeteria and a garden (English Wikipedia, "Doual'art").

Sources: OpenStreetMap way 294261723 ("Doual'Art", tourism=museum, wikidata Q1051789), a 28.4 by 12.9 m block just
north of La Pagode (the Palais des Rois Bell), which Esri World Imagery shows as a grey roof in two planes split along
the long axis; three interior photographs on Wikimedia Commons (Roberto Paci Dalò, SUD 2010, nos. 108, 111, 112): one
hall with a pitched steel-truss roof and a mezzanine; and two photographs of the entrance (Contemporary And's place page,
the front now painted orange; bpb.de gallery, "Doual´art Eingang", earlier, white): a tall flat-topped front block with
square windows and the door, and to its left the slope of the hall roof falling to a low eave. In the newer photograph
La Pagode shows behind the hedge on the right, so the entrance is taken to be the west end, facing the garden and the
Place du Gouvernement. No dimensions are published: the plan is OpenStreetMap's; the heights (eave 4.5 m, ridge 7.8 m,
front block 8.2 m) and the front block's depth (6 m) are estimated from the entrance photograph, with the door as scale.

`along` runs east along the north wall from the building's northwest corner; `out` runs south, across the hall.
"""


def draw(h):
    nw = [9.6869955, 4.043636]
    s = h.site(91.4, nw[1], nw[0])
    part = h.part
    ring = [nw, [9.6872518, 4.0436299], [9.687249, 4.0435138], [9.6869927, 4.0435199]]
    p = []
    # The old cinema hall: one long volume under a pitched roof, its ridge running east to west.
    p.append(part([ring[0], ring[1], ring[2], ring[3], ring[0]], 0, 7.8, 3.3, 'gabled'))
    # The entrance front at the west end: a flat-topped block across the southern two thirds of the gable,
    # standing a little above the ridge; the hall's roof slope shows to its north.
    p.append(part(s.box(0, 6.0, 4.4, 12.9), 0, 8.2))
    # Its mark: the entrance front, the tall block with its square windows and door, the roof slope to the left.
    mark = ['...########',
            '...#.#.#.##',
            '...########',
            '..#########',
            '.##########',
            '###########',
            '####..#.#.#',
            '####..#####',
            '####..#####',
            '###########']
    # Seen from the garden on the west: the camera looks east at the entrance front.
    return {'o': [ring + [ring[0]]], 'p': p, 'v': 90, 'g': mark}
