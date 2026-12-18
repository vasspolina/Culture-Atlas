"""Musée Mohammed VI d'Art Moderne et Contemporain, 2 Avenue Moulay Hassan, Rabat (Karim Chakor Architecte; built over
about ten years, opened October 2014).

The building is white: a long two-storey block whose fronts are double arcades with lattice spandrels under a
blue tile frieze, a tall square entrance pavilion in the middle of the avenue front, and a lower entrance block in the
middle of the back on Rue Tissa. Sources: OpenStreetMap's footprint (way 256716497, tagged with the museum's address,
2 Avenue Moulay Al Hassan; the museum's own node lies inside it, on the pin), Esri satellite imagery (the square
pavilion roof with its overhanging rim on the avenue side, glazed roofs over the middle), and these photographs on
Wikimedia Commons: "Rabat Mohammed VI Museum.jpg" (Dec 2022, taken from the avenue north-east of the pavilion: the
pavilion's front and its north-east side, the two-storey wings either side, the flat roof slab that overhangs the
pavilion), "MMVI.JPG" (Jan 2015, square on to a front with a central block only a little above the wings, on a
two-lane street, read here as the Rue Tissa back, which Archnet describes as having embedded arches in place of the
portico), and three 2024 close views of the wings' arcades. Wikipedia and TelQuel describe the central patio atrium
under a transparent dome.

No heights are published. Estimated from the photographs: wings 12.5 m to the frieze (two storeys of arches; scaled
from the 1.1 m glass balustrades), the avenue pavilion 19 m with its roof slab to 20 m (about one and a half times the
wings at its corner in the 2022 view), the Rue Tissa block 14.5 m (1.16 times the wings in the 2015 view), the patio
lantern and its low dome to 16 m. Plan figures are OpenStreetMap's: 71 m along the avenue, 47 m deep, the pavilion 21 m
wide projecting 7.7 m, a 9 m recess for the back entrance; the pavilion's depth (21 m, square) is from the satellite
roof. `along` runs north-east along Avenue Moulay Hassan from the pin; `out` runs south-east, towards the avenue: the
wing fronts are at out = 22, the pavilion front at 29.7, the Rue Tissa front at -25.
"""


def draw(h):
    s = h.site(57)
    part = h.part
    # OpenStreetMap's footprint, in metres along and out from the pin.
    ring = [(-35.8, -6.9), (-36.9, -6.9), (-38.0, -6.9), (-38.0, -1.4), (-37.9, 4.0), (-36.7, 4.0), (-35.7, 4.0),
            (-35.7, 9.8), (-35.7, 21.9), (-15.9, 21.9), (-10.8, 21.8), (-10.8, 27.3), (-10.8, 29.7), (0.0, 29.7),
            (10.3, 29.7), (10.3, 27.2), (10.3, 22.0), (17.5, 22.3), (35.4, 22.3), (35.5, 3.6), (36.9, 3.7), (38.2, 3.7),
            (38.2, -1.7), (38.2, -7.0), (36.7, -7.1), (35.7, -7.0), (35.6, -25.1), (4.8, -25.0), (4.8, -20.5),
            (0.4, -20.5), (-4.5, -20.5), (-4.5, -25.0), (-35.9, -25.0), (-35.9, -16.0)]
    o = s.ring(ring)
    p = []
    # The long block: two storeys of arcades round the patio, with the short end bays that stand forward 2.5 m.
    p.append(part(s.ring([(-35.8, -25.0), (35.6, -25.0), (35.6, -7.0), (38.2, -7.0), (38.2, 3.7), (35.5, 3.7),
                          (35.4, 22.2), (-35.7, 22.0), (-35.7, 4.0), (-38.0, 4.0), (-38.0, -6.9), (-35.8, -6.9)]), 0, 12.5))
    # The parapet with the tile frieze, a little in from the arcades, over the wings.
    p.append(part(s.box(-35.2, 34.8, -24.4, 21.4), 12.5, 13.2))
    # The avenue pavilion: a square block 21 m wide that stands 7.7 m forward of the wings and rises well above them,
    # its big arch in the middle of the front, and the thin flat roof slab that overhangs it on all four sides.
    p.append(part(s.box(-10.8, 10.3, 8.6, 29.7), 0, 19.0))
    p.append(part(s.box(-12.8, 12.3, 6.6, 31.7), 19.0, 20.0))
    # Steps before the pavilion.
    p.append(part(s.box(-9.0, 8.5, 29.7, 32.0), 0, 0.6))
    # The Rue Tissa block: a little higher than the wings, round the recessed back entrance, with lower shoulders.
    p.append(part(s.ring([(-9.5, -25.0), (-4.5, -25.0), (-4.5, -20.5), (4.8, -20.5), (4.8, -25.0), (9.8, -25.0),
                          (9.8, -14.0), (-9.5, -14.0)]), 0, 14.5))
    p.append(part(s.box(-12.5, -9.5, -25.0, -16.0), 12.5, 13.8))
    p.append(part(s.box(9.8, 12.8, -25.0, -16.0), 12.5, 13.8))
    # The patio's lantern over the middle of the block and its low transparent dome.
    p.append(part(s.box(-6.0, 6.0, -7.5, 4.5), 12.5, 14.2))
    p.append(part(s.circle(0.0, -1.5, 5.2), 14.2, 16.0, 1.8, 'dome'))
    # Its mark: the pavilion's big arch under the overhanging roof, between the two-storey arcades of the wings.
    mark = ['.#########.',
            '..#######..',
            '..##...##..',
            '..#.....#..',
            '###.....###',
            '#.#.....#.#',
            '###.....###',
            '#.#.....#.#',
            '#.#.....#.#',
            '###########']
    # Seen from Avenue Moulay Hassan: the pavilion's front faces south-east, so the camera looks north-west.
    return {'o': [o], 'p': p, 'v': 327, 'g': mark}
