"""Grand Palais, Paris (Henri Deglane, Albert Louvet, Albert Thomas, coordinated by Charles Girault, 1897 to 1900).

OpenStreetMap outlines the building well (way 56185523, "Grand Palais", the cross of the nave and the paddock with
the colonnade on the avenue Winston-Churchill; the Palais d'Antin, now the Palais de la Decouverte, is a separate way
and is left out here) and maps its parts as flat blocks with a barrel over each arm and an oversized dome. Here the
outline and the masonry rings are kept (20 m outer ranges, 25 m inner ranges, the colonnade, the portico), and the
glass roof is drawn from the published figures in the French and English Wikipedia articles: the nave about 200 m long
and 50 m wide, 100 m from the main entrance to the back wall of the paddock, 35 m under the framework, 45 m under the
cupola and 60 m to the top of the campanile. Photographs used: the view from the Eiffel Tower ("France-000296 -
Paris' Grand Palais (14525102530).jpg"), the panorama of the east front ("PanoramiqueGrandPalais-3600.jpg") and the
view from the Pont Alexandre III, all on Wikimedia Commons. Estimated from them: the vaults' eaves at 25 m and crowns
at 40 m, the nave's rounded ends, the cupola 42 m across rising from 36 m to 47 m, the lantern's stages, the portico
at 27 m with its two pylons at 32 m and their statues, and the corner quadrigas at about 32 m.
`along` runs north up the avenue Winston-Churchill, from the Seine end towards the Champs-Elysees; `out` runs east,
from the paddock to the main entrance. The origin is the middle of the crossing, under the cupola; the colonnade
stands at out = 40 to 51, the portico to out = 58.
"""


def draw(h):
    s = h.site(4.4, 48.86617, 2.312536)
    part = h.part
    m = h.mapped['p']
    p = []
    # The masonry, as mapped: the outer ranges, the inner ranges round the nave, the colonnade and the portico.
    p.append(part(m[2][0][0], 0, 20.0))
    p.append(part(m[7][0][0], 0, 25.0))
    p.append(part(m[1][0][0], 0, 20.0))
    p.append(part(m[0][0][0], 0, 27.0))
    # The portico's two pylons and the statue groups on them.
    for a0, a1 in ((17.5, 32.5), (-32.5, -17.5)):
        p.append(part(s.box(a0, a1, 40, 56), 27.0, 32.0))
        c = (a0 + a1) / 2
        p.append(part(s.box(c - 2, c + 2, 47, 51), 32.0, 40.0))
    # The corner pavilions on the avenue, each carrying a quadriga.
    for a0, a1 in ((95, 108), (-110, -97)):
        p.append(part(s.box(a0, a1, 41, 50), 20.0, 25.0))
        c = (a0 + a1) / 2
        p.append(part(s.box(c - 2.5, c + 2.5, 43, 48), 25.0, 32.0))
    # The nave: a glass barrel 44 m wide, its eaves at 25 m and crown at 40 m, with a rounded end at north and south.
    p.append(part(s.box(-78, 78, -22, 22), 24.0, 40.0, 15.0, 'round'))
    for a in (78, -78):
        p.append(part(s.circle(a, 0, 22), 24.0, 40.0, 15.0, 'dome'))
    # The paddock: the cross barrel, from its arched end above the portico back to a rounded end, 100 m from the door.
    p.append(part(s.ring([(-22, -28), (22, -28), (22, 40), (-22, 40)]), 24.0, 40.0, 15.0, 'round'))
    p.append(part(s.circle(0, -28, 22), 24.0, 40.0, 15.0, 'dome'))
    # The cupola over the crossing: a low ring, the glass calotte to 47 m, and the campanile to 60 m.
    p.append(part(s.circle(0, 0, 21), 36.0, 39.0))
    p.append(part(s.circle(0, 0, 21), 39.0, 47.0, 8.0, 'dome'))
    p.append(part(s.circle(0, 0, 7, 24), 47.0, 49.0))
    p.append(part(s.circle(0, 0, 4.5, 24), 49.0, 53.5))
    p.append(part(s.circle(0, 0, 4.5, 24), 53.5, 56.5, 3.0, 'onion'))
    p.append(part(s.circle(0, 0, 1.4, 12), 56.5, 60.0, 3.5, 'cone'))
    # Its mark: the east front, the campanile over the arched glass end of the paddock, the quadrigas at the corners.
    mark = ['.....#.....',
            '...#####...',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the avenue Winston-Churchill: the camera looks west at the colonnade and the portico.
    return {'o': h.mapped['o'], 'p': p, 'v': 274, 'g': mark}
