"""Harwood Museum of Art, 238 Ledoux Street, Taos, New Mexico.

A cluster of flat-roofed adobe blocks round an entrance court open to the street: a two-storey house along its south side, a
low entrance hall with a porch in the corner, taller galleries stepping up behind it to the south-west, and a one-storey arm down
the east side of the court.

Measured, on the federal laser survey of 2015 (USGS_LPC_NM_CO_Southern_San_Luis_TL_2015), above the paving of the court:
entrance hall 4.5 m, the block behind it 7.5, main gallery 9.7, the house 7.8, the east arm 3.6.
The ground falls about 2 m to the west and 6 m to the ravine on the south, so walls there are taller than drawn. OpenStreetMap's outlines (ways 312519977 and 312519978)
agree with the survey to 1-2 m, which is followed. Photographs of the court from every side: harwoodmuseum.org, whichmuseum.co.uk,
thewanderingchick.com, thevalemagazine.com, southwestdiscovered.com.
The building on the west side of the court (way 312519978) is left out: a sign at its gate names the museum store, but no source says how
much of it the museum uses. Estimated: how deep the porches are (2 m), and the height of their beams.
Left out: chimneys, garden walls, gates, beam ends, plant on the roofs.

`along` runs east (bearing 85.5) from the record's pin, `out` runs south; the court is at out -20 to -5.
"""


def draw(h):
    s = h.site(85.5, 36.405765521, -105.57711132)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    p = [
        # the east arm and the two-storey house
        B(4.8, 11.2, -20.5, -8.6, 0, 3.6), B(5.4, 12.4, -8.6, -0.8, 0, 7.1),
        B(-10.8, 12.4, -0.8, 5, 0, 7.8), B(-1, 12.4, 5, 9.6, 0, 7.6), B(-10.8, -1, 5, 10.6, 0, 4.9),
        B(-3.2, 1.2, -3, -0.8, 2.9, 8.1), B(-3.2, 3.4, -3, -0.8, 2.6, 2.9), B(6, 12.4, 9.6, 16, 0, 7.3),
        # the entrance hall, with its porch
        B(-22.6, -10.8, -2.9, 11, 0, 3.0), B(-13, -10.8, -4.9, -2.9, 0, 3.0), B(-22.6, -10.8, -4.9, 11, 3.0, 4.5),
        # the galleries
        B(-29.2, -22.6, -5, 0.6, 0, 7.5), B(-31.4, -29.2, -3.2, 0.6, 0, 7.5),
        B(-35.6, -22.9, 0.6, 20.4, 0, 9.7),
        B(-22.9, -17.5, 0.8, 8, 0, 7.3), B(-22.9, -17.2, 8, 24.4, 0, 8.2), B(-17.5, -13.4, 5.4, 14.2, 0, 6.9),
        B(-50.5, -35.6, 3.8, 11.2, 0, 6.7), B(-50.5, -35.6, 11.2, 20.4, 0, 7.5), B(-48.8, -35.6, 20.4, 31.6, 0, 6.7),
        B(-35.6, -17.5, 20.4, 31.4, 0, 4.9),
    ]
    for a in (-3.2, -1.1, 1, 3.1):                  # posts of the porch under the house's middle
        p.append(B(a, a + .3, -3, -2.7, 0, 2.6))
    main = [(-50.5, 3.8), (-36.4, 3.8), (-35.6, 0.6), (-31.4, 0.6), (-31.4, -3.2), (-29.2, -3.2), (-29.2, -5), (-10.8, -4.9), (-10.8, -0.8), (-3.2, -0.8),
            (-3.2, -3), (3.4, -3), (3.4, -0.8), (5.4, -0.8), (5.4, -8.6), (4.8, -8.6), (4.8, -20.5), (11.2, -20.5), (11.2, -8.6), (12.4, -8.6), (12.4, 16), (6, 16), (6, 9.6),
            (-1, 9.6), (-1, 10.6), (-13.4, 11), (-13.4, 14.2), (-17.2, 14.2), (-17.2, 31.4), (-35.6, 31.6), (-48.8, 31.6), (-48.8, 20.4), (-50.5, 20.4)]
    return {'o': [s.ring(main)], 'p': p, 'v': 205, 'g': [
        '....####...',
        '....####...',
        '..######...',
        '..######.##',
        '..#.##.#.##',
        '###########',
        '###########',
        '#.#.#.#.###',
        '#.#.#.#.#.#',
        '###.#.#.###']}
