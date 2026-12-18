"""Palais des Beaux-Arts de Lille, place de la Republique (Edouard Berard and Fernand Delmas, 1885 to 1892; court roofed
over by Louis and Victor Mollet, 1933 to 1935; renovation and the glass blade behind by Jean-Marc Ibos and Myrto Vitart,
1991 to 1997).

There is no mapped part list: OpenStreetMap (way 152835085, from the cadastre) outlines the palace well, 72 m along the
square and 88 m deep, and gives it one height of 40 m. The outline below is that ring in metres with its pilaster notches
smoothed. The heights come from the frontal view across the square (Wikimedia Commons, "Lille_palais_des_beaux_arts_face_2.jpg"),
scaled by the outline's 94.6 m from dome to dome, checked against the oblique view from the garden ("Facade du Palais des
Beaux-Arts de Lille.jpg"), the corner dome seen down the side ("Boulevard de la Liberte (Lille) et musee des beaux-arts.jpg")
and the rear ("Lille PdBA arriere.jpg"). Published: the competition of 1884, the dates, the 1 600 m2 atrium, OSM's 40 m to
the pavilion roofs. Estimated from the photographs: cornices of 22 to 26.5 m, the central mansard to 32 m, the two front
pavilions' tall slate roofs to 40 m, the corner domes and lanterns to 34.5 m, the rear pavilions to about 30 m, the low
closing range at the back (the palace was left unfinished there) at 11 m. The glass blade across the garden behind
(OSM way 40875557, 70 by 6.5 m, four storeys, at out = 119.5 to 126) is a building of its own and is left out: no
published height was found. `along` runs along the facade from south-west to north-east; `out` runs from the facade on the
square south-east into the building, the facade at out = 0, the rear at out = 88.
"""


def draw(h):
    s = h.site(40.9, 50.630707, 3.062369)
    part = h.part
    p = []
    # The front range between the pavilions: the gallery with the three great windows, under a mansard with its dormer.
    p.append(part(s.box(-17.3, 17.3, 5.3, 21), 0, 32.0, 9.0, 'mansard'))
    p.append(part(s.box(-2.5, 2.5, 4.5, 8), 23.0, 33.0, 2.5, 'gabled'))
    # The two front pavilions, standing forward on the square, each under its tall square slate roof.
    for sg in (1, -1):
        a0, a1 = sorted((sg * 18.9, sg * 36.0))
        p.append(part(s.box(a0, a1, 0, 20), 0, 26.5))
        b0, b1 = sorted((sg * 19.6, sg * 35.3))
        p.append(part(s.box(b0, b1, 1.0, 17.5), 26.5, 40.0, 13.5, 'pyramidal'))
    # The corner pavilions set back at the ends, with cut corners, each under a round dome and lantern.
    for sg in (1, -1):
        pts = [(36, 7.3), (44, 7.3), (47.3, 10.5), (47.3, 19), (44, 22), (36, 22)]
        p.append(part(s.ring([(sg * a, o) for a, o in pts]), 0, 22.0))
        ca, co = sg * 41.8, 14.6
        p.append(part(s.circle(ca, co, 4.6, 24), 22.0, 25.0))
        p.append(part(s.circle(ca, co, 4.6, 24), 25.0, 30.5, 5.5, 'dome'))
        p.append(part(s.circle(ca, co, 1.2, 12), 30.5, 34.5, 1.4, 'dome'))
    # The side wings down to the back, with their glazed hipped roofs.
    for sg in (1, -1):
        a0, a1 = sorted((sg * 21.0, sg * 37.3))
        p.append(part(s.box(a0, a1, 21, 70), 0, 27.0, 5.5, 'hipped'))
        a0, a1 = sorted((sg * 35.0, sg * 37.4))
        p.append(part(s.box(a0, a1, 64.5, 81.8), 0, 21.5))
    # The atrium in the middle, the old court under the Mollets' glass roof.
    p.append(part(s.box(-21, 21, 21, 72), 0, 21.0, 5.0, 'gabled'))
    # The back: two corner pavilions and the low range that closes the court between them.
    p.append(part(s.box(-19.5, 19.5, 72, 86.3), 0, 11.0))
    p.append(part(s.box(19.5, 35.4, 70, 88.8), 0, 31.0, 10.0, 'pyramidal'))
    p.append(part(s.box(-35.4, -19.5, 70, 88.8), 0, 30.0, 9.0, 'hipped'))
    # The ground the palace covers: OpenStreetMap's ring, smoothed; right half, mirrored for the left.
    half = [(0, 5.3), (17.3, 5.3), (17.3, 2), (18.9, 2), (18.9, 0), (36, 0), (36, 2), (37.4, 2), (37.4, 7.3), (44, 7.3),
            (47.3, 10.5), (47.3, 19), (44, 22), (37.3, 22), (37.3, 27.5), (35, 27.5), (35, 64.5), (37.4, 64.5),
            (37.4, 81.8), (35.4, 81.8), (35.4, 88.8), (19.5, 88.8), (19.5, 86.3), (0, 86.3)]
    ring = half + [(-a, o) for a, o in reversed(half[1:-1])]
    # Its mark: the facade on the square, the two tall pavilion roofs over the long front, the domes at its ends.
    mark = ['..#.....#..',
            '.###...###.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the place de la Republique: the facade faces north-west, so the camera looks south-east.
    return {'o': [s.ring(ring)], 'p': p, 'v': 131, 'g': mark}
