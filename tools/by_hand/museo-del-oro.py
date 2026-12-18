"""Museo del Oro, Bogotá, Calle 16 between Carreras 6 and 5, across Carrera 6 from Parque Santander (Germán Samper Gnecco
for Esguerra Sáenz Urdaneta Suárez y Cía, 1961-1968; extension tower by Samper Gnecco, opened 2004, joined to the old
building 2007-2008).

Sources: Boletín Museo del Oro 59 (2020), "El proyecto arquitectónico del Museo del Oro, 1961-1968", which gives the 1963
lot (23.03 m on Carrera 6, 43.82 m on Calle 16, 24.50 m on the east side), the plan (a nearly square museum box at the
corner, its short side to the park; an office block behind it on Calle 16, set back), the floors (a glazed ground floor
under an opaque box of three floors) and Samper's 15 m cantilever; Boletín Museo del Oro 52 (2004), whose longitudinal
section along Calle 16 shows the new tower on the Carrera 5 corner (ground and eight floors, basements below) against the
1968 building; Wikimedia Commons photographs from the park and from the Carrera 6 / Calle 16 corner ("BOG Museo del
Oro.JPG", "BOG 04 2012 Museo de Oro 1273.JPG" and "1278.JPG", "Bogota Museo del Oro.JPG"); Esri aerial imagery.
Published: the lot lengths and the floor counts. Estimated from that section, scaled to the 43.82 m lot: the box's
underside at 5 m and roof at 17.4 m, about 25 m along Calle 16; the old office block's roof at 17-18.7 m; the tower
23.7 m wide and 34 m high (Carrera 5 lies about 1.6 m above the park side). The lettering slot's height and the setbacks
are read from the photographs; the tower's depth (taken as the whole lot) and its rounded corner toward the park are
estimates. OpenStreetMap maps the whole frontage as one 67 m by 27.5 m block with no height; its corner on Carrera 6 and
Calle 16 is kept, its depth replaced by the published lot.
`along` runs down Calle 16 from the Carrera 6 corner toward Carrera 5 (bearing 120.4); `out` runs from the Calle 16
frontage into the block, to the south-south-west; the Carrera 6 face is along = 0.
"""
import math


def draw(h):
    # The corner of Carrera 6 and Calle 16, as OpenStreetMap maps it.
    s = h.site(120.4, 4.602063, -74.072014)
    part = h.part
    p = []
    D0, D1 = 23.0, 24.5          # the lot's depth on Carrera 6 and at its east side
    # The glazed ground floor, set back under the box on both streets.
    p.append(part(s.box(2.0, 25.0, 4.0, D0), 0, 5.0))
    # The marble box: a plain band, the slot for the lettering on the Carrera 6 face, and the closed box above.
    p.append(part(s.box(0, 25.0, 0, D0), 5.0, 6.3))
    p.append(part(s.box(0.8, 25.0, 0, D0), 6.3, 8.7))
    p.append(part(s.box(0, 0.8, 0, 2.2), 6.3, 8.7))
    p.append(part(s.box(0, 0.8, D0 - 1.8, D0), 6.3, 8.7))
    p.append(part(s.box(0, 25.0, 0, D0), 8.7, 17.4))
    # The 1968 office block behind the box, set back from the Calle 16 facade, with the hall's skylight and the plant room.
    p.append(part(s.ring([(25.0, 1.5), (43.8, 1.5), (43.8, D1), (25.0, D0 + 0.5)]), 0, 17.0))
    p.append(part(s.box(27.0, 36.0, 4.0, 20.0), 17.0, 18.4))
    p.append(part(s.box(36.0, 43.8, 2.0, 14.0), 17.0, 18.7))
    # The extension tower on the Carrera 5 corner, its corner toward the park rounded.
    r, a0, a1 = 5.0, 43.8, 67.5
    corner = [(a0 + r - r * math.cos(math.radians(t)), r - r * math.sin(math.radians(t))) for t in range(0, 91, 15)]
    tower = s.ring(corner + [(a1, 0), (a1, D1), (a0, D1)])
    p.append(part(tower, 0, 34.0))
    outline = s.ring([(0, 0), (a1, 0), (a1, D1), (43.8, D1), (0, D0)])
    # Its mark: the floating box with the lettering slot, on its glass ground floor, the tower behind.
    mark = ['###........',
            '###........',
            '###........',
            '###########',
            '###########',
            '###########',
            '#.........#',
            '###########',
            '...........',
            '.#.#.#.#.#.']
    # Seen from Parque Santander at the corner: the camera looks south-south-east at the Carrera 6 and Calle 16 faces, the tower behind on the left.
    return {'o': [outline], 'p': p, 'v': 160, 'g': mark}
