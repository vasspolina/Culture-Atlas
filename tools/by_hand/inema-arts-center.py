"""Inema Arts Center, KG 563 St, Kacyiru, Kigali (artist-run centre founded 2012 by the painters Innocent Nkurunziza
and Emmanuel Nkuranga in an existing house; architect and date of the house not recorded).

The centre is a two-storey brick house on a slope. Its walls are painted in a patchwork of coloured rectangles. Its
known side is the south-west gable end, which faces the path down from KG 563 Street: a broad gable two storeys high
with a stone-faced panel at its left corner (a portrait of President Kagame hangs there), and a lower lean-to stepping
down to its right. The north-west side is bare red brick, two storeys under one long eave; the ground falls away
beyond it.

Where it stands: OpenStreetMap maps the building as way 275880667, named Inema Arts Center (wikidata Q107365835). The
record's pin is 2 m from the middle of that outline, so the pin is on the building. Wikipedia's coordinate
(-1.94346, 30.09080) is rounded to whole seconds and falls about 90 m north. The outline (329 m2, square corners,
set at 34 / 124 degrees) agrees with the Esri aerial view, which shows a grey metal roof on that plot between the
white Golf View Rise office block to the north-west and a large red-roofed building to the south-east. It is used as
mapped.

Sources: one photograph, Wikimedia Commons "Inema Art Center.jpg" (Jim Joel, 16 June 2019, GPS -1.944353, 30.090653,
taken from the path west-south-west of the building, looking at the south-west gable and along the north-west wall);
the Esri World Imagery tiles at zoom 19 (too coarse to show the ridges); the centre's own photographs (inemaartcenter.com),
which show the painted walls and the garden but nothing of the massing. No dimensions are published. Measured from the
mapped outline: 13.6 m across the south-west end, 21.7 m deep overall. Estimated from the photograph, taking a storey
as 3 m: eaves 5.8 m, the main ridge 8.3 m, the lean-to 4.3 m falling to 3.7 m, the main gable about 9.5 m wide with the
lean-to taking the rest of the south-west end. Not seen in any picture and guessed: the back block to the north-east
(two storeys, hipped, 5.6 m to the eaves) and the low south-east strip (3.6 m, flat).

`along` runs north-east from the west corner of the outline, up the north-west wall; `out` runs south-east from that
wall. The south-west gable end is along = 0.
"""


def draw(h):
    # The west corner of the outline as OpenStreetMap maps it (way 275880667).
    s = h.site(34, -1.9443028, 30.0907134)
    part = h.part
    corners = [[30.0907134, -1.9443028], [30.0908147, -1.944371], [30.0908436, -1.9443281], [30.090887, -1.9443573],
               [30.090947, -1.9442682], [30.0909197, -1.9442499], [30.0909395, -1.9442205], [30.0908626, -1.9441688],
               [30.0908231, -1.9442274], [30.0907825, -1.9442002]]
    ring = corners + [corners[0]]
    p = []
    # The main house: two storeys under one gable, its ridge running north-east, its gable end the painted south-west front.
    p.append(part(s.box(0, 13.8, 0, 9.5), 0, 8.3, 2.5, 'gabled'))
    # The stone-faced panel at the left corner of the front, rising a little in front of the roof slope.
    p.append(part(s.box(-0.3, 0.3, 0, 3.4), 0, 7.0))
    # The lean-to on the south-east side of the front, stepping down away from the gable.
    p.append(part(s.box(0, 13.8, 9.5, 11.6), 0, 4.3))
    p.append(part(s.box(0, 13.8, 11.6, 13.6), 0, 3.7))
    # The back block to the north-east (not seen; a guess at two storeys under a hipped roof).
    p.append(part(s.box(13.8, 21.7, 5.4, 15.7), 0, 7.4, 1.8, 'hipped'))
    # The low strip along the south-east side (not seen; one storey, flat).
    p.append(part(s.box(5.8, 17.7, 13.6, 19.4), 0, 3.6))
    p.append(part(s.box(17.7, 21.7, 15.7, 17.7), 0, 3.6))
    # Its mark: the patchwork gable with the stone panel at its left corner and the lean-to stepping down at its right.
    mark = ['...........',
            '.....#.....',
            '....#.#....',
            '##.#.#.#...',
            '####.#.##..',
            '###.#.#.#..',
            '####.#.####',
            '###.#.#.#.#',
            '####.#.#.##',
            '###.#.#.#.#',
            '###########']
    # Looking east-north-east up the path at the south-west gable, the brick north-west wall to the left.
    return {'o': [ring], 'p': p, 'v': 60, 'g': mark}
