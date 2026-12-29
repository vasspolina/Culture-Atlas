"""Moderne Galerie of the Saarlandmuseum, Saarbrücken: flat-roofed pavilions by Hanns Schönecker (1964 to 1976) in a garden
on the Saar, and the taller fourth pavilion finished by Kuehn Malvezzi and opened in November 2017.

Measured: walls and flat roofs from the state survey's building model (Saarland LoD2, INSPIRE WFS), above the forecourt at
190.8 m; the fourth pavilion is 15.3 m high there, and the architects' north elevation (ArchDaily) scales to the same.
OpenStreetMap agrees with the plan to about a metre and names the parts. Seen in photographs: the forecourt side and the
fourth pavilion (ArchDaily, the museum's site), and the roofs from above (Esri World Imagery), which show the narrow court
beside the lecture hall and the skylight. Estimated: the depth of that court, the height of the skylight, and the glass
storeys, which are drawn as solid. The ground falls about 2 m to the river; that is left out.

Corners are given in metres east and north of the pin (`en`), as they were read from the survey; `along` and `out` are not used.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def en(pts):   # metres east and north of the pin, as the survey's corners were read
        k = s.k
        return [[round(s.lon + e / k, 6), round(s.lat + n / 111320, 6)] for e, n in pts + pts[:1]]

    p = []
    # The fourth pavilion and the skylight over its tall room.
    fourth = [(-17, 37.6), (-50.8, 49.2), (-62.2, 15.5), (-28.4, 4)]
    p.append(part(en(fourth), 0, 15.3))
    p.append(part(en([(-28.0, 20.2), (-44.4, 25.9), (-46.7, 19.5), (-30.3, 13.8)]), 15.3, 16.2))
    # The foyer round its narrow court, and the lecture hall standing a little higher in it.
    court = en([(5.3, 7.9), (-11.0, 13.5), (-12.6, 9.3), (3.9, 3.5)])
    ring = en([(14, 15.2), (-20.5, 27.1), (-31.1, -3.7), (3.5, -15.5)])
    p.append([[ring, court], 0, 4.5, 0, '', None, 0])
    p.append(part(en([(3.9, 3.5), (-12.6, 9.3), (-15.8, 0), (0.6, -5.7)]), 4.5, 5.6))
    # The three gallery pavilions, stepping back from one another, and the hall for changing exhibitions.
    p.append(part(en([(-19.2, -7.7), (-38.5, -1.2), (-45.2, -20.5), (-25.9, -27.3)]), 0, 10.5))
    p.append(part(en([(-42.5, -12.8), (-61.8, -6.2), (-68.4, -25.5), (-49.2, -32.2)]), 0, 10.5))
    p.append(part(en([(-65.6, -17.3), (-85.4, -10.4), (-92.1, -30.2), (-72.2, -36.8)]), 0, 9.5))
    p.append(part(en([(35.8, -9.2), (8.9, 0.2), (-0.5, -27), (26.5, -36.2)]), 0, 8.5))
    outline = [en(fourth), ring] + [q[0][0] for q in p[4:]]
    # The tall fourth pavilion with its slab of lettered panels, and the lower pavilions beside it.
    mark = ['#######....',
            '#.....#....',
            '#.###.#....',
            '#.###.#.###',
            '#...#.#.#.#',
            '#...#######',
            '#...#.#.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 75, 'g': mark}
