"""Today Art Museum, Building 1 (the main hall), Pingguo Community, 32 Baiziwan Road, Beijing (Wang Hui, 2002-2004,
in the boiler house of the Beijing Brewery, built 1957).

The museum has three halls on the Pingguo site, a few minutes' walk apart. The pin, OpenStreetMap's "Today Art Museum"
node, sits on Building 1, the converted boiler house at the west end of the site by Huangmuchang Road. That is the
building drawn here; the other halls are not.
Sources: photographs on Flickr (2007 to 2009), from the plaza to the north and from the northeast. They show a blind
brick cube, a row of figures on the west part of its north parapet, a folded steel canopy on splayed legs over the
entrance, a stepped ramp that climbs to an entrance at the raised first floor, and the dark Pingguo slab right beside
it to the east. Also Esri aerial imagery and the OpenStreetMap footprint (way 258198430, traced from Bing in 2011:
40 by 32 m, which matches the aerial). Press reports (Beijing Morning Post, 2010) give the 1957 date and say it "looks
four storeys high", with a main hall about 12 m high.
Published: footprint (mapped), date, storey count. Estimated: the parapet at 20 m, from the two-sided perspective of a
photograph taken from the northeast (with the mapped 40 by 32 m plan), checked against the building's 37 m winter
shadow in the aerial. Also estimated from the photographs: the canopy about 11 m deep and about 8.5 m up, the ramp
2.4 m high. `along` runs east along the north (entrance) facade from its northwest corner; `out` runs south into the
building, so the plaza in front is at negative `out`.
"""


def draw(h):
    s = h.site(91.85, 39.898742, 116.4613792)
    part = h.part
    p = []
    # The boiler house: one brick cube on the mapped footprint, flat roof behind a level parapet.
    ring = [[116.4613672, 39.8984538], [116.4613792, 39.898742], [116.4618489, 39.8987304], [116.4618369, 39.8984422],
            [116.4613672, 39.8984538]]
    p.append(part(ring, 0, 20.0))
    # The stepped ramp up to the raised entrance, across most of the facade.
    for i, (o0, z) in enumerate(((-14.0, 0.6), (-10.5, 1.2), (-7.0, 1.8), (-3.5, 2.4))):
        p.append(part(s.box(2.0, 31.0, o0, 0.0), 0, z))
    # The folded canopy over the ramp, from near the east corner to short of the west one, tilting up at its front edge.
    p.append(part(s.box(1.0, 32.0, -5.5, 0.0), 7.6, 8.2))
    p.append(part(s.box(1.0, 32.0, -11.0, -5.5), 8.2, 8.8))
    # The splayed legs at its two ends, as thin plates that widen towards the ground.
    for a in (1.0, 31.6):
        p.append(part(s.box(a, a + 0.4, -11.5, -1.0), 0, 2.6))
        p.append(part(s.box(a, a + 0.4, -11.0, -4.0), 2.6, 5.4))
        p.append(part(s.box(a, a + 0.4, -11.0, -8.0), 5.4, 8.2))
    # Its mark: the brick cube with its blind windows and the figures on the parapet, the canopy on its legs and the ramp.
    mark = ['......#.#.#',
            '###########',
            '##.##.##.##',
            '###########',
            '##.##.##.##',
            '###########',
            '##########.',
            '##.......#.',
            '#.#.....#.#',
            '#..#####..#',
            '###########']
    # Seen from the plaza to the north and a little east, as in the photographs.
    return {'o': [ring], 'p': p, 'v': 200, 'g': mark}
