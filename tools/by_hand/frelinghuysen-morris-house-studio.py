"""Frelinghuysen Morris House & Studio, 92 Hawthorne Street, Lenox (studio George L. K. Morris and George Sanderson,
1930-31; house John Butler Swann, 1941).

Where it stands: OpenStreetMap maps no building at the record's pin (42.349, -73.300, rounded) nor at the museum's own
OSM node (by the visitors' parking loop); the house is the white flat-roofed building in the woods about 330 m north,
OSM way 216181090 (addr. 92 Hawthorne Street, imported, no name), where Esri World Imagery shows a white and grey
flat-roofed block with a dark-roofed wing at its north-east end and a sand court to the north-west, just south-west
of the Brookhurst mansion. Sources for the form: the museum's photographs of the entrance court (the studio's tall
gabled block with its gridded studio window on the left, the two-storey flat-roofed house and a rounded parapet at its
right end, low one-storey walls in front) and of the garden side (the upper floor carried over a porch, the curved
parapet on the roof), the National Trust's account (two-storey stucco and glass-block house; a hipped roof added in
the 1950s, not visible in the photographs behind the parapets) and the aerial view.

Published: two storeys; nothing else. Estimated: the house 7.0 m to the parapet, the studio 7.5 m to its eaves and
10.5 m to the ridge (it stands about a storey above the house in the court photograph), the one-storey wings 3.5 to
4.0 m, the curved parapet 6.2 m. The plan is OpenStreetMap's outline, which fits the aerial view; the long low wing
that runs north-west from the studio is not in it and is taken from the aerial view (about 4 m by 16 m).

`along` runs along the house from its south-west end to the studio (bearing 60), `out` from the entrance court
(negative, north-west) to the garden (positive, south-east). Origin: the outline's corner at the house's south-west.
"""


def draw(h):
    s = h.site(60, 42.3519665, -73.3000268)
    part = h.part
    p = []
    # The south-west end: one storey with a roof terrace, and the rounded parapet at its corner with the house.
    p.append(part(s.box(-8.9, 0.4, -7.4, 0.2), 0, 4.0))
    p.append(part(s.circle(0.6, -3.4, 2.4, 24), 4.0, 6.2))
    # The house: two storeys, flat behind its parapet, from the terrace to the studio.
    p.append(part(s.box(0.4, 17.5, -9.3, 0.0), 0, 7.0))
    # The garden side: the upper floor carried over the porch.
    p.append(part(s.box(0.0, 11.9, 0.0, 3.1), 3.0, 7.0))
    # The studio: a tall block with a gabled roof, its ridge running from the court to the garden.
    p.append(part(s.box(17.5, 25.4, -15.0, 0.0), 0, 10.5, 3.0, 'gabled'))
    # The low wing that runs out from the studio along the court.
    p.append(part(s.box(12.5, 16.5, -25.0, -9.3), 0, 3.5))
    house = s.ring([(0, 0), (-8.9, -0.4), (-8.6, -7.5), (0.3, -7.1), (0.5, -9.6), (17.4, -8.9), (17.7, -15.2),
                    (25.5, -14.8), (24.7, 0.3), (12.0, -0.3), (11.8, 3.3), (-0.1, 2.8)])
    wing = s.box(12.5, 16.5, -25.0, -9.3)
    g = [
        '.#.........',
        '###........',
        '###.....##.',
        '##########.',
        '##.#.#.#.#.',
        '##########.',
        '###########',
        '#.##.###..#',
        '###########',
    ]
    return {'o': [house, wing], 'p': p, 'v': 150, 'g': g}
