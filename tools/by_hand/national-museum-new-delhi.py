"""National Museum, New Delhi (G. B. Deolalikar; foundation stone 1955, first phase opened 1960, second phase 1989).

Planned as an octagon whose galleries radiate from a circular garden court; about three quarters of it is built. The
building is known from Janpath, on the west: a three-storey entrance block with a porch on columns and, behind it, a
low drum under a shallow dome. OpenStreetMap maps the built part well (relation 17080654, way 44186070: the outer ring
with its chamfered north corners, the round court 26 m across and the three light wells) but gives no height, so it
would stand as a slab without its dome. Here that outline is kept as it is and stands to the parapet; the entrance
block, porch, drum and dome are added where the photographs show them. The Old ASI block to the south, which
OpenStreetMap puts in the same relation, is a separate building and is left out.

Sources: the museum's Wikipedia article (architect, dates, three floors, the octagonal plan around a court); the view
from Janpath on Wikimedia Commons (India_national_museum_01.jpg), which shows the entrance block, the taller block on
its south side, the porch and the drum with its dome; Esri World Imagery, which shows the dome, 16 to 17 m across,
standing just behind the main entrance (OpenStreetMap's entrance=main node). No height is published: the parapet at
17 m (three tall storeys), the taller block at 19.5 m, the drum to 25 m and the dome's crown at 29 m are estimated from
the photograph, scaled by its doors and windows. The plan dimensions are OpenStreetMap's.

`along` runs north up Janpath along the west front (bearing 2); `out` runs east, into the building. The origin is the
corner of the west front by the main entrance (OpenStreetMap node at 28.6118406, 77.2186879); the entrance block's
face is out = 0, from along = -15 to along = 11.
"""

OUTER = [[77.2187027, 28.6115305], [77.2188797, 28.6115266], [77.2188918, 28.6117099], [77.2189388, 28.6117087],
         [77.2189423, 28.6117370], [77.2191131, 28.6117276], [77.2191989, 28.6116369], [77.2192499, 28.6116193],
         [77.2192445, 28.6115851], [77.2194336, 28.6115769], [77.2195289, 28.6116428], [77.2195221, 28.6115027],
         [77.2199044, 28.6114850], [77.2199352, 28.6120561], [77.2196764, 28.6123162], [77.2190393, 28.6123469],
         [77.2187359, 28.6121114], [77.2187261, 28.6119423], [77.2186914, 28.6119438], [77.2186879, 28.6118406],
         [77.2186833, 28.6117056], [77.2187083, 28.6117048], [77.2187027, 28.6115305]]
COURT = [[77.2193370, 28.6119168], [77.2193021, 28.6119133], [77.2192694, 28.6119019], [77.2192411, 28.6118835],
         [77.2192193, 28.6118592], [77.2192053, 28.6118309], [77.2192002, 28.6118003], [77.2192043, 28.6117696],
         [77.2192172, 28.6117409], [77.2192382, 28.6117161], [77.2192658, 28.6116970], [77.2192981, 28.6116847],
         [77.2193329, 28.6116802], [77.2193679, 28.6116838], [77.2194006, 28.6116951], [77.2194288, 28.6117136],
         [77.2194507, 28.6117378], [77.2194646, 28.6117661], [77.2194698, 28.6117967], [77.2194657, 28.6118274],
         [77.2194527, 28.6118561], [77.2194317, 28.6118809], [77.2194042, 28.6119001], [77.2193719, 28.6119123],
         [77.2193370, 28.6119168]]
WELLS = [
    [[77.2189075, 28.6120655], [77.2189057, 28.6119327], [77.2189513, 28.6119322], [77.2189491, 28.6118946],
     [77.2191252, 28.6118879], [77.2189075, 28.6120655]],
    [[77.2190662, 28.6121903], [77.2192687, 28.6121820], [77.2192606, 28.6119925], [77.2190662, 28.6121903]],
    [[77.2194483, 28.6121726], [77.2194390, 28.6120067], [77.2194712, 28.6120043], [77.2195195, 28.6119513],
     [77.2195436, 28.6119689], [77.2195463, 28.6120729], [77.2196660, 28.6120710], [77.2196680, 28.6121632],
     [77.2194483, 28.6121726]],
]


def draw(h):
    s = h.site(2, 28.6118406, 77.2186879)
    part = h.part
    outline = [OUTER, COURT] + WELLS
    # The whole built octagon, galleries and court ring, to the parapet.
    p = [[outline, 0, 17.0, 0, '', None, 0]]
    # The taller block on the south side of the entrance block, where the entrance block meets the south range.
    p.append(part(s.box(-15.1, -9.0, 0, 12.0), 0, 19.5))
    # The drum behind the entrance: a wider stepped base, the drum with its small windows, its cornice, the dome.
    p.append(part(s.circle(0, 15.0, 10.0, 32), 17.0, 20.0))
    p.append(part(s.circle(0, 15.0, 8.4, 32), 20.0, 24.5))
    p.append(part(s.circle(0, 15.0, 8.9, 32), 24.5, 25.2))
    p.append(part(s.circle(0, 15.0, 8.4, 32), 25.2, 29.0, 3.8, 'dome'))
    # The porch: a flat canopy on columns, in front of the main door.
    p.append(part(s.box(-6.5, 5.5, -4.8, 0), 5.6, 6.4))
    for a in (-5.6, -2.0, 1.4, 4.6):
        p.append(part(s.circle(a, -4.0, 0.4, 10), 0, 5.6))
    # Its mark: the drum and dome over the entrance block, the porch on its columns.
    mark = ['...#####...',
            '..#######..',
            '..#.#.#.#..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.....#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Janpath, looking a little north of east from the south-west, as in the photograph, at the entrance and dome.
    return {'o': outline, 'p': p, 'v': 80, 'g': mark}
