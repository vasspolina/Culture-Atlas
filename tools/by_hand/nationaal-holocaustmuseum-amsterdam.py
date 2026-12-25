"""Nationaal Holocaustmuseum, Plantage Middenlaan 27, Amsterdam (the former Hervormde Kweekschool, a Reformed teacher
training college: the red-brick house was built in 1888 and the college moved in in 1907; rebuilt as the museum by
Office Winhov, Uri Gilad and Jan Peter Wingender, 2019-2024, with a new pale-brick entrance block on the street;
opened March 2024).

The museum stands on the north side of Plantage Middenlaan, opposite the Hollandsche Schouwburg. To its east is Aldo
van Eyck's Moederhuis (the blue front). OpenStreetMap maps the museum and the Moederhuis as one building (a 2014
import, wrongly tagged with the Moederhuis's Wikidata item). The current Dutch building register (BAG, through PDOK)
splits them: pand 0363100012165551 is the museum, about 27 m along the street and 46 m deep, with a small inner court.
The footprint and court here are that BAG outline. Heights and roof faces come from 3DBAG (LoD 1.3 and 2.2 of that pand,
ground 0.59 m NAP), checked against two 2024 street photographs on Wikimedia Commons ("2024 NHM, Plantage Middenlaan 27,
Asd" (2) and (3)). They show the brick Kweekschool front with its pointed gable on the left and the new pale-brick block
with a perforated brick screen over the entrance, next to the Moederhuis.

Published (3DBAG, above ground, rounded): the pale entrance front 14.5 m; the pale block behind it 17.6 m, with a plant
housing to 18.3 m; the Kweekschool roof flat at 14.0 m behind a street gable whose faces run from 11.3 to 15.7 m; a
rear part at 11.0 m on the west side; the low rear halls 3.3 to 5.8 m. Estimated: the narrow pale strip between the
brick front and the entrance block (about 11.5 m, from the photographs), and the drawing of the street gable as a
simple gable with its ridge running back from the street.

`along` runs west-north-west along the street front (bearing 299.2) from the east front corner, where the museum meets
the Moederhuis. `out` runs north-north-east into the block. The pale entrance block spans along 0 to 9.3, the pale strip
9.3 to 12.9, and the brick Kweekschool front 12.9 to 26.5.
"""

OUTER = [[4.9108169, 52.3669012], [4.9108517, 52.3668906], [4.9108939, 52.3668755], [4.9109321, 52.3668612],
         [4.9109728, 52.3668484], [4.9110484, 52.3668213], [4.9111584, 52.3667849], [4.9112765, 52.3669116],
         [4.911286, 52.3669219], [4.9112145, 52.3669463], [4.9112634, 52.3669986], [4.9112952, 52.3669877],
         [4.9113837, 52.3670826], [4.9113521, 52.3670936], [4.9114249, 52.3671716], [4.9111569, 52.3672653],
         [4.9109144, 52.3670055], [4.9108865, 52.3669756], [4.9108169, 52.3669012]]
COURT = [[4.9109841, 52.3670174], [4.9110343, 52.3670712], [4.9112136, 52.3670085], [4.9111481, 52.3669382],
         [4.9110395, 52.3669762], [4.9110494, 52.3669868], [4.9110453, 52.3669959], [4.9109841, 52.3670174]]


def draw(h):
    s = h.site(299.2, 52.3667849, 4.9111584)
    part = h.part
    p = []

    # The new pale-brick entrance block: its street front at 14.5 m, the taller block behind it at 17.6 m.
    p.append(part(s.box(0, 9.3, 0, 5.0), 0, 14.5))
    p.append(part(s.box(0, 8.9, 5.0, 18.0), 0, 17.6))
    p.append(part(s.box(8.9, 11.2, 5.0, 14.9), 0, 17.6))
    p.append(part(s.box(1.8, 4.5, 13.5, 15.8), 17.6, 18.3))          # plant housing on the roof
    # The lower pale strip between the entrance block and the brick front.
    p.append(part(s.box(9.3, 12.9, 0, 3.3), 0, 11.5))

    # The Kweekschool: the brick street gable, then the flat roof behind it.
    gable = part(s.box(12.9, 26.5, 0, 3.3), 0, 15.7, 4.4, 'gabled')
    gable[6] = 1                                                    # the ridge runs back from the street
    p.append(gable)
    p.append(part(s.box(9.3, 26.5, 3.3, 11.7), 0, 14.0))
    p.append(part(s.box(11.2, 26.5, 11.7, 14.5), 0, 14.0))
    p.append(part(s.box(17.4, 26.5, 14.5, 16.8), 0, 14.0))
    p.append(part(s.box(23.0, 26.5, 16.8, 19.2), 0, 11.0))           # rear part on the west side of the court

    # Low rear halls round the court and behind it.
    p.append(part(s.box(23.0, 26.5, 19.2, 23.7), 0, 3.4))
    p.append(part(s.box(5.3, 8.9, 18.0, 23.7), 0, 3.4))
    p.append(part(s.ring([(2.9, 23.7), (26.5, 23.7), (26.2, 46.6), (5.2, 46.4), (5.3, 36.4), (2.8, 36.4)]), 0, 3.4))
    p.append(part(s.box(7.9, 24.0, 26.0, 38.2), 0, 5.8))
    p.append(part(s.box(8.1, 23.4, 38.2, 44.2), 0, 5.1))
    p.append(part(s.box(2.8, 6.1, 24.0, 36.4), 0, 3.9))

    # Its mark: the pointed brick gable of the Kweekschool beside the pale entrance block with its brick screen.
    mark = ['..#........',
            '.###..#####',
            '#####.#.#.#',
            '#.#.#.##.##',
            '#####.#.#.#',
            '#.#.#.##.##',
            '#####.#.#.#',
            '#####.#####',
            '#.#.#.##.##',
            '#.#.#.##.##',
            '#####.##.##']
    # Seen from the Hollandsche Schouwburg side of Plantage Middenlaan: the camera looks north-north-east at the front.
    return {'o': [OUTER, COURT], 'p': p, 'v': 29, 'g': mark}
