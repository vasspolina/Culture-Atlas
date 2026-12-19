"""Museo Carmen Thyssen Malaga: the Palacio de Villalon on the Calle Compania (a noble house of the late 15th or early
16th century, enlarged by the Villalon family in the 18th: two storeys of ranges round an arcaded courtyard), made a
museum by rg+asociados arquitectos (Rafael Roldan and Javier Gonzalez), works 2007 to 2011, opened 24 March 2011, with
new exhibition buildings round it: a white stone entrance block on the Plaza Carmen Thyssen, a block with a timber
louvre screen on the Calle Compania, and a four-storey gallery block to the north on the Calle Martires (permanent
collection on the ground to second floors, temporary exhibitions on the third). 7,147 m2 in all (published).

OpenStreetMap maps the museum as one area (way 900776866, with the courtyard as a hole) and its new parts with storeys
(ways 949565419: 4 levels; 900776871 and 900776907: 2; 900776891: 2; 900776910: 3); the palace itself has no part.
The outline, the courtyard and the new blocks' rings are OpenStreetMap's. The palace ranges are laid out from the
courtyard ring and an aerial photograph (Esri World Imagery: tiled pitched roofs round a glazed hipped roof over the
courtyard, the flat grey roof of the north block with three bands of white roof lights, the white-parapeted flat roof
of the Compania block, the church of Santo Cristo de la Salud with its octagonal dome to the east). Photographs seen
(Wikimedia Commons, "Malaga - Museo Carmen Thyssen Malaga" 1 to 3, "Museo Carmen Thyssen Malaga.JPG", "Malaga, Malaga
(20110822-DSC02909).jpg"): the entrance block, a plain cube of pale stone with a glazed ground floor, the name in red
letters up its face and its cornice turned across a cut corner; the Compania block, a glazed shop front under a
three-storey screen of timber slats beside the palace's ochre wall and tiled eaves; the courtyard from above, paved,
with arcaded galleries.

No heights are published. Estimated from the photographs, scaled by doors and people: the entrance block 13.5 m, the
Compania block 16 m, the palace 9.5 m to the eaves and 12 m to the ridge, the north block 18 m (four tall gallery
storeys); two-storey service parts 9.5 m, the three-storey link 13 m. The courtyard's tower belongs to the church
next door and is not drawn here. `along` runs NNE (bearing 16) up the Calle Martires, from the plaza front
(along = -25) to the Calle Martires behind (along = 31); `out` runs east, from the Calle Martires (out = -11) to the
church (out = 23). The frame's origin is the record's pin, which stands on the north block.
"""

OUTLINE = [[-4.4227174, 36.7213213], [-4.4227179, 36.7213719], [-4.4227137, 36.7213761], [-4.4227131, 36.7214011],
           [-4.4227106, 36.7214358], [-4.4227264, 36.7214361], [-4.4227252, 36.7214875], [-4.4227359, 36.7214895],
           [-4.4227488, 36.7214919], [-4.4227495, 36.7215228], [-4.422748, 36.7215696], [-4.4227457, 36.7216372],
           [-4.4227097, 36.7216367], [-4.4227041, 36.7216976], [-4.4227006, 36.7217355], [-4.4227002, 36.7217398],
           [-4.4227344, 36.7217444], [-4.4227256, 36.7218069], [-4.4227097, 36.7218408], [-4.4227352, 36.7218472],
           [-4.4228944, 36.7218875], [-4.4229398, 36.7217963], [-4.4230271, 36.7216174], [-4.4230366, 36.7215753],
           [-4.4230735, 36.7214116], [-4.4230061, 36.7213992], [-4.4229023, 36.7213798], [-4.4229125, 36.7213414],
           [-4.4229022, 36.7213402], [-4.4227926, 36.7213271], [-4.4227174, 36.7213213]]
COURTYARD = [[-4.422974, 36.721542], [-4.422992, 36.721477], [-4.4229, 36.721461], [-4.422882, 36.721525],
             [-4.422974, 36.721542]]


def draw(h):
    s = h.site(16, 36.7216, -4.42289)
    part = h.part
    p = []
    # The palace: three tiled ranges of two storeys round the courtyard (along -15.5 to -8, out -5 to 3.2), the
    # fourth side being the new entrance block; the courtyard under a low glazed hipped roof.
    p.append(part(s.ring([(-17, -10.8), (-6.4, -11.7), (-6.4, -5), (-17, -5)]), 0, 12.0, 2.5, 'hipped'))
    p.append(part(s.box(-17, -5.3, 3.2, 9.0), 0, 12.0, 2.5, 'hipped'))
    p.append(part(s.box(-8.2, -5.0, -5, 3.2), 0, 11.5, 2.0, 'hipped'))
    p.append(part(s.box(-15.5, -8.2, -5, 3.2), 9.3, 11.3, 1.9, 'hipped'))
    # The entrance block on the plaza, its corner on the Calle Martires cut across.
    p.append(part(s.ring([(-24.6, -7.6), (-23.9, 5.7), (-17, 5.5), (-17, -10.8), (-22.6, -10.2)]), 0, 13.5))
    # The block with the timber screen on the Calle Compania (OpenStreetMap's ring).
    p.append(part(s.ring([(-28.1, 6.9), (-18.4, 6.4), (-18.2, 9.6), (-18.0, 13.5), (-17.4, 13.5), (-16.9, 21.3),
                          (-19.6, 22.0), (-20.2, 21.8), (-25.6, 23.4), (-25.7, 16.7), (-26.8, 16.7)]), 0, 16.0))
    # East of the palace: a frame of two-storey rooms round the small second courtyard (left open) at the church.
    p.append(part(s.ring([(-17.4, 13.5), (-12.7, 13.2), (-12.9, 9.2), (-5.2, 8.7), (-4.8, 14.4), (-8.1, 15.4),
                          (-8.0, 16.6), (-12.6, 16.9), (-12.8, 13.4)]), 0, 9.5))
    # The three-storey link at the palace's north-west corner, and the two-storey strip along the Calle Martires.
    p.append(part(s.ring([(-6.0, -6.6), (-6.2, -11.8), (-1.5, -12.3), (-1.2, -6.9)]), 0, 13.0))
    p.append(part(s.ring([(-0.7, 0.5), (-1.2, -6.9), (-1.5, -12.3), (19.8, -10.3), (19.8, -9.4), (3.7, -8.4),
                          (4.1, 0.2)]), 0, 9.5))
    # The north gallery block, four tall storeys (OpenStreetMap's ring), and the roof lights in three bands on it.
    p.append(part(s.ring([(19.8, -10.3), (30.7, -9.2), (30.3, 5.7), (29.6, 5.7), (29.7, 7.3), (14.3, 8.3), (14.4, 10.8),
                          (7.5, 11.2), (0.2, 11.6), (0.2, 13.1), (-4.9, 13.5), (-5.6, 0.8), (-0.7, 0.5), (4.1, 0.2),
                          (3.7, -8.4), (19.8, -9.4)]), 0, 18.0))
    for a0, a1 in ((4.5, 7.5), (10.5, 14.0), (19.5, 25.0)):
        p.append(part(s.box(a0, a1, -6.5, 3.5), 18.0, 19.5))
    mark = ['.......####',
            '.......#..#',
            '#######.#.#',
            '#.....#.#.#',
            '#.#...#.#.#',
            '#.#...#.#.#',
            '#.#...#.#.#',
            '#.....#####',
            '#######...#',
            '#.#.#.#.#.#',
            '#######.#.#']
    # Seen from the plaza, as in the photographs: the camera looks north-north-east at the entrance block, with the
    # screened block standing forward on the right.
    return {'o': [OUTLINE, COURTYARD], 'p': p, 'v': 20, 'g': mark}
