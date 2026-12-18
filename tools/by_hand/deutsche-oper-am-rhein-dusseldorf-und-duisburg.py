"""Opernhaus Duesseldorf, Heinrich-Heine-Allee 16a, the house of the Deutsche Oper am Rhein in Duesseldorf (Stadttheater
1873 to 1875; auditorium destroyed 1943; rebuilt 1954 to 1956 by Paul Bonatz, Julius Schulte-Frohlinde and Ernst Huhn;
stage technology and the rear block renewed 2006 to 2007). The record also names the Theater Duisburg; the pin is on the
Duesseldorf house, which is drawn here.

OpenStreetMap outlines the house well (way 23445775, "Opernhaus Duesseldorf", 89 m east to west, 46 m north to south,
the travertine front on Heinrich-Heine-Allee as a 27 m wide block standing 5 m proud), but as one flat block of five
storeys. From the photographs on Wikimedia Commons: the west front and the south-west corner today ("Opernhaus in
Duesseldorf-Stadtmitte, von Westen" and "von Suedwesten"), the north-west corner in 1959 (Bundesarchiv B 145
Bild-F006251-0008), the east end from the Hofgarten, and two views from the Ferris wheel on the Koenigsallee in 2016
that show the roofs: the cubic front and side ranges at one cornice; over them the low drum of the auditorium, round to
the west with a band of glazing; behind it the stage tower with a flat dark roof and three vents; a higher range with
tall windows on the south side in front of the stage tower, a glazed stair box, and the rear block to the east with two
set-back storeys clad in green-blue metal and a glazed round stair tower at its south-east corner.
Published: the outline (OpenStreetMap, from the cadastre), the stage, 22.5 by 14.75 m (Wikipedia), the four granite
pillars under the front. Estimated from the photographs: every height (cornice about 19 m from the front's storeys,
the drum about 24 m, the stage tower about 29 m, the rear block's set-back storeys 23 and 26.5 m, its north-east box
27.5 m), and where on the plan the drum, stage tower and upper ranges stand. No published heights were found.
`along` runs east, from Heinrich-Heine-Allee towards the Hofgarten; `out` runs south, towards the Steigenberger
Parkhotel. The pin sits inside the building, about 25 m behind the front.
"""


def draw(h):
    s = h.site(90.3)
    part = h.part

    def box(e0, e1, n0, n1, base, top, roof=0, shape=''):
        # in metres east and north of the pin
        return part(s.box(e0, e1, -n1, -n0), base, top, roof, shape)

    # OpenStreetMap's outline, in metres east and north of the pin; the front block is the strip west of -14.5.
    pts = [(-13.4, 20.9), (3.6, 20.5), (3.6, 21.1), (14.1, 20.8), (14.1, 20.3), (22.0, 20.1), (22.1, 25.1), (38.8, 24.8),
           (38.7, 19.7), (56.4, 19.4), (56.4, 18.2), (64.3, 18.0), (64.1, 10.2), (68.6, 10.1), (68.5, 3.7), (70.2, 3.7),
           (69.9, -8.0), (68.2, -8.0), (68.0, -14.3), (63.4, -14.2), (63.2, -22.2), (55.4, -22.0), (55.4, -23.3),
           (37.6, -22.9), (37.6, -21.7), (21.0, -21.4), (21.0, -22.6), (-14.3, -21.9), (-14.2, -14.1), (-16.6, -14.1),
           (-19.0, -14.0), (-18.7, -0.6), (-18.4, 13.2), (-16.0, 13.1), (-13.6, 13.1)]
    k = s.k
    def ll(e, n):
        return [round(s.lon + e / k, 7), round(s.lat + n / 111320, 7)]
    outline = [ll(e, n) for e, n in pts]
    outline.append(outline[0])
    body = [ll(e, n) for e, n in pts if e > -14.5]
    body.append(body[0])

    p = []
    # The body: side ranges, foyers and the rear block, all to the one cornice.
    p.append([[body], 0, 19.0, 0, '', None, 0])
    # The travertine front: three storeys over the open ground floor, on four granite pillars.
    p.append(box(-19.0, -14.0, -14.0, 13.2, 5.4, 19.5))
    p.append(box(-15.5, -14.0, -14.0, 13.2, 0, 5.4))
    for n in (-13.0, -4.6, 3.8, 12.2):
        p.append(box(-19.0, -18.0, n - 0.6, n + 0.6, 0, 4.6))
    # The balcony that runs across the whole front and round the south-west corner, over the ground floor.
    p.append(box(-21.0, -14.0, -24.0, 21.0, 4.6, 5.4))
    p.append(box(-14.0, 20.0, -24.0, -21.9, 4.6, 5.4))
    # The auditorium's drum, round to the west, a little above the cornice.
    p.append(part(s.circle(8.0, 0, 14.0), 19.0, 23.0))
    p.append(box(8.0, 22.0, -14.0, 14.0, 19.0, 23.0))
    p.append(part(s.circle(8.0, 0, 13.4), 23.0, 24.0))
    p.append(box(8.0, 22.0, -13.4, 13.4, 23.0, 24.0))
    # The stage tower over the stage (22.5 by 14.75 m), flat-roofed, with its three vents.
    p.append(box(22.0, 40.0, -15.0, 14.0, 19.0, 29.0))
    for n in (-4.0, 0.0, 4.0):
        p.append(box(29.5, 32.5, n - 1.4, n + 1.4, 29.0, 30.2, 1.2, 'gabled'))
    # On the south side: the range with tall windows in front of the stage tower, and the glazed stair box beside it.
    p.append(box(17.0, 34.0, -22.0, -15.0, 19.0, 25.5))
    p.append(box(34.0, 40.0, -21.0, -15.0, 19.0, 24.0))
    # The rear block: two set-back storeys clad in metal, and the taller box at its north-east corner.
    p.append(box(40.0, 63.0, -20.0, 16.0, 19.0, 23.0))
    p.append(box(42.0, 57.0, -15.0, 10.0, 23.0, 26.5))
    p.append(box(56.0, 63.0, -9.0, 16.0, 23.0, 27.5))
    # The glazed round stair tower at the south-east corner.
    p.append(part(s.circle(63.5, 19.0, 4.0, 24), 0, 19.6))
    # Its mark: the travertine front with its three tall windows, the balcony and the pillars.
    mark = ['....######.',
            '..########.',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.']
    # Seen from the south-west, from the corner of Heinrich-Heine-Allee: the front and the long south side.
    return {'o': [outline], 'p': p, 'v': 65, 'g': mark}
