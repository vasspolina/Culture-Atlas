"""Kunsthalle Wien, MuseumsQuartier, Vienna: the red-brick exhibition block by Ortner & Ortner (opened May 2001) built
on to the former Winterreithalle of the imperial Hofstallungen (Joseph Emanuel Fischer von Erlach's stables; the
riding hall's court front dated MDCCCL, Franz Joseph), between the Leopold Museum and mumok.

The record is the city's exhibition organisation, which has two venues: the MuseumsQuartier house, where the pin
stands, and the glass pavilion on Karlsplatz (not drawn; the pin is not there). German Wikipedia describes the
MuseumsQuartier house as a new brick building holding the two exhibition halls (1,647 m2 together), joined to the old
riding hall. OpenStreetMap maps both and gives both the Kunsthalle's Wikidata item (Q677548): the brick block
(way 277816743, named Kunsthalle Wien, height 18 m), on which the pin stands, and the riding hall in front of it
(way 8097576, TQW / Halle E+G, height 18 m, hipped roof 5 m), which is the building's face on the Haupthof and its
entrance. Both are drawn, the mapped outlines kept as rectangles (77 by 21 m; the hall 90 by 23 m with its 18 m
central portal projecting 6 m). The neighbouring drawings, leopold-museum.py and mumok.py, include neither, and
mumok.py leaves out the white plinth between the hall and mumok (way 417111018), so nothing is drawn twice.
From photographs (Wikimedia Commons, the court front from the mumok side, 2014): the long hall front of two tall window
storeys under a low grey metal hipped roof, the three-arched central portal with an attic and balustrade carrying the
inscription, and the brick block only just showing above the hall's roof behind. Published: the heights in
OpenStreetMap (18 m each). Estimated: the hall's eaves at 13 m, the portal at 15.5 m with its attic panel to 17 m,
the brick block's flat top at 18 m.
`along` runs along the common wall of hall and brick block from its north-west end south-east; `out` runs square to it,
south-west into the brick block; negative `out` is the riding hall and then the Haupthof.
"""


def draw(h):
    N = [16.3577822, 48.2033075]        # north-west end of the common wall (both mapped outlines share it)
    s = h.site(143.9, N[1], N[0])
    part = h.part
    block = s.box(0, 76.7, 0, 21.2)                 # the brick exhibition block (way 277816743)
    hall = s.box(-6.7, 83.0, -23.0, 0)              # the Winterreithalle (way 8097576)
    portal = s.box(29.1, 47.4, -29.3, -23.0)        # its central portal projecting on to the court
    p = [part(block, 0, 18.0),
         part(hall, 0, 18.0, 5.0, 'hipped'),
         part(portal, 0, 15.5),
         # the attic over the portal, with the inscription panel in its middle
         part(s.box(29.1, 47.4, -29.3, -24.5), 15.5, 16.4),
         part(s.box(34.5, 42.0, -29.3, -25.5), 15.5, 17.0)]
    outline = [s.ring([(-6.7, -23.0), (29.1, -23.0), (29.1, -29.3), (47.4, -29.3), (47.4, -23.0), (83.0, -23.0),
                       (83.0, 0), (76.7, 0), (76.7, 21.2), (0, 21.2), (0, 0), (-6.7, 0)])]
    # Its mark: the riding hall's court front, the attic over the portal and its three arches between the wings.
    mark = ['....###....',
            '...#####...',
            '###########',
            '#.#.#####.#',
            '###########',
            '#.#.#.#.#.#',
            '#.##.#.##.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Haupthof, looking south-west at the hall's court front, the brick block behind it.
    return {'o': outline, 'p': p, 'v': 234, 'g': mark}
