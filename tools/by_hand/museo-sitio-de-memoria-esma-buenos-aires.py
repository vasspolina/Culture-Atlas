"""Museo Sitio de Memoria ESMA, Buenos Aires: the former officers' quarters (Casino de Oficiales) of the Navy school, a
three-storey range with three wings behind it, a taller block in the middle and the glass entrance of 2015 before it.

Only this building: the four-column main building and the rest of the grounds belong to the wider Espacio Memoria. Built in
1948 (press report, El Universal); museum since May 2015. Shapes are from a drone view from the east (C5N), the front as photographed
for the CONADEP commission (Archivo Nacional de la Memoria) and two views of the entrance (Larralde Armas, Bitacora 30, 2020).
Position and plan are the roofs in the Esri satellite view; OpenStreetMap's outline has the same shape but lies about 4 m
further south-east and is 2 m longer. No height is published: they are counted from the storeys (about 3.5 m each), wings
10.5 m to the eaves, middle block 14.5 m, and the pitch of the roofs is estimated. Ground slopes are not drawn. `along` runs
with the front to the south-south-east, `out` towards Avenida del Libertador.
"""


def draw(h):
    s = h.site(152.5, -34.53667, -58.46525)
    p = []
    front, north, south = (-37.7, 23.0, 5.2, 16.0), (-37.7, -27.2, -17.4, 16.0), (12.4, 23.0, -16.5, 16.0)
    # The front range and the two outer wings, one hipped roof each.
    for q in (front, north, south):
        p.append(h.part(s.box(*q), 0, 13.6, 3.1, 'hipped'))
    # The middle wing, with a plain gable to the garden.
    p.append(h.part(s.box(-13.9, -1.6, -18.5, 5.0), 0, 13.2, 3.2, 'gabled'))
    # The taller middle block, and the lift shaft in the corner of the court.
    p.append(h.part(s.box(-15.2, -0.6, 3.0, 17.2), 0, 18.0, 3.6, 'hipped'))
    p.append(h.part(s.box(-19.0, -15.2, 0.6, 5.2), 0, 14.5))
    # Dormers on the inner slopes: two on each half of the front range.
    for a in (-24.6, -20.6, 3.0, 7.0):
        p.append(h.part(s.box(a - 0.7, a + 0.7, 5.8, 8.6), 10.5, 12.6))
    # The entrance: the old porch, inside the glass box with the portraits.
    p.append(h.part(s.box(-15.0, -0.8, 17.2, 21.2), 0, 7.4))
    outline = [s.ring([(-37.7, 16.0), (-15.2, 16.0), (-15.0, 21.2), (-0.8, 21.2), (-0.6, 16.0), (23.0, 16.0), (23.0, -16.5), (12.4, -16.5), (12.4, 5.2),
                       (-1.6, 5.2), (-1.6, -18.5), (-13.9, -18.5), (-13.9, 5.2), (-27.2, 5.2), (-27.2, -17.4), (-37.7, -17.4)])]
    mark = ['....###....',
            '...#####...',
            '...#.#.#...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '####.#.####',
            '#.#.#.#.#.#']
    # Seen from the avenue, over the lawn, a little from the south.
    return {'o': outline, 'p': p, 'v': 45, 'g': mark}
