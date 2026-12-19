"""Royal Opera House Muscat, Shatti Al Qurum (WATG, architect of record; theatre design Theatre Projects; built
2007-11 by Carillion Alawi; opened 12 October 2011).

A palace of pale limestone on a strict grid, set back from Sultan Qaboos Street with its forecourt on the south-south-
east: a marble court with flower beds, onto which the building opens through a white ashlar entrance block of three
pointed arches between low arcades. Behind it the foyer rises in crenellated tiers to the auditorium, and behind that
the fly tower, the tallest block, with a row of pointed windows under its parapet; backstage and loading run on to the
north-north-west towards the highway.

Sources. OpenStreetMap: way 137570071, named for the opera house (Wikidata Q1332652). It maps the opera house and the
Opera Galleria, the shopping arcade to its west-south-west, as one outline; the opera house's part (east of the service
yard that cuts in from the north) is taken here as it is mapped, and the Galleria, which abuts it along its west side,
is left out. Esri World Imagery (zoom 19) for the blocks inside it: the fly tower's roof and the shadow it throws on
the lower backstage roof, the auditorium, the foyer, the portico. Wikimedia Commons photographs: "Opera house
Muscat.jpg" (from the forecourt, looking north-north-west: arcades, the entrance block, the foyer tiers, the fly tower),
"Royal Opera House Muscat - Outside View II.jpg" (the entrance block close to) and "03 Maskat Operna hisa (1).jpg"
(from the street to the south-east). Published: the fly tower, 32 m (the house's own facts, and press reports of
2009-10); built area over 25,000 m2. Estimated: every other height, from the photograph from the forecourt (people for
scale: the entrance block about 13 m); the blocks' extents inside the outline from the aerial view.

`along` runs east-north-east (bearing 61), with the forecourt front; `out` runs south-south-east, from the loading bay
at the back (out = -82) to the portico on the forecourt (out = 65). The pin (23.61425, 58.46856) is the origin and sits
on the auditorium.
"""


def draw(h):
    s = h.site(61)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    # Backstage and loading, at the back (north-north-west), lower than the fly tower: the fly tower's shadow falls
    # on their roof in the aerial view.
    block(-48.3, 42.8, -70.0, -36.0, 17.0)
    block(42.8, 48.9, -65.7, -37.8, 15.0)
    block(-14.9, 21.1, -81.5, -70.0, 13.0)

    # The fly tower, 32 m, the tallest block, its parapet a little higher at the back.
    block(-28.0, 10.0, -46.0, -22.0, 32.0)

    # The auditorium, between fly tower and foyer, with taller side blocks (stairs and galleries) to either hand.
    block(-26.0, 12.0, -22.0, 6.0, 25.0)
    block(-38.0, -26.0, -36.0, 20.0, 20.0)
    block(12.0, 22.0, -36.0, 20.0, 22.0)

    # The lower side wings, west and east, out to the mapped edges.
    block(-46.1, -38.0, -17.7, 7.0, 14.0)
    block(-44.2, -38.0, -36.0, -17.7, 14.0)
    block(-48.3, -44.2, -36.4, -33.2, 14.0)
    block(-31.0, -26.0, -33.0, -22.0, 14.0)
    block(22.0, 37.7, -36.0, 20.3, 16.0)
    block(37.7, 42.8, -37.8, -14.7, 16.0)
    block(35.4, 42.6, 20.3, 34.3, 12.0)

    # The foyer behind the entrance, in crenellated tiers, with the corner tower on its east (seen right of the
    # entrance from the forecourt) and a lower one on its west.
    block(-32.0, 22.0, 6.0, 40.0, 20.0)
    block(-38.0, -32.0, 20.0, 40.0, 14.0)
    block(22.0, 34.4, 20.3, 40.0, 14.0)
    block(22.0, 31.0, 30.0, 40.0, 22.0)
    block(-40.0, -32.0, 30.0, 38.0, 17.0)
    block(-40.2, -38.0, 7.0, 30.0, 10.0)

    # The forecourt front: a band of 12 m along the back of the arcades, the low arcades either side, the arcaded
    # projection on the west (where the Galleria's arcade meets it), and the white entrance block of three arches.
    block(-39.8, 34.4, 40.0, 48.5, 12.0)
    block(-33.6, -18.6, 48.5, 56.8, 8.5)
    block(-39.8, -33.6, 40.0, 56.5, 9.0)
    block(6.4, 33.3, 48.5, 56.0, 8.5)
    block(-52.0, -40.0, 18.8, 33.0, 9.0)
    block(-18.6, 6.4, 48.5, 64.5, 13.0)

    # The ground it covers: OpenStreetMap's outline, cut at the Galleria along the service yard (along -46).
    o = [s.ring([(-40.6, -70.6), (-40.7, -67.6), (-48.3, -67.8), (-48.4, -36.5), (-44.1, -36.4), (-44.2, -33.2),
                 (-31.0, -33.0), (-32.0, -19.6), (-45.9, -20.2), (-46.1, -17.7), (-46.1, 6.8), (-40.4, 6.8),
                 (-40.2, 19.0), (-51.4, 18.5), (-52.4, 32.5), (-39.3, 33.4), (-39.8, 48.0), (-40.2, 56.5),
                 (-33.8, 56.9), (-33.4, 48.3), (-18.5, 48.5), (-18.8, 64.0), (6.2, 64.7), (6.6, 49.2), (28.2, 50.7),
                 (28.1, 55.9), (33.3, 56.3), (34.4, 34.1), (40.9, 34.3), (42.6, 20.6), (35.4, 20.3), (37.7, -6.6),
                 (38.6, -14.7), (42.4, -14.7), (42.8, -37.8), (49.2, -37.7), (48.7, -65.7), (42.8, -65.7),
                 (43.0, -70.5), (21.0, -71.1), (21.2, -80.9), (-14.9, -81.8), (-15.6, -70.3)])]

    # Its mark: the view from the forecourt, the fly tower with its pointed windows above the foyer tiers, the
    # entrance block with its arch, the arcades either side.
    mark = ['...........',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '.#########.',
            '.#########.',
            '...#####...',
            '##.#####.##',
            '##.##.##.##',
            '#.##...##.#',
            '#.##...##.#']
    # Seen as from the forecourt: the camera looks north-north-west at the entrance front.
    return {'o': o, 'p': p, 'v': 331, 'g': mark}
