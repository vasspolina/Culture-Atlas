"""Max Ernst Museum Brühl des LVR, Max-Ernst-Allee 1, Brühl: the white classicist Benediktusheim of 1844, three wings round a
court open to the west, with a glass pavilion set between the wings.

The Cologne architects Thomas van den Valentyn and Seyed Mohammad Oreyzi converted it; the museum opened in 2005
(maxernstmuseum.lvr.de). The temporary exhibition hall and the event hall lie underground in front of the house; the
stone roof of that part stands about a metre out of the ground as the terrace (baunetzwissen.de) and is drawn as such.

Measured on North Rhine-Westphalia's state aerial, open building model and 0.5 m surface heights, above a ground taken at
62.1 m above sea: eaves 10.7 m, wing ridges 14.2 m, ridge between them 13.4 m, pavilion roof 5.8 m, terrace 1.1 m.
Estimated from the photograph: the thickness of the pavilion roof and its two free-standing white walls. The depth of
the small gables on the outer sides of the wings is from the aerial.
Photograph: baunetzwissen.de (Rainer Mader), the front from the terrace; the section on the same page; the aerial.

`along` runs north (bearing 14), `out` runs east, away from the terrace; the pin is on the north wing.
"""


def draw(h):
    s = h.site(14, 50.830326, 6.909934)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    # the old house
    box(-35.9, -26.5, -23.3, 9.4, 0, 14.2, 3.5, 'gabled')
    box(-11.0, -1.8, -23.3, 9.4, 0, 14.2, 3.5, 'gabled')
    box(-31.2, -6.4, -3.9, 9.4, 0, 13.4, 2.7, 'gabled')
    box(-36.5, -31.2, -10.2, -3.0, 0, 13.7, 3.0, 'gabled', 1)
    box(-6.4, -1.2, -10.0, -2.9, 0, 13.7, 3.0, 'gabled', 1)
    # the terrace, the roof of the underground halls
    box(-35.4, -1.1, -56.0, -23.3, 0, 1.1)
    box(-26.5, -11.0, -23.3, -3.9, 0, 1.1)
    # the glass pavilion under its wide white roof
    box(-20.7, -14.4, -9.6, -5.5, 1.1, 5.4)
    box(-22.6, -12.3, -29.6, -9.6, 1.1, 5.4)
    box(-22.6, -14.5, -36.7, -29.6, 1.1, 5.4)
    box(-12.8, -12.3, -41.0, -29.6, 1.1, 5.4)
    box(-21.0, -20.5, -41.0, -36.7, 1.1, 5.4)
    box(-24.8, -12.2, -41.0, -5.5, 5.4, 5.8)

    outline = [s.ring([(-35.4, -56.0), (-1.1, -56.0), (-1.1, -23.3), (-1.8, -23.3), (-1.8, -10.0), (-1.2, -10.0), (-1.2, -2.9),
                       (-1.8, -2.9), (-1.8, 9.4), (-35.9, 9.4), (-35.9, -3.0), (-36.5, -3.0), (-36.5, -10.2), (-35.9, -10.2),
                       (-35.9, -23.3), (-35.4, -23.3)])]
    # The mark: two gables, the range between them, the pavilion in front.
    mark = ['..#.....#..',
            '.###...###.',
            '###########',
            '#.#######.#',
            '###########',
            '####...####',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    return {'o': outline, 'p': p, 'v': 104, 'g': mark}
