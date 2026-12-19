"""Seattle Art Museum, downtown: the Venturi building (Venturi, Scott Brown and Associates, 1991) on University Street
and the 2007 expansion (Brad Cloepfil, Allied Works) in the 16-storey west wing of the Washington Mutual Center, now
JPMorganChase Center, on the same block between First and Second Avenues.

The record's pin falls on the 2007 wing, near the entrance at 1300 First Avenue, where OpenStreetMap puts the museum
node. OpenStreetMap maps the block as one 22.9 m outline (way 166911086, King County GIS) with the tower's parts on top
(400341981, the west wing, 17 levels, 66.8 m; 400341982 and 5439501xx, the 42-storey tower). It does not map the Venturi
building as a building of its own. There is no file for it in tools/by_hand/mapped/.

Sources: the OpenStreetMap outline and parts, which agree closely with Bing aerial imagery (the curved south-west corner,
the roof garden on the west wing, the tower roof, the low roof along University Street). Photographs (Wikimedia
Commons): the Venturi building from First Avenue and University Street with Hammering Man (2006), the 2007 entrance at
First and Union, and the tower with its lower wing from the north-west and from 1201 Third Avenue. PCAD gives the
Venturi building six storeys and 150,000 sq ft, its long limestone facade with the incised name on University Street
and its main stair along the south side. SAH Archipedia puts it on less than half the block, along University Street
between First and Second Avenues. Wikipedia: the expansion is a 16-floor building; SAM holds the first four floors and
owns the next eight. The tower (182 m, 42 floors) is office space and is not drawn here.
Published: six storeys and 150,000 sq ft (Venturi building); 16 floors (wing); 22.9 m and 66.8 m are King County
heights carried in OpenStreetMap.
Estimated: the limestone wall at 20 m and the glazed top storey over it to 23.5 m, set back 1 m, from the photographs.
The Venturi building's depth from University Street (31.5 m, to out = 44.5) is where the tower's mapped parts begin;
its curved corner is a 25.5 m radius fitted to the mapped outline. The roof plant's plan is the imagery's; its 26.7 m is
the mapped part's height. The wing is drawn from the ground at its mapped 66.8 m, without the 1st Avenue facade's slots.

`along` runs up University Street (bearing 58.4), from the First Avenue facade (along = -13.9) to Second Avenue
(along = 57). `out` runs square to it, south-east: from Union Street (out = -24.5) to the University Street facade
(out = 75.9). Both are metres from the pin.
"""
import math


def draw(h):
    s = h.site(58.4)
    part = h.part

    def arc(a, o, r, deg0, deg1, n=12):
        return [(a + r * math.cos(math.radians(deg0 + (deg1 - deg0) * i / n)),
                 o + r * math.sin(math.radians(deg0 + (deg1 - deg0) * i / n))) for i in range(n + 1)]

    def venturi(inset):
        """The Venturi building's plan, its street faces moved in by `inset` metres."""
        a0, o1, a1 = -13.9 + inset, 75.9 - inset, 54.3 - inset
        return ([(a0, 44.5)] + arc(11.6, 50.4, 25.5 - inset, 180, 90)
                + [(a1, o1), (a1, 63.9), (57.0 - inset, 63.9), (57.0 - inset, 44.5)])

    wing = [(-13.9, 44.5), (-13.9, 1.3), (-10.1, 1.3), (-10.1, -24.5), (8.2, -24.5), (8.2, -19.9),
            (21.2, -19.9), (21.2, 44.5)]

    p = [
        # The Venturi building: the limestone walls, the incised name along University Street.
        part(s.ring(venturi(0)), 0, 20.0),
        # Its glazed top storey, a band of windows over the stone.
        part(s.ring(venturi(1.0)), 20.0, 23.5),
        # Plant on its roof at the Second Avenue end (OpenStreetMap part 543950133, 26.67 m; the imagery shows plant).
        part(s.box(21.2, 53.0, 45.5, 66.0), 23.5, 26.7),
        # The 2007 wing: SAM's galleries in the lower floors, a roof garden on top.
        part(s.ring(wing), 0, 66.8),
    ]
    # The wing and the Venturi building together, round from First Avenue at the join.
    o = [s.ring(wing + [(57.0, 44.5)] + venturi(0)[-2:0:-1])]
    g = ['##.........',
         '##.........',
         '##.........',
         '##.........',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '###########',
         '###########',
         '###.#######',
         '##...######']
    return {'o': o, 'p': p, 'v': 5, 'g': g}
