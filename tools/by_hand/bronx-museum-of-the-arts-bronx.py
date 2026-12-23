"""Bronx Museum of the Arts, 1040 Grand Concourse at East 165th Street.

Two buildings side by side on the Concourse's east side. The South Wing, on the corner, is the former Young Israel
synagogue (Simon B. Zelnick, 1959-61). The city converted it into the museum in 1982-83, and Castro-Blanco, Piscioneri
& Feder refaced it in 1988 in dark granite and metal panels with ribbon windows and a glass atrium on 165th Street. The
North Wing at 1046 Grand Concourse (Arquitectonica, 2006) has three tall storeys behind a pleated aluminium front of
seven folded pieces with fritted-glass slits between them, black-and-white block side walls, and a sculpture garden
on the second floor at the back. Marvel Architects began renovating the South Wing in July 2024 (a new folded roof
and a glazed corner lobby), with reopening due in autumn 2027. Only the wing's present shell is drawn here, as the
photographs show it; the new roof is left out.

Sources: OpenStreetMap footprints (ways 275342804, the South Wing, and 275342798, the North Wing, from NYC building
data); Wikipedia (dates, architects, three storeys, the seven pleats); Wikimedia Commons "Bronx Museum white jeh.jpg"
(2010, the North Wing from across the Concourse) and "Bronx Museum Art jeh.JPG" (2008, the South Wing from 165th
Street). Published: the North Wing roof at 15.2 m (NYC building data). The South Wing is mapped at 3.9 m, which
the photographs contradict; its heights (about 8 to 10.5 m) are estimated from the photographs, and so are the
pleats' tops (16 to 17.5 m) and the atrium.

`along` runs north up the Grand Concourse from the corner of 165th Street (bearing 23.8); `out` runs east, away from
the Concourse, along 165th Street. The Concourse frontage is at out = -3.9 (the pleats stand to -4.1), and 165th
Street is at along = -17.7.
"""


def draw(h):
    s = h.site(23.8)
    part = h.part
    box = s.box
    p = []
    # South Wing, the former synagogue refaced in 1988: a grey body behind the Concourse front.
    p.append(part(box(-17.7, 20.7, -3.9, 19.3), 0, 9.0))
    p.append(part(box(-17.7, -5.0, -3.9, 10.0), 0, 9.5))          # the bannered block on the corner
    # The glass atrium on 165th Street: a low glazed hall under a sloping roof, and a clerestory box above it.
    p.append(part(box(-17.7, -9.0, 10.0, 24.0), 0, 6.5, 1.5, 'skillion'))
    p.append(part(box(-12.5, -3.0, 11.5, 23.0), 0, 10.5, 1.0, 'hipped'))
    # The taller grey block east of the atrium, the ribbon-window wing at the back of 165th Street, and the rear.
    p.append(part(box(-17.7, 10.9, 24.0, 32.1), 0, 10.5))
    p.append(part(box(-17.7, -4.1, 32.1, 43.5), 0, 8.5))
    p.append(part(box(-4.1, 5.9, 32.1, 35.7), 0, 8.5))
    p.append(part(box(10.9, 20.7, 19.3, 32.1), 0, 8.0))
    # North Wing (Arquitectonica, 2006): the gallery block, lower at the back under the sculpture garden.
    p.append(part(box(20.7, 44.0, -1.2, 13.0), 0, 15.2))
    p.append(part(box(20.7, 44.0, 13.0, 19.9), 0, 5.0))
    p.append(part(box(42.0, 44.0, 13.0, 19.9), 5.0, 14.0))         # the black block side wall carried to the back
    # The pleated front: seven folded aluminium pieces, a sawtooth in plan, a little taller to the north.
    w = (44.0 - 20.7) / 7
    for i in range(7):
        a0 = 20.7 + i * w
        top = 16.0 + 1.5 * i / 6
        p.append(part(s.ring([(a0, -1.2), (a0 + w, -4.1), (a0 + w, -1.2)]), 0, top))
        p.append(part(box(a0, a0 + w, -1.2, 1.5), 0, top))
    # The ground both wings cover, as OpenStreetMap outlines it (along, out).
    o = s.ring([(-17.7, -3.9), (20.7, -3.9), (20.7, -2.7), (40.9, -2.7), (40.8, -4.0), (44.0, -4.1), (44.0, 19.8),
                (20.7, 19.9), (20.7, 19.2), (10.8, 19.3), (10.9, 32.1), (5.9, 32.2), (5.9, 35.7), (-4.1, 35.8),
                (-4.1, 43.5), (-17.6, 43.5)])
    # Its mark: the North Wing's pleats with their glass slits, the low South Wing beside them.
    mark = ['#.#.#.#....',
            '#######....',
            '#.#.#.#....',
            '#.#.#.#....',
            '#.#.#.#....',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '###########']
    # Seen from across the Grand Concourse, looking east-southeast at the pleated front, the South Wing to its right.
    return {'o': [o], 'p': p, 'v': 105, 'g': mark}
