"""Joseph Stalin Museum, Stalin Avenue 32, Gori (Archil Kurdiani; main building begun 1951, opened 1957; birth-house
pavilion 1937-39).

From photographs on Wikimedia Commons ("Museu Stalin Gori - Edifici.jpg", the long arcaded side seen from its corner;
"Stalin Museum, Gori by ArmAg (8).JPG", the front with the tower at its east end; "Tower atop the Exposition Building of
the Stalin museum- memorial (29599531303).jpg", the tower's open belvedere and crenellated crown; "Museu Stalin Gori -
Casa natal.jpg" and "Stalin Museum Gori Georgia.jpg", the birth house under the pavilion's square piers) and from what
OpenStreetMap maps: the main building's outline (way 121995391, 2 levels), the tower's square (way 1447826449, 5 levels),
the pavilion's outline, corner piers and roof (ways 1306936756-1307034559, piers 5.3 m, roof 8.3 m) and the birth house
(way 121995392). The outlines are taken as mapped; they fit the photographs. Published: two storeys and a tower
(museum's site), the pavilion's 5.3 m and 8.3 m (OpenStreetMap). Estimated from the photographs: the cornice at 15.8 m,
the crenellated parapet to 17.2 m, the tower's shaft to 22.5 m, its belvedere to 26 m, its crown to 27.6 m and its
flagstaff to 32 m; the pavilion's two inner piers on each side and the house's 3.8 m.

The building's long front faces south-southwest, over the birth house's pavilion towards the avenue; the tower stands
at its east end, set back from the front line. `along` runs east-southeast along that front (bearing 108.4) from its
west corner; `out` runs square to it, positive towards the pavilion. The pin (41.9866, 44.1127) is the crossing of
Stalin Avenue and Kirion II Street, about 125 m southwest of the building.
"""

MAIN = [[44.1141012, 41.9873926], [44.1140465, 41.9874061], [44.1140645, 41.9874462], [44.1139422, 41.9874765],
        [44.1138845, 41.987348], [44.1137191, 41.987389], [44.1135204, 41.9874382], [44.1135409, 41.9874839],
        [44.1134077, 41.9875169], [44.1133883, 41.9874735], [44.1133477, 41.9874836], [44.1132703, 41.9873109],
        [44.1139989, 41.9871303], [44.1140438, 41.9872303], [44.1141189, 41.9872106], [44.1141499, 41.9872761],
        [44.1141525, 41.9873219], [44.1141351, 41.9873605], [44.1141012, 41.9873926]]
PAVILION = [[44.113415, 41.9869778], [44.1133691, 41.9868796], [44.1133809, 41.9868766], [44.113375, 41.9868639],
            [44.1135444, 41.9868201], [44.1135489, 41.9868297], [44.11356, 41.9868268], [44.113606, 41.9869252],
            [44.1135948, 41.9869281], [44.113602, 41.9869433], [44.1134325, 41.9869871], [44.1134268, 41.9869747],
            [44.113415, 41.9869778]]
PAVILION_ROOF = [[44.1134361, 41.9869813], [44.1133829, 41.9868674], [44.1135398, 41.9868269], [44.113593, 41.9869408],
                 [44.1134361, 41.9869813]]
HOUSE = [[44.1135256, 41.9868617], [44.113459, 41.9868785], [44.1134235, 41.9868875], [44.113434, 41.9869105],
         [44.11345, 41.9869454], [44.1135521, 41.9869196], [44.1135256, 41.9868617]]


def draw(h):
    part = h.part
    p = []
    # The exhibition building: two tall storeys over the arcade, then the crenellated parapet above the cornice.
    p.append(part(MAIN, 0, 15.8))
    p.append(part(MAIN, 15.8, 17.2))
    # The tower at the east end: a square shaft, the open belvedere a little inset, the crown and its flagstaff.
    t = h.site(109.5, 41.9872532, 44.1140969)
    p.append(part(t.box(-3.3, 3.3, -3.9, 3.9), 0, 22.5))
    p.append(part(t.box(-2.8, 2.8, -3.4, 3.4), 22.5, 26.0))
    p.append(part(t.box(-3.6, 3.6, -4.2, 4.2), 26.0, 27.6))
    p.append(part(t.box(-0.25, 0.25, -0.25, 0.25), 27.6, 32.0))
    # The pavilion over the birth house: square piers (an L of piers at each corner, two slender ones between them on
    # every side), the entablature that overhangs the short sides, and the stained-glass roof above it.
    q = h.site(109.3, 41.9869036, 44.1134838)
    for a0, a1, o0, o1 in ((-6.8, -4.4, 4.3, 6.6), (4.7, 7.0, 4.3, 6.6), (4.6, 6.9, -6.8, -4.4), (-6.8, -4.4, -6.8, -4.3)):
        p.append(part(q.box(a0, a1, o0, o1), 0, 5.3))
    for c in (-1.4, 1.6):
        p.append(part(q.box(c - 0.35, c + 0.35, 6.0, 6.6), 0, 5.3))
        p.append(part(q.box(c - 0.35, c + 0.35, -6.8, -6.2), 0, 5.3))
        p.append(part(q.box(-6.8, -6.2, c - 0.35, c + 0.35), 0, 5.3))
        p.append(part(q.box(6.3, 6.9, c - 0.35, c + 0.35), 0, 5.3))
    p.append(part(PAVILION, 5.3, 7.0))
    p.append(part(PAVILION_ROOF, 7.0, 8.3))
    # The birth house itself, brick and timber, one storey on a half-sunk cellar.
    p.append(part(HOUSE, 0, 3.8))
    mark = ['........#..',
            '.......###.',
            '.......#.#.',
            '.......###.',
            '#.#.#.#####',
            '###########',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the avenue side, as in the photographs: the camera looks north-northeast at the front, the tower right.
    return {'o': [MAIN, PAVILION], 'p': p, 'v': 18, 'g': mark}
