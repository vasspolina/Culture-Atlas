"""Haus für Medienkunst Oldenburg (until 2025 Edith-Russ-Haus für Medienkunst), Katharinenstraße 23 (built by the City
of Oldenburg from Edith Maria Ruß's bequest, opened 2000; the house cites Mies van der Rohe's Neue Nationalgalerie).

Sources: the house's own page "About the HAUS" (hausmedienkunst.de), its floor plan and its section drawing; the photo
"Edith-Russ-Haus building, Oldenburg.JPG" (Wikimedia Commons) and the house's panorama from Katharinenstraße; the
OpenStreetMap footprints (ways 192147171 and 200665097). The building is a square exhibition hall of buff brick with a
dark clerestory band under a thin roof slab that overhangs on all sides and rises slightly to the middle over a steel
truss; a glazed entrance and lift box on its west side; the artists' guest house beside it.
Published: the hall about 12.8 x 12.6 m and 9.25 m high; the guest house about 12.6 x 7.0 m and 11.45 m high; the lift
and vestibule about 5.9 x 3.0 m. Estimated from the section (scaled to the 9.25 m): brick and clerestory to 8.1 m,
the roof's edge at 8.4 m, the roof slab 14 m square (the OpenStreetMap hall outline, which is the roof), the entrance
box 3.8 m high. The guest house is drawn on OpenStreetMap's footprint, south-west of the hall, as a flat block.
`along` runs with the hall's front (south) facade towards the east-south-east, `out` runs towards the street (south-
south-west); the hall's middle is at 0, 0.
"""


def draw(h):
    s = h.site(117.3, 53.143664, 8.208581)
    part = h.part
    p = []
    # The hall: brick walls with the clerestory band, the overhanging slab, its low rise to the middle.
    p.append(part(s.box(-6.4, 6.4, -6.3, 6.3), 0, 8.1))
    p.append(part(s.box(-7.05, 7.05, -7.1, 7.1), 8.1, 8.4))
    p.append(part(s.box(-7.05, 7.05, -7.1, 7.1), 8.4, 9.25, 0.85, 'pyramidal'))
    # The glazed entrance and lift box on the west wall.
    p.append(part(s.box(-10.5, -6.4, -1.5, 1.5), 0, 3.8))
    # The guest house for invited artists, on OpenStreetMap's footprint.
    gh = s.ring([(-12.6, 9.7), (-9.4, 22.9), (-1.6, 21.0), (-4.9, 7.7)])
    p.append(part(gh, 0, 11.45))
    o = [s.box(-7.05, 7.05, -7.1, 7.1), s.box(-10.5, -6.4, -1.5, 1.5), gh]
    g = ['###########',
         '.#.#.#.#.#.',
         '.#########.',
         '.#..######.',
         '.#..######.',
         '.#..######.',
         '.#..######.',
         '.#..######.',
         '.#########.']
    return {'o': o, 'p': p, 'v': 345, 'g': g}
