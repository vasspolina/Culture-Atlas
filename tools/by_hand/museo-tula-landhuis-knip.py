"""Museo Tula, Landhuis Knip (Kenepa), Bandabou, Curaçao.

The plantation house of Knip, where the slave revolt led by Tula began in 1795; the house was rebuilt after it and
restored in the 1980s, and the museum has been in it since 2007 (Curaçao Monuments; the museum's own pages). A long
yellow house of one floor on a high terrace, under a steep tiled roof with dormers and a lower hipped end to the south;
a fan-shaped stair climbs the terrace on the west. West of it stand a small square pavilion with a pyramid roof and a
long low outbuilding, which the museum also uses.

Sources: OpenStreetMap ways 373914273 (named Landhuis Knip), 946183227 and 946183228: the three outlines. Esri aerial at
zoom 18. Photographs: a drone view from the south-west (curacao.com), the stair and the west front (Flickr,
visit-curacao.com, Monumentenzorg Curaçao), all captioned Landhuis Knip or Museo Tula.
Read from the photographs, against doors and people: terrace 2.5 m, house eaves 5.7 m and ridge 9.2 m, outbuilding
eaves 3 m and ridge 5.5 m, pavilion walls 4.5 m.
Estimated: how far south the main roof runs before the lower end (from the drone view).
Left out: the dormers, the chimney, the ramp, garden walls.

`along` runs east from the pin, `out` runs south. The stair is on the side where along is negative.
"""


def draw(h):
    s = h.site(90)
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    box(-5.5, 5.7, -11, 15.5, 9.2, 0, 3.5, 'gabled')          # the house
    box(-5.5, 5.7, 15.5, 22.2, 7.7, 0, 2, 'hipped')           # its lower south end
    box(-11, -5.5, -11, 14, 2.5)                              # terrace on the west
    box(-13, -11, -2, 5, 1.7)                                 # the stair, in two steps
    box(-15, -13, -3, 6, 0.8)
    box(-17.8, -13.6, -8.2, -4.4, 6.5, 0, 2, 'pyramidal')     # pavilion
    box(-41, -18.5, -10.5, -5, 5.5, 0, 2.5, 'gabled')         # outbuilding
    o = [s.box(-15, 5.7, -11, 22.2), s.box(-41, -13.6, -10.5, -4.4)]
    return {'o': o, 'p': p, 'v': 75, 'g': [
        '.....#.....',
        '...#####...',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '...#####...',
        '..#######..']}
