"""Morgan Library & Museum, 225 Madison Avenue, New York: the block between 36th and 37th Streets east of Madison.

Four pieces joined into one: Pierpont Morgan's library (Charles McKim of McKim, Mead & White, 1902-06), a one-storey
marble palazzo on 36th Street set back behind a lawn and railing; the annex (Benjamin Wistar Morris, 1928) on the
corner of Madison and 36th, two storeys of the same marble under a low hipped metal roof; the brownstone house of
J. P. Morgan Jr. (Phelps Stokes house, 1850s, enlarged 1888) on the corner of Madison and 37th, a raised basement,
three storeys and an attic; and Renzo Piano's steel-and-glass additions of 2006: the entrance pavilion on Madison
between the house and the annex, Gilbert Court behind it, the cube gallery on 36th Street between the annex and the
McKim building, and the office pavilion on 37th Street east of the house.

Sources: the Wikipedia article (McKim lot 117 by 50 ft; annex two storeys, 90.67 by 60.5 ft; the house four storeys
with raised basement; the entrance building four storeys; Gilbert Court's glass roof 50 ft = 15.2 m; the cube
20 by 20 by 20 ft), RPBW's project page (the pavilions' places; overall height 23.8 m), OpenStreetMap's two footprints
(heights 14.1 m for annex and library, 23.6 m for the rest) and an Esri aerial view, and Wikimedia Commons photographs:
"Morgan Library entrance building and library annex.jpg", "Morgan Library McKim Building from east.jpg" and
"from west.jpg", "Phelps Stokes-J.P. Morgan Jr. House.jpg", "Morgan Library and Museum Apr 2026 113.jpg" and "114.jpg".
Published: plan sizes above, the court's 15.2 m, the cube's size, 23.8 m overall. Estimated from the photographs:
annex cornice 11.5 m and ridge 14.1 m, the McKim parapet 12.5 m and its raised central attic 14.3 m, the house
cornice 19 m and roof 21.5 m, the entrance pavilion 19.5 m, the office pavilion 23.5 m (it shades the house roof in
the aerial view), the low links between the old buildings and the court.

The frame stands at the pin with `along` running up Madison Avenue (bearing 29, the Manhattan grid): along = -33.4 is
the 36th Street frontage, along = 23 the 37th Street frontage; `out` runs east from the avenue, its frontage at -16.5.
Positions are taken from OpenStreetMap's footprints, which match the aerial view.
"""


def draw(h):
    s = h.site(29)
    part = h.part
    p = []
    # The annex on the corner of Madison and 36th: two marble storeys under a low hipped metal roof.
    p.append(part(s.box(-33.4, -14.2, -16.5, 12.2), 0, 14.1, 2.6, 'hipped'))
    # The McKim library on 36th Street, set back behind its lawn: the long block, the T's stem to the north,
    # the raised attic over the loggia and rotunda, and the East Room's skylight.
    p.append(part(s.box(-28.0, -11.6, 23.7, 58.6), 0, 12.5))
    p.append(part(s.box(-11.6, -5.6, 33.1, 46.2), 0, 11.0))
    p.append(part(s.box(-27.0, -8.0, 35.4, 46.6), 12.5, 14.3))
    p.append(part(s.box(-21.0, -14.5, 50.0, 56.5), 12.5, 13.4))
    # Piano's cube gallery between the annex and the library, its face to 36th Street behind a lawn.
    p.append(part(s.box(-19.8, -12.4, 14.0, 21.4), 0, 9.0))
    # The low links: from the annex to the court, and the old cloister from the cube to the library.
    p.append(part(s.box(-14.2, -8.1, -7.5, 14.0), 0, 8.0))
    p.append(part(s.box(-12.4, -8.1, 14.0, 33.1), 0, 6.5))
    # Gilbert Court: the glass-roofed hall that joins everything, to 15.2 m.
    p.append(part(s.box(-8.1, 9.0, -6.3, 30.7), 0, 15.2))
    # The entrance pavilion on Madison, steel panels over a glass ground floor, set back from the annex's face.
    p.append(part(s.box(-8.1, 3.2, -10.2, 4.0), 0, 19.5))
    # The Morgan house on the corner of 37th Street: brownstone to the cornice, the attic, a low hipped roof.
    p.append(part(s.box(9.0, 23.0, -15.2, 17.0), 0, 19.0))
    p.append(part(s.box(9.4, 22.6, -14.8, 16.6), 19.0, 21.5, 2.5, 'hipped'))
    # The office pavilion on 37th Street, east of the house.
    p.append(part(s.box(6.0, 21.2, 17.0, 30.5), 0, 23.5))
    # The ground the complex covers, as OpenStreetMap's two footprints join.
    ring = [(-8.1, -10.2), (3.2, -10.3), (3.3, -6.3), (6.9, -6.3), (6.9, -7.6), (8.3, -9.7), (8.3, -14.9), (22.9, -15.1),
            (23.2, 19.2), (21.2, 19.2), (21.3, 30.4), (-7.8, 30.7), (-7.8, 33.1), (-6.7, 33.1), (-6.7, 35.9), (-5.7, 35.9),
            (-5.6, 46.2), (-11.6, 46.3), (-11.6, 58.5), (-28.0, 58.7), (-28.3, 23.7), (-17.2, 23.6), (-17.2, 21.3),
            (-19.8, 21.4), (-19.8, 14.0), (-16.9, 13.9), (-16.9, 12.1), (-33.3, 12.2), (-33.5, -16.4), (-14.2, -16.6),
            (-14.1, -7.5), (-10.6, -7.6), (-10.6, -6.4), (-8.1, -6.4)]
    # Its mark: McKim's 36th Street front, the raised attic, the arched loggia with its columns, a niche in each wing.
    mark = ['...#####...',
            '###########',
            '####...####',
            '###.....###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the corner of Madison and 36th: the annex, the library down 36th Street, the pavilion and the house.
    return {'o': [s.ring(ring)], 'p': p, 'v': 45, 'g': mark}
