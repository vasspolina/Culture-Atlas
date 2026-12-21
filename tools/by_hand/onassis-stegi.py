"""Onassis Stegi (formerly the Onassis Cultural Centre), Syngrou Avenue 107-109, Athens (Architecture-Studio with AETER,
2004-2010, opened 7 December 2010).

The record is the Onassis Foundation's cultural programme, which has its own building: the one OpenStreetMap names
"Στέγη Iδρύματος Ωνάση" (way 233898764, wikidata Q109297692), on which the pin stands. Sources: that outline (a
rectangle of 31 by 68 m, its short side on the service road of Syngrou Avenue), the Wikipedia article (18,000 m²),
travel and architect pages (seven storeys above ground, a volume of Thassos marble bands raised over a glass base), and
greeka.com's dusk photograph of the corner on the avenue: a plain box wrapped in horizontal marble slats, a flat top
with a thin rail along its edges and a low dark band of plant on the roof towards the back. Published: the storey count
and the 28 by 66 m plan in a Structurae listing (seen only as a search excerpt), which agrees with the outline. Estimated:
the height (27 m, the same listing, and seven storeys of about 3.8 m), the glass base (one storey, 4.5 m, set back
1.2 m under the marble), and the roof plant (2.5 m, over the back third). `along` runs from Syngrou Avenue (along =
-34, the north-west face) back along Galaxia Street to the south-east; `out` runs to the south-west.
"""


def draw(h):
    ring = [[23.7188453, 37.9580763], [23.7190977, 37.9582733], [23.7196365, 37.9578437], [23.7193817, 37.9576322],
            [23.7188453, 37.9580763]]
    s = h.site(135, 37.9579543, 23.7192403)
    part = h.part
    pts = [s.of(p) for p in ring[:-1]]
    a0, a1 = min(a for a, o in pts), max(a for a, o in pts)
    o0, o1 = min(o for a, o in pts), max(o for a, o in pts)
    a0, a1, o0, o1 = round(a0, 1), round(a1, 1), round(o0, 1), round(o1, 1)
    p = []
    # The glass base, set back under the marble box.
    p.append(part(s.box(a0 + 1.2, a1 - 1.2, o0 + 1.2, o1 - 1.2), 0, 4.5))
    # The marble box: six storeys of slats over the base, to 27 m, on the mapped outline.
    p.append(part([q[:] for q in ring], 4.5, 27.0))
    # The roof plant: a low dark band over the back of the roof, kept inside the parapet.
    p.append(part(s.box(a1 - 24, a1 - 2, o0 + 3, o1 - 3), 27.0, 29.5))
    g = ['###########',
         '#.........#',
         '###########',
         '#.........#',
         '###########',
         '#.........#',
         '###########',
         '#.........#',
         '###########',
         '..#######..',
         '..#.....#..']
    return {'o': [ring], 'p': p, 'v': 135, 'g': g}
