"""Royal Danish Theatre, Old Stage (Gamle Scene), Kongens Nytorv, Copenhagen (Vilhelm Dahlerup with Ove Petersen,
1872 to 1874; the stage-side production house by Eva and Nils Koppel, 1983 to 1986, replaced the old middle and
magazine buildings).

OpenStreetMap outlines the theatre and Koppel's production house as one building (way 25466133, "Det Kongelige
Teater", wikidata Q607681) with no heights; the outline is right and is kept (copied here as [lon, lat]): the front
block to Kongens Nytorv, the long sides with their middle projections, and the wider block at the back. Stærekassen
(1931), joined on the east side, is a separate building and is left out. Sources: Danish Wikipedia (dates, 1983 to
1986 rebuilding); the theatre's technical sheet for the Old Stage (stage 26.3 m wide wall to wall, 21.2 m deep, flying
height 22 m); photographs on Wikimedia Commons: "Royal Danish Theatre (North Face - 01)" and "Royal Danish Theatre -
roof" (the front with its loggia, attic and Pegasus group), "Det Kongelige Teater set fra Magasin" and "Royal Danish
Theatre (West Face - 01)" (the long west side on Holmens Kanal, the drum behind it, Koppel's block at the end),
"Royal Danish Theatre seen from Rundetaarn" (the oval drum and its flat-topped metal roof from above), and
"Stærekassen and Royal Danish Theatre" (the front and drum from the square).
No heights are published. All heights are estimates scaled from the photographs against the mapped plan: the body to
its balustrade 18 m, the front block's attic 22.5 m with the Pegasus group to 26.5 m, the side projections' attics
21.5 m, the oval drum 26 m, its curved roof to a flat top at 33.5 m, Koppel's block 19 m under a low curved roof to
23 m. The drum's plan (about 42 by 29 m, over both auditorium and stage) is read from the side and front views.
`along` runs north-north-west, the building's axis, from the back towards the front on Kongens Nytorv; `out` runs
east-north-east, across it, to the Stærekassen side. The front stands at along = 75, the drum's middle at along = 30.
"""
import math

# The theatre of 1874, as mapped (the back edge closes across from the west recess to the east side).
OLD = [
    (12.5868296, 55.6789759), (12.5867810, 55.6790684), (12.5866458, 55.6792847), (12.5866308, 55.6793148),
    (12.5866538, 55.6793191), (12.5865661, 55.6794716), (12.5865415, 55.6794679), (12.5864216, 55.6796706),
    (12.5863070, 55.6796495), (12.5862717, 55.6797127), (12.5858605, 55.6796378), (12.5858991, 55.6795721),
    (12.5857689, 55.6795510), (12.5858851, 55.6793419), (12.5858598, 55.6793362), (12.5859419, 55.6791839),
    (12.5859709, 55.6791881), (12.5860954, 55.6789761), (12.5861638, 55.6789886), (12.5862392, 55.6788584),
]
# Koppel's production house behind it, as mapped.
BACK = [
    (12.5868296, 55.6789759), (12.5862392, 55.6788584), (12.5860796, 55.6788307), (12.5862419, 55.6784111),
    (12.5867374, 55.6784758), (12.5871406, 55.6785593), (12.5868876, 55.6789529),
]
# The whole outline, as mapped.
OUTLINE = [
    (12.5867810, 55.6790684), (12.5868296, 55.6789759), (12.5868876, 55.6789529), (12.5871406, 55.6785593),
    (12.5867374, 55.6784758), (12.5862419, 55.6784111), (12.5860796, 55.6788307), (12.5862392, 55.6788584),
    (12.5861638, 55.6789886), (12.5860954, 55.6789761), (12.5859709, 55.6791881), (12.5859419, 55.6791839),
    (12.5858598, 55.6793362), (12.5858851, 55.6793419), (12.5857689, 55.6795510), (12.5858991, 55.6795721),
    (12.5858605, 55.6796378), (12.5862717, 55.6797127), (12.5863070, 55.6796495), (12.5864216, 55.6796706),
    (12.5865415, 55.6794679), (12.5865661, 55.6794716), (12.5866538, 55.6793191), (12.5866308, 55.6793148),
    (12.5866458, 55.6792847),
]


def draw(h):
    s = h.site(342)
    part = h.part
    def lonlat(ring):
        return [[x, y] for x, y in ring] + [[ring[0][0], ring[0][1]]]
    def oval(a, o, ra, ro, n=40):
        return s.ring([(a + ra * math.cos(2 * math.pi * i / n), o + ro * math.sin(2 * math.pi * i / n)) for i in range(n)])
    p = []
    # The body of 1874 to its balustrade: the side wings round the drum, the foyer behind the front, the back end.
    p.append(part(lonlat(OLD), 0, 18.0))
    # The front block on Kongens Nytorv, with the loggia, to its attic; the Pegasus group on top, in the middle.
    p.append(part(s.box(68.0, 75.3, -13.0, 14.0), 0, 22.5))
    p.append(part(s.box(71.0, 74.0, -2.0, 3.0), 22.5, 26.5))
    # The middle projections of the two long sides, raised in an attic.
    p.append(part(s.box(25.8, 43.6, -23.7, -15.0), 0, 21.5))
    p.append(part(s.box(26.3, 44.1, 15.5, 23.3), 0, 21.5))
    # The oval drum over the auditorium and the stage, with its round windows under the cornice.
    A, O, RA, RO = 30.0, 0.5, 21.0, 14.5
    p.append(part(oval(A, O, RA, RO), 0, 26.0))
    # Its curved metal roof, in steps, to the flat top.
    prev = 26.0
    for i in range(1, 7):
        c = 0.85 * i / 6
        f = math.sqrt(1 - c * c)
        top = round(26.0 + 7.5 * i / 6, 2)
        p.append(part(oval(A, O, RA * f, RO * f), prev, top))
        prev = top
    # Koppel's production house at the back, under a low curved roof.
    p.append(part(lonlat(BACK), 0, 19.0))
    p.append(part(s.box(-60.0, -18.0, -26.0, 22.0), 19.0, 23.0, 4.0, 'round'))
    # Its mark: the front with the loggia and the attic, the Pegasus group, the drum and roof behind.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.##.#.##.#',
            '###########']
    # Seen from Kongens Nytorv, looking south-south-east at the front and the west side.
    return {'o': [lonlat(OUTLINE)], 'p': p, 'v': 150, 'g': mark}
