"""Skulpturenpark Waldfrieden, Wuppertal: the first exhibition hall (Mittlere Ausstellungshalle; Hoppe Architekten,
Wuppertal, opened with the park in 2008, on the site of the villa's former swimming pool).

The park has no one building: the record's pin stands in the woods between the halls. The building drawn is the one
nearest the pin (about 175 m to the north-west), the glass pavilion of 2008, a closed cube of steel-framed glass with a
flat roof. Sources: OpenStreetMap way 305213102 (outline, height 7 m), the de.wikipedia article on the park (architect,
date), steeldoc 02/09 as quoted on bouwenmetstaal.nl (steel and glass, gross floor area 275 m2), and the Commons photographs
"Wuppertal Skulpturenpark Waldfrieden 2017 003.jpg" and "Skulpturenpark Waldfrieden Wuppertal Ausstellungshalle 01.jpg"
(three tiers of panes, no plinth or overhang). The mapped outline, 21.3 by 13.2 m (281 m2), fits the published area and
is kept. Published: area, height 7 m (OSM tag). Estimated: the roof edge (0.4 m) and the low concrete sill.
`along` runs with the long south-west face, from its north-west corner to its south-east one; `out` runs south-west, so the hall
lies from out = -13.2 to 0.
"""


def draw(h):
    s = h.site(136.3, 51.2524034, 7.1682878)       # the hall's west corner, as mapped
    part = h.part
    L, W = 21.3, 13.2
    p = []
    # A low concrete sill under the glass, the glass cube of three tiers of panes, and the dark roof edge.
    p.append(part(s.box(0, L, -W, 0), 0, 0.3))
    p.append(part(s.box(0, L, -W, 0), 0.3, 6.6))
    p.append(part(s.box(0, L, -W, 0), 6.6, 7.0))
    o = s.box(0, L, -W, 0)
    mark = ['...........',
            '###########',
            '#..#..#..##',
            '#..#..#..##',
            '###########',
            '#..#..#..##',
            '#..#..#..##',
            '###########',
            '#..#..#..##',
            '#..#..#..##',
            '###########']
    # Seen across the lawn from the south-west, at the long glass face.
    return {'o': [o], 'p': p, 'v': 46, 'g': mark}
