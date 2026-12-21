"""Colección de Arte Amalia Lacroze de Fortabat, Olga Cossettini 141, Puerto Madero (Rafael Viñoly, 2002 to 2008).

From the Rafael Viñoly Architects project sheet (April 2016: a night view across Dique 4, the promenade view from the
south, the view across the dock, the north end and the architect's section sketch) and the Wikipedia article. A long
two-storey building beside the northeast end of Dique 4: a stone-clad ground floor with a canopy cantilevered over the
dockside promenade, and above it the arced glazed vault of the main gallery, with 12 operable aluminium louvers, rising
from the water side to a flat concrete spine on the street (east) side. Published: two storeys, 6,920 m2 gross, 12
louvers, the gallery about 90 m long. Estimated from the photographs (people for scale): the ground floor 7 m, the top
of the vault and spine 19 m, the ribs that run past the spine 20 m, the canopy 5 m deep. The footprint is OpenStreetMap's
way 53638821 (about 16 by 90 m), which matches the photographs; the pin stands in its middle. `along` runs north up
the dock edge; `out` runs east, away from the water; the dock face is at out = -8, the spine at out = 4 to 8.
"""
import math


def draw(h):
    s = h.site(355.0)
    part = h.part
    a0, a1 = -45.0, 45.0
    p = []
    # The ground floor: the stone base, and the canopy over the promenade on the dock side.
    p.append(part(s.box(a0, a1, -8, 8), 0, 7.0))
    p.append(part(s.box(a0 + 4, a1 - 4, -13, -8), 6.3, 7.0))
    # The vault: a quarter circle from the dock-side eave at 7 m to the spine at 19 m, as steps.
    r, n = 12.0, 10
    for i in range(n):
        o = -8 + r * i / n
        z = 7.0 + math.sqrt(max(0.0, r * r - (r - r * (i + 1) / n) ** 2))
        p.append(part(s.box(a0, a1, o, 8), 7.0, round(z, 2)))
    # The spine and the rib ends that run on past it.
    p.append(part(s.box(a0, a1, 4, 8), 7.0, 19.0))
    p.append(part(s.box(a0 - 1.5, a1 + 1.5, 1, 9.5), 19.0, 20.0))
    # The ground it covers, as OpenStreetMap outlines it.
    o = [[-58.365125, -34.599148],[-58.36503, -34.59995], [-58.364859, -34.599941],
         [-58.364943, -34.599135], [-58.365125, -34.599148]]
    # Its mark: the end of the building, the arced vault over the base and canopy.
    mark = ['......#####',
            '....#######',
            '...########',
            '..#########',
            '..#########',
            '.##########',
            '###########',
            '.##########',
            '.##########']
    # Seen from across the dock to the southwest: the glazed vault and its south end.
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
