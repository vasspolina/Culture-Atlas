"""KODE, Bergen: Lysverket (KODE 4), Rasmus Meyers alle 9 (Fredrik Arnesen and Arthur Darre Kaarbo, completed 1938 as
the administration building of Bergen Lysverker; an art museum since 2003).

KODE is a foundation with four art museum buildings along Lille Lungegardsvann. The record's address and pin (Rasmus
Meyers alle 9) are Lysverket's, and the pin falls inside its footprint, so Lysverket is the building drawn. Bergen
kulturskole, built with it and joined to its east side, is a separate building in OpenStreetMap and is left out.

Sources. OpenStreetMap way 467500087 (name Lysverket, wikidata Q40918292) and its building parts: a straight range
about 92 m long and 16.5 m deep, a near-square pavilion about 18 by 17.5 m standing forward from it towards the lake,
and the round tower on the pavilion, about 11.8 m across. The rings here are OpenStreetMap's, unchanged. Wikimedia
Commons photographs: "Bergen Kunstmuseum - Lysverket" and "Lysverket Bergen tunliweb" (across the lake, from the
north-west), "Lysverket Bergen" (from the west end, along the alle) and "Bergen Kunstmuseum" (from Floyen, looking
south-west over the roofs). They show the range at four storeys under a set-back fifth on the west half, five storeys
flush on the courtyard side of the east half, the flat-topped pavilion carrying the museum's name, and behind its
front the banded drum with a flat overhanging cap, a ball and a mast. No heights are published: every height is an
estimate from storeys counted in the photographs (about 3.2 m each) and OpenStreetMap's tags (12 m outer, 14 m top
storey, 15 m pavilion, drum 14 to 22 m), raised a little where the photographs show the cornice and top storey higher.

`along` runs east-south-east with the range, from its west end towards the kulturskole; `out` runs
south-south-west, away from the lake. The range lies between out = -3 and out = 13.6, the pavilion between out = -20.4
and out = -2.9; the lake front faces north-north-east.
"""

# OpenStreetMap's rings, [lon, lat]: the top storey, the whole range, the pavilion, and the outline.
UPPER = [[5.32832, 60.389429], [5.328231, 60.389324], [5.329605, 60.389038], [5.329639, 60.389082],
         [5.329681, 60.389074], [5.329741, 60.389149], [5.329002, 60.3893], [5.328993, 60.389291],
         [5.32832, 60.389429]]
RANGE = [[5.328275, 60.389453], [5.328162, 60.389316], [5.329644, 60.389015], [5.329672, 60.389051],
       [5.329734, 60.38904], [5.32982, 60.389131], [5.329741, 60.389149], [5.329732, 60.389138],
       [5.328993, 60.389291], [5.329002, 60.3893], [5.328275, 60.389453]]
PAVILION = [[5.329107, 60.389454], [5.329411, 60.389393], [5.329273, 60.389249], [5.328985, 60.389309],
            [5.329107, 60.389454]]
GROUND = [[5.329672, 60.389051], [5.329734, 60.38904], [5.329768, 60.389082], [5.329773, 60.389087],
          [5.329782, 60.389085], [5.32982, 60.389131], [5.329762, 60.38914], [5.329738, 60.389145],
          [5.329741, 60.389149], [5.329282, 60.389243], [5.329286, 60.389249], [5.329292, 60.389248],
          [5.329411, 60.389393], [5.329107, 60.389454], [5.328987, 60.389309], [5.328275, 60.389453],
          [5.328162, 60.389316], [5.328947, 60.389157], [5.328945, 60.389153], [5.329111, 60.38912],
          [5.329114, 60.389123], [5.329644, 60.389015], [5.329672, 60.389051]]


def draw(h):
    s = h.site(112.3, 60.38929, 5.32894)
    part = h.part
    p = []
    # The range: the whole footprint to the cornice of the fourth storey, and the top storey on it (set back on the
    # west half and at the west end, flush on the courtyard side of the east half).
    p.append(part(RANGE, 0, 13.0))
    p.append(part(UPPER, 0, 16.0))
    # The pavilion towards the lake, flat-topped; a raised band along its front carries the museum's name.
    p.append(part(PAVILION, 0, 15.0))
    p.append(part(s.box(1.6, 19.6, -20.4, -18.6), 15.0, 15.8))
    # The round tower on the pavilion: the banded drum, its overhanging cap, the ball and the mast.
    a, o = 10.4, -11.8
    p.append(part(s.circle(a, o, 5.9), 15.0, 22.0))
    p.append(part(s.circle(a, o, 6.5), 22.0, 22.6))
    p.append(part(s.circle(a, o, 2.0, 16), 22.6, 23.0))
    p.append(part(s.circle(a, o, 0.8, 12), 23.0, 24.6, 1.6, 'dome'))
    p.append(part(s.circle(a, o, 0.12, 6), 24.6, 30.0))
    # Its mark: the lake front, the pavilion between the two wings and the drum with its cap and mast.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '...#####...',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from across Lille Lungegardsvann, looking south-south-west at the pavilion and tower.
    return {'o': [GROUND], 'p': p, 'v': 202, 'g': mark}
