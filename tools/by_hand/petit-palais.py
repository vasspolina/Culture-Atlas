"""Petit Palais, Paris (Charles Girault, 1897 to 1900, for the Exposition universelle; the Dutuit cupola fitted out
after 1918).

OpenStreetMap maps the building as one multipolygon (relation 2778854, "Petit Palais, Musee des beaux-arts de la Ville
de Paris": outer way 107810913, inner way 107810914 round the garden) with no heights and no parts. The outline is
right against Esri World Imagery and is kept as `o`; the volumes are drawn here. The plan is a trapezoid round a
semicircular garden: the long front on the avenue Winston-Churchill facing the Grand Palais, two diagonal arms towards
the Seine and the Champs-Elysees, and a short back range on the avenue Dutuit with a rotunda at each corner.
Published: the front is about 125 m long (French Wikipedia; the mapped outline gives 130 m with the corner pavilions).
Photographs used: the frontal panorama "Petit-Palais-Paris-02-2018.jpg", the views from the south-west "Paris Petit
Palais 3.jpg" and from the north-west "Facade of Petit Palais, Paris 6 March 2015.jpg", the garden peristyle
"France Paris Petit Palais Jardin interieur 04.JPG" and a curved back cornice under a slate dome ("Paris - Facade du
Petit Palais - PA00088878 - 035.jpg"), all on Wikimedia Commons, and the satellite view for the roofs (slate over the
front range, glazed lanterns over the galleries of the three other arms, a slate ring over the peristyle). Estimated
from them, scaled by the front's length: the cornice at 18 m and the balustrade at 21 m, the slate roof of the front
range to 25 m, the entrance pavilion to 22 m with its arch to 29 m, the dome 17 m across rising from a drum at 21 m to
34 m with its lantern to 41 m, the four corner domes to about 28 m (finials to 31 m), the galleries' glass roofs to
22 m and the peristyle round the garden at 13 m.
`along` runs north (bearing 4.4) up the avenue Winston-Churchill, from the Seine end towards the Champs-Elysees; `out`
runs east, from the front towards the avenue Dutuit. The origin is the pin, inside the back range; the front stands at
out = -70, the entrance at along = -4.
"""


def draw(h):
    s = h.site(4.4)
    part = h.part
    p = []
    # The front range: stone to the balustrade, a slate roof behind it.
    p.append(part(s.box(-53, 45, -68.5, -45), 0, 21.0))
    p.append(part(s.box(-51, 43, -64, -48), 21.0, 25.0, 4.0, 'hipped'))
    # The entrance pavilion and its great arch, stepped to a round head.
    p.append(part(s.box(-15, 7, -73, -57), 0, 22.0))
    for a0, a1, b, t in ((-12.5, 4.5, 22.0, 25.5), (-10.5, 2.5, 25.5, 27.5), (-7.5, -0.5, 27.5, 29.0)):
        p.append(part(s.box(a0, a1, -73, -68), b, t))
    # The dome behind the arch: drum, slate calotte with oculi, lantern and finial.
    p.append(part(s.circle(-4, -57.5, 8.5), 21.0, 25.0))
    p.append(part(s.circle(-4, -57.5, 8.5), 25.0, 34.0, 9.0, 'dome'))
    p.append(part(s.circle(-4, -57.5, 2.6, 16), 34.0, 38.0))
    p.append(part(s.circle(-4, -57.5, 2.0, 16), 38.0, 41.0, 3.0, 'cone'))
    # The two corner pavilions on the front, each under a square slate dome with a finial.
    for a0, a1 in ((-69.5, -52.5), (44.5, 61.5)):
        c = (a0 + a1) / 2
        p.append(part(s.box(a0, a1, -70, -48), 0, 22.0))
        p.append(part(s.box(a0 + 2, a1 - 2, -68, -50), 22.0, 28.0, 6.0, 'dome'))
        p.append(part(s.circle(c, -59, 1.0, 8), 28.0, 31.0, 3.0, 'cone'))
    # The arms towards the Seine and the Champs-Elysees and the back range, with glazed lanterns over the galleries.
    south = s.ring([(-65, -46), (-48.2, -5), (-36, -5), (-44, -46)])
    north = s.ring([(56, -46), (39.9, -5), (29, -5), (35, -46)])
    p.append(part(south, 0, 18.0))
    p.append(part(north, 0, 18.0))
    p.append(part(s.box(-38, 31, -9, 14), 0, 18.0))
    p.append(part(s.ring([(-59, -42), (-47, -12), (-42, -12), (-52, -42)]), 18.0, 22.0, 4.0, 'gabled'))
    p.append(part(s.ring([(50, -42), (38, -12), (33, -12), (43, -42)]), 18.0, 22.0, 4.0, 'gabled'))
    p.append(part(s.box(-28, 21, -4, 6), 18.0, 22.0, 4.0, 'gabled'))
    # The rotundas at the back corners, under slate domes.
    for a in (-37.5, 30.0):
        p.append(part(s.circle(a, 7.5, 8.5), 0, 18.0))
        p.append(part(s.circle(a, 7.5, 8.5), 18.0, 24.0, 6.0, 'dome'))
        p.append(part(s.circle(a, 7.5, 0.8, 8), 24.0, 26.5, 2.5, 'cone'))
    # The peristyle and its gallery round the semicircular garden.
    p.append(part(s.arc(-4, -46, 30, 38, 0, 180), 0, 13.0))
    # Its mark: the front, the dome over the arch between the long colonnades, a dome on each corner pavilion.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '##..###..##',
            '##..#.#..##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': OUTLINE, 'p': p, 'v': 94.4, 'g': mark}


# The mapped outline (OpenStreetMap relation 2778854, simplified to 0.4 m): the outer wall and the garden.
OUTLINE = [
    [[2.314492, 48.86546], [2.314538, 48.865461], [2.314623, 48.865481], [2.314647, 48.86548], [2.314649, 48.865496], [2.315368, 48.865642], [2.315411, 48.865631], [2.315464, 48.865636], [2.315501, 48.865652], [2.315526, 48.865686], [2.315526, 48.865713], [2.315497, 48.865748], [2.315519, 48.865941], [2.315535, 48.865945], [2.315538, 48.865973], [2.315546, 48.866046], [2.315535, 48.866046], [2.315533, 48.866053], [2.315555, 48.866244], [2.315589, 48.866267], [2.315602, 48.866286], [2.315605, 48.866305], [2.315596, 48.866331], [2.315573, 48.866352], [2.315545, 48.866365], [2.315498, 48.866371], [2.315451, 48.866362], [2.314858, 48.86655], [2.314775, 48.866577], [2.314777, 48.866594], [2.314753, 48.866595], [2.314695, 48.866618], [2.314652, 48.866626], [2.314561, 48.866625], [2.314497, 48.866608], [2.314472, 48.866609], [2.31447, 48.866593], [2.314459, 48.866593], [2.314448, 48.866496], [2.31446, 48.866495], [2.314458, 48.866479], [2.314483, 48.866477], [2.314445, 48.866158], [2.314425, 48.866144], [2.314427, 48.866151], [2.314379, 48.866153], [2.314377, 48.866146], [2.31436, 48.866147], [2.314355, 48.866107], [2.314376, 48.866106], [2.314375, 48.866099], [2.314392, 48.866097], [2.314402, 48.866079], [2.314386, 48.866053], [2.31439, 48.866008], [2.314379, 48.866003], [2.314344, 48.866004], [2.31434, 48.865963], [2.314355, 48.865962], [2.314354, 48.865955], [2.314404, 48.865953], [2.314405, 48.86596], [2.314421, 48.865944], [2.314383, 48.865625], [2.314358, 48.865626], [2.314356, 48.865609], [2.314345, 48.86561], [2.314334, 48.865512], [2.314345, 48.865512], [2.314343, 48.865496], [2.314367, 48.865494], [2.314444, 48.865464], [2.314492, 48.86546]],
    [[2.314775, 48.865795], [2.314731, 48.865797], [2.314727, 48.865807], [2.31465, 48.865809], [2.314664, 48.865944], [2.314713, 48.865976], [2.314734, 48.865976], [2.314746, 48.866072], [2.314748, 48.866095], [2.314727, 48.866096], [2.314687, 48.866134], [2.314702, 48.86627], [2.314838, 48.866268], [2.314931, 48.866252], [2.315024, 48.866214], [2.315076, 48.866179], [2.315072, 48.866176], [2.315083, 48.866165], [2.315092, 48.866166], [2.315114, 48.866161], [2.315123, 48.866151], [2.315112, 48.866132], [2.31512, 48.86612], [2.315128, 48.866121], [2.31514, 48.866099], [2.315154, 48.866038], [2.315147, 48.865986], [2.315132, 48.865952], [2.315102, 48.865911], [2.315095, 48.865913], [2.315085, 48.865903], [2.315096, 48.865889], [2.31509, 48.865877], [2.31507, 48.86587], [2.315049, 48.865873], [2.315035, 48.865864], [2.31504, 48.86586], [2.315013, 48.865844], [2.314935, 48.865814], [2.314849, 48.865798], [2.314775, 48.865795]]]
