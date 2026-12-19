"""Toledo Museum of Art, Toledo, Ohio (Edward B. Green of Green & Wicks, with Harry W. Wachter; 1912, wings of the
1920s and 1933, the east wing holding the Peristyle concert hall).

A long two-storey block of white marble under a copper-tiled roof edge with cresting, Ionic colonnades set between solid
end piers on both long sides. OpenStreetMap outlines it well (its ring is copied below, checked against Esri aerial
imagery) but stands it at one height of 8 m. The outline is kept here and raised to the cornice;
on it the sloping copper band that runs round the whole perimeter, about 5.5 m wide on the aerial, is drawn as two
steps up to the flat inner roof; on that the large pale skylight roof over the centre of the old building and the two
skylight monitors behind the Monroe Street colonnade, where the aerial shows them.

Sources: Wikipedia (architects, dates, the grand staircase to the Ionic colonnade on Monroe Street); Wikimedia Commons
photographs of the Art Museum Drive entrance (14 columns over the ground storey and canopy), the Monroe Street side
(wing end and recessed colonnade), and 1930s postcards of the Monroe Street front; Esri World Imagery for the roof.
No heights are published: the cornice at 15.5 m above the Art Museum Drive pavement (ground storey about 5.5 m,
columns about 7.5 m, entablature and cresting about 2.5 m) is estimated from the photographs, scaled by the column
spacing and the 48 m width of the entrance front; the roof band, inner roof and skylights are estimates.

`along` runs east-south-east (bearing 123) down the length of the building, from the west wing to the 1933 east wing
next to Gehry's Center for the Visual Arts; `out` runs south-south-west, towards the brick Art Museum Drive and the
modern entrance (out = 27 to 37). Monroe Street and the grand staircase lie on the other side, at negative out, where
the two rear wings (along -78 to -40 and 77 to 116) reach out to -46 and the colonnade stands between them at -27.
"""
def draw(h):
    s = h.site(123, 41.65846, -83.55953)
    part = h.part
    # The outline as OpenStreetMap maps it (way of the museum building), [lon, lat].
    outline = [[
        [-83.560016, 41.659188], [-83.559636, 41.659002], [-83.559818, 41.65879], [-83.559518, 41.658647],
        [-83.559465, 41.658711], [-83.559349, 41.658662], [-83.558862, 41.658429], [-83.558913, 41.658363],
        [-83.558625, 41.658225], [-83.558445, 41.658435], [-83.558054, 41.658247], [-83.558232, 41.658038],
        [-83.558186, 41.658015], [-83.5584, 41.657766], [-83.558442, 41.657783], [-83.558533, 41.657682],
        [-83.559208, 41.658011], [-83.559278, 41.657938], [-83.559876, 41.658235], [-83.559814, 41.658303],
        [-83.560498, 41.658624], [-83.560106, 41.659117], [-83.560082, 41.659109], [-83.560016, 41.659188],
    ]]
    CORNICE = 15.5
    p = [[outline, 0, CORNICE, 0, '', None, 0]]

    # The inner roof, as rectangles in along/out set 5.5 m inside the walls; the copper band is the step between.
    inner = [(-72.5, 111.2, -13.4, 21.8),   # the long bar
             (-72.5, -45.8, -40.5, -13.4),  # west rear wing, towards Monroe Street
             (82.9, 110.4, -41.5, -13.4),   # east rear wing (1933)
             (-5.0, 43.0, -21.6, -13.4),    # behind the Monroe Street colonnade
             (-5.0, 43.7, 21.8, 31.5),      # behind the Art Museum Drive colonnade
             (111.2, 115.2, -13.8, 8.1)]    # the east end
    for a0, a1, o0, o1 in inner:
        g = 2.75
        p.append(part(s.box(a0 - g, a1 + g, o0 - g, o1 + g), CORNICE, 16.8))
        p.append(part(s.box(a0, a1, o0, o1), 16.8, 18.0))
    # The big skylight roof over the centre of the 1912 building, and the two monitors behind the Monroe colonnade.
    p.append(part(s.box(2, 26, 2, 20), 18.0, 21.0, 3.0, 'hipped'))
    p.append(part(s.box(7, 32, -16, -8), 18.0, 19.8, 1.8, 'gabled'))
    p.append(part(s.box(-9, 6, -16, -11), 18.0, 19.5, 1.5, 'gabled'))

    mark = ['...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '..#######..',
            '.#########.']
    # Seen from Monroe Street, looking south-west at the colonnade between the two rear wings.
    return {'o': outline, 'p': p, 'v': 213, 'g': mark}
