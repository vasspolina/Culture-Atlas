"""National Gallery, Trafalgar Square, London (William Wilkins, 1832 to 1838; E. M. Barry's rooms and dome, 1872 to
1876; Sainsbury Wing, Venturi, Scott Brown and Associates, 1991).

The mapped file (tools/by_hand/mapped/national-gallery-london.json) is not this building: it is an unnamed block some
200 m to the south-west, by the Mall. The record's pin stands in Trafalgar Square, about 140 m south of the portico,
so everything here is set out from the middle of the central dome (51.50867, -0.128316) and not from the pin.
OpenStreetMap does map the gallery, as an unnamed building (way 1387097848) beside the Sainsbury Wing (way 1387097847),
with parts for the portico, the dome and the two end cupolas; the two outlines and the places of those parts are taken
from there (Overpass, 18 Dec 2026). The heights are OpenStreetMap's (columns to 13 m, entablature to 15 m, pediment to
17 m, cupolas to 23 m, dome to 27 m, Sainsbury Wing 18 m with a rear block to 23 m), lowered where the one photograph
used (Wikimedia Commons, the view from the top of Nelson's Column, geograph 287253) shows otherwise: the front range to
a 16 m parapet, the galleries behind it lower under glazed hipped roofs, the Sainsbury Wing level with Wilkins's
cornice. No published height was found; all heights are estimates. The roofs behind the front (the central hall,
Barry's octagon and cross of rooms, the north block) are placed by eye from that photograph.
`along` runs with the front, from the Sainsbury Wing east-north-east to St Martin's; `out` runs south-south-east, to
the square. The front wall is at out = 0, the portico's steps reach out = 10.6, the front is 142 m long.
"""


def draw(h):
    s = h.site(75, 51.508670, -0.128316)
    part = h.part
    main = [(-70.6, -3.4), (-56.3, -3.5), (-56.3, 1.8), (-46.9, 1.8), (-46.9, 0.1), (-37.9, 0.1), (-37.9, 3.3),
            (-25.6, 3.2), (-25.6, 0.0), (-16.5, -0.1), (-16.5, 2.5), (-10.3, 2.4), (-10.4, 10.5), (10.4, 10.6),
            (10.4, 2.5), (16.5, 2.5), (16.5, 0.1), (25.7, 0.0), (25.7, 3.2), (38.0, 3.1), (38.0, -0.1), (47.1, -0.1),
            (47.1, 1.8), (56.2, 1.8), (56.3, -3.8), (71.1, -3.5), (70.9, -20.0), (63.3, -20.0), (63.8, -61.7),
            (61.7, -63.5), (8.1, -63.7), (8.2, -73.3), (-8.3, -73.4), (-8.2, -75.0), (-16.3, -75.1), (-16.2, -76.8),
            (-22.4, -76.7), (-22.4, -78.4), (-26.9, -78.4), (-26.9, -76.6), (-33.7, -76.6), (-33.8, -80.5),
            (-34.9, -80.5), (-34.5, -106.6), (-78.8, -106.7), (-79.1, -67.2), (-68.7, -67.2), (-68.6, -63.8),
            (-71.3, -63.9), (-71.4, -47.3), (-67.8, -47.3), (-67.6, -19.8), (-70.6, -19.7)]
    wing = [(-78.6, -30.2), (-78.6, -47.3), (-79.5, -47.4), (-79.5, -50.8), (-111.2, -48.9), (-119.8, -48.4),
            (-118.0, -9.8), (-111.5, 12.5), (-110.1, 17.4), (-91.9, 12.9), (-86.9, 8.3), (-82.7, -0.2), (-80.4, -2.9),
            (-78.3, -4.5)]
    p = []
    # The galleries behind the front, to their eaves.
    p.append(part(s.ring(main), 0, 13.0))
    # Wilkins's front range: long and low, stepping forward at the two side porticoes and the end pavilions.
    front = [(-70.6, -3.4), (-56.3, -3.5), (-56.3, 1.8), (-46.9, 1.8), (-46.9, 0.1), (-16.5, -0.1), (-16.5, 2.5),
             (16.5, 2.5), (16.5, 0.1), (47.1, -0.1), (47.1, 1.8), (56.2, 1.8), (56.3, -3.8), (71.1, -3.5), (70.9, -20.0),
             (-70.6, -19.7)]
    p.append(part(s.ring(front), 0, 16.0))
    # The central portico: the podium and its two side stairs, eight columns across and one behind each end, the
    # entablature, the pediment.
    p.append(part(s.box(-10.4, 10.4, 2.5, 10.6), 0, 3.0))
    p.append(part(s.box(-16.5, -10.4, 2.5, 7.5), 0, 1.6))
    p.append(part(s.box(10.4, 16.5, 2.5, 7.5), 0, 1.6))
    for i in range(8):
        p.append(part(s.circle(-9.55 + i * 19.1 / 7, 9.6, 0.6, 8), 3.0, 13.0))
    for a in (-9.55, 9.55):
        p.append(part(s.circle(a, 6.8, 0.6, 8), 3.0, 13.0))
    p.append(part(s.box(-10.4, 10.4, 2.5, 10.6), 13.0, 15.0))
    q = part(s.box(-10.4, 10.4, 2.5, 10.6), 15.0, 17.5, 2.5, 'gabled')
    q[6] = 1                      # the ridge runs back from the square
    p.append(q)
    # The two side porticoes: four columns each between raised ends, under a plain entablature.
    for a0 in (-37.9, 25.7):
        p.append(part(s.box(a0, a0 + 12.3, 0, 3.2), 0, 3.5))
        for i in range(4):
            p.append(part(s.circle(a0 + 1.6 + i * 3.03, 2.5, 0.5, 8), 3.5, 13.0))
        p.append(part(s.box(a0, a0 + 12.3, 0, 3.2), 13.0, 16.0))
    # The dome behind the pediment: a square base, the drum, the dome.
    p.append(part(s.box(-7.0, 7.0, -7.0, 2.5), 16.0, 18.0))
    p.append(part(s.circle(0, 0, 4.8, 16), 18.0, 22.0))
    p.append(part(s.circle(0, 0, 5.2, 16), 22.0, 27.5, 5.0, 'dome'))
    p.append(part(s.circle(0, 0, 0.7, 8), 27.0, 29.5, 1.5, 'cone'))
    # The two end cupolas, the pepper pots.
    for a in (-51.5, 51.7):
        p.append(part(s.box(a - 2.6, a + 2.6, -5.6, -0.4), 16.0, 18.0))
        p.append(part(s.circle(a, -3.0, 1.9, 8), 18.0, 23.0, 2.0, 'dome'))
    # Behind the front: the central hall, Barry's octagon with its dome and the cross of rooms round it, and the
    # rows of top-lit rooms to the west, each under a glazed hipped roof.
    def roof(a0, a1, o0, o1, top=17.0):
        p.append(part(s.box(a0, a1, o0, o1), 13.0, top, top - 13.5, 'hipped'))
    roof(-7, 7, -62, -20, 18.0)
    roof(20, 62, -47, -37)
    roof(36, 46, -62, -22)
    p.append(part(s.circle(41, -42, 9.0, 8), 13.0, 23.0, 5.0, 'dome'))
    p.append(part(s.circle(41, -42, 2.2, 8), 22.0, 25.0, 1.0, 'cone'))
    roof(10, 32, -33, -22)
    roof(50, 62, -33, -22)
    roof(-66, -10, -33, -22)
    roof(-66, -10, -46, -35)
    roof(-68, -10, -62, -49)
    roof(-30, 6, -72, -64)
    # The north block of 1975, towards Orange Street.
    p.append(part(s.box(-78.8, -34.6, -106.6, -67.2), 13.0, 17.0))
    # The Sainsbury Wing: the block, its taller rear, and the round link to the old building above the passage.
    p.append(part(s.ring(wing), 0, 16.0))
    p.append(part(s.ring([(-110.7, -42.5), (-111.2, -48.9), (-79.5, -50.8), (-79.5, -47.4), (-78.6, -47.3), (-78.6, -36.7),
                          (-89.8, -36.4), (-92.7, -41.4), (-97.5, -40.8), (-100.1, -43.6)]), 16.0, 20.0))
    p.append(part(s.circle(-73.2, -33.8, 6.2, 16), 6.0, 16.0))
    # Its mark: the long front with the dome and the two pepper pots above, the pediment and the columns below.
    mark = ['.....#.....',
            '....###....',
            '.#..###..#.',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Trafalgar Square: the camera looks north-north-west at the portico.
    return {'o': [s.ring(main), s.ring(wing)], 'p': p, 'v': 345, 'g': mark}
