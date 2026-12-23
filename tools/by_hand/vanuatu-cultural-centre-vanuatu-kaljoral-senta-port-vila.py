"""Vanuatu Cultural Centre (Vanuatu Kaljoral Senta), Rue d'Artois, Port Vila: the National Museum and, beside it, the
twin hall of the National Library, archives and offices. Purpose-built and opened in 1995, the form taken from the
meeting houses (nakamal) of the northern islands: each hall is one long A-frame whose roof runs almost to the ground,
on a low stone base, with glazing along the slopes of the gable ends. The museum's entrance is a round thatched hut
set against its south gable.

Sources: Wikipedia (National Museum of Vanuatu: the building 45 by 20 m, design from the northern islands);
OpenStreetMap ways 1347181280 (the museum, with the node "Musee National de Vanuatu" inside it) and 319784753 (the
library and archives hall, with the node "Archives Nationales et Bibliotheque Nationale de Vanuatu" inside it); Esri
World Imagery, which shows two long pitched roofs side by side with their ridges running north and south, as mapped;
Wikimedia Commons photographs "PortVilaNationalMuseum.jpg", "National Cultural Centre, Vanuatu.jpg", "Entree du Musee
National du Vanuatu - Centre Culturel du Vanuatu.png" (the entrance hut under the gable), "Port Vila (16)" (the
glazed slope) and "Port Vila (20)" (inside: the glazed gable end of the long hall).

Published: the plan, 45 by 20 m (the library hall's mapped outline is exactly that; the museum's mapped outline is
26 by 52 m, the eaves included). Estimated from the photographs: the museum's ridge at 15 m, about twice the top of
the entrance hut, the library hall's at 12.5 m (it is narrower), the stone base 1.2 m; the hut about 9 m across with
its wall 2.6 m high and its cone to 8.5 m, its centre 1 m inside the gable line, so it stands 3.5 m out from it. The small west porch OpenStreetMap maps
on the museum and the little gablets on the library hall's roof are left out. Which gable carries the hut was read
from the aerial view (the north gable stands clear on grass, the south one faces the drive under trees).

`along` runs north-north-east (bearing 2.5), with the ridges; `out` runs east. Corners are taken from the mapped
outlines. The pin stands on the museum.
"""

MUSEUM = [[168.317301, -17.745003], [168.3175398, -17.7450129], [168.3175186, -17.7454769], [168.3172725, -17.7454667]]
LIBRARY = [[168.3175966, -17.745057], [168.3177777, -17.7450601], [168.3177699, -17.7454664], [168.3175818, -17.7454631]]


def draw(h):
    s = h.site(2.5)
    parts = []
    outline = []

    def hall(corners, ridge, base=1.2):
        pts = [s.of(c) for c in corners]
        a0, a1 = min(p[0] for p in pts), max(p[0] for p in pts)
        o0, o1 = min(p[1] for p in pts), max(p[1] for p in pts)
        ring = s.box(a0, a1, o0, o1)
        outline.append(ring)
        parts.append(h.part(ring, 0, ridge, ridge - base, 'gabled'))
        return a0, (o0 + o1) / 2

    south, mid = hall(MUSEUM, 15.0)
    hall(LIBRARY, 12.5)

    # the entrance hut against the museum's south gable
    ca = south + 1.0
    parts.append(h.part(s.circle(ca, mid, 4.5, 24), 0, 2.6))
    parts.append(h.part(s.circle(ca, mid, 5.6, 24), 2.4, 8.5, 6.1, 'cone'))
    outline.append(s.circle(ca, mid, 4.5, 24))

    g = [
        '.....#.....',
        '....###....',
        '....#.#....',
        '...#...#...',
        '...#.#.#...',
        '..#.###.#..',
        '..#######..',
        '.#########.',
        '.#.#####.#.',
        '#..#...#..#',
        '...#...#...',
    ]
    return {'o': outline, 'p': parts, 'v': 2.5, 'g': g}
