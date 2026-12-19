"""Centre Pompidou Malaga: El Cubo, at the head of Muelle Uno in the port of Malaga, where the Paseo de la Farola meets
the Paseo de los Curas (Javier Perez de la Fuente and Juan Antonio Marin Malave for the city, built 2013 with the
redevelopment of Muelle Uno; the glass cube dressed by Daniel Buren as "Incube" in 2015; the Centre Pompidou's branch
opened 28 March 2015). About 7,600 m2 on two levels: level 0, the entrance and temporary gallery, opens under the
south edge of a raised public plaza; level -1, the collection and auditorium, lies below it. The plaza's only tall
object is the cube, a steel and glass skylight with coloured panels.

OpenStreetMap maps the cube (way 581332790, "El Cubo") and puts the museum inside a much larger outline
(relation 8221245, way 581332756, about 170 by 95 m) that also takes in the terraced deck with planters to the west,
over the underground levels; the atlas's file stood all of that at 3.2 m. Only the museum's own block is drawn here:
the raised rectangular plaza with white walls east of that deck, laid out from an aerial photograph (Esri World
Imagery: the plaza's white west edge, its east edge on the Paseo de la Farola, the white canopy along its south edge
and the cube on it), placed against OpenStreetMap's outline of the cube, which gives the bearing (96 degrees) and the
middle. Photographs seen (Wikimedia Commons): the entrance corner from the south-west (Malaga Centre
Pompidou.20150418.jpg): the plaza's slab cantilevers over a glazed entrance, its white perforated walls run back and
fall away as the ground rises; the cube from the south and south-west (Centro Pompidou, Malaga, Espana, 2023-05-20,
DD 67.jpg; Centre Pompidou Malaga.jpg; Malaga - Centro Pompidou Malaga 01.jpg and 08.jpg): about as tall as it is
wide, on a low stone plinth.

Published: the cube's plan (OpenStreetMap, 12.8 m square); one guide gives it 16 m in height, taken here as from the
quay. Estimated from the photographs: the plaza about 5 m above the quay at the entrance corner, its walls falling to
about 1 m at the north end where it meets the street level; the canopy 4 m deep; the plaza 43 by 67 m (aerial).
`along` runs east along the south (entrance) front; `out` runs south, toward the water; (0, 0) is the cube's middle.
"""


def draw(h):
    # The middle of El Cubo as OpenStreetMap maps it (way 581332790).
    cube = [[-4.412723, 36.718917], [-4.41274, 36.718803], [-4.412595, 36.71879], [-4.412579, 36.718904]]
    lon = sum(p[0] for p in cube) / 4
    lat = sum(p[1] for p in cube) / 4
    s = h.site(96, lat, lon)
    part = h.part
    a0, a1 = -17.0, 26.0          # west wall, east wall (Paseo de la Farola)
    front, back = 18.0, -45.0     # the glazed south front, the north end where the plaza meets the street
    p = []
    # The plaza's block, its walls falling northward as the ground rises behind the entrance.
    for o0, o1, top in ((-5, front, 5.0), (-17, -5, 4.0), (-29, -17, 3.0), (-37, -29, 2.0), (back, -37, 1.0)):
        p.append(part(s.box(a0, a1, o0, o1), 0, top))
    # The slab cantilevered over the entrance along the south front.
    p.append(part(s.box(a0, a1, front, front + 4.0), 3.6, 5.0))
    # The glass cube on its plinth, to 16 m above the quay.
    p.append(part(s.box(-6.8, 6.8, -6.8, 6.8), 5.0, 5.6))
    p.append(part(s.box(-6.4, 6.4, -6.4, 6.4), 5.6, 16.0))
    outline = s.box(a0, a1, back, front + 4.0)
    # Its mark: the cube's grid of panels standing on the low white slab.
    mark = ['...#####...',
            '...#.#.#...',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '...........',
            '###########',
            '#.........#',
            '###########']
    # Seen as in the photographs, from the quay at the entrance corner: the camera looks north-east.
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
