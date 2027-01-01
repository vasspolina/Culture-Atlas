"""Ethnographic Museum, Huye (the former National Museum of Rwanda, opened 1989, a gift of Belgium): one storey of
brick in stepped blocks round a paved forecourt, under rows of steep dark gable roofs set side by side, every gable
end showing on the front.

The outline is OpenStreetMap's (way 237255640, named for the museum), which an Esri aerial picture confirms, with
the roof ridges running from front to back and a flat concrete roof at the north-west. Photographs of the south front
across the forecourt (image search: Alamy and Africa Image Library, captioned with the museum; the wall reads
"Ethnographic Museum") show the gables. No height is published: the entrance door under its gable gives the eaves at
about 3.5 m and the ridges at about 6.5 m. The bays are drawn about 6 m wide, as the stripes of the aerial picture
and the six gables of the east front suggest; their exact number is an estimate. The back was seen only from above.
`along` runs east with the front (82.4 degrees), `out` runs south, to the forecourt.
"""


def draw(h):
    s = h.site(82.4, -2.58872, 29.74524)
    part = h.part
    p = []

    def bays(a0, a1, o0, o1):
        n = max(1, round((a1 - a0) / 6))
        w = (a1 - a0) / n
        for k in range(n):
            p.append(part(s.box(a0 + k * w, a0 + (k + 1) * w, o0, o1), 0, 6.5, 3, 'gabled'))

    bays(-57.8, -31.5, -10, 12.3)         # the west block
    bays(-31.5, -19.4, -10, 16.5)
    bays(-20.5, 2.8, -18.5, 19.7)         # the middle block, furthest forward
    bays(2.8, 6.1, -10.9, 13.9)
    bays(6.1, 30.5, -10.9, 18.2)
    bays(30.5, 39.2, -10.9, 1)
    bays(30.5, 56.9, 6.4, 24.3)           # the east block
    bays(30.5, 35.4, 1, 6.4)
    # The flat concrete roof at the north-west.
    p.append(part(s.box(-41.4, -25.8, -24.8, -10), 0, 3.5))
    mark = ['...........',
            '.#..#..#..#',
            '###########',
            '###########',
            '###########',
            '#.##.##.##.',
            '###########']
    o = [s.ring([(-57.8, 12.3), (-31.5, 12.3), (-31.5, 16.5), (-19.4, 16.5), (-19.4, 19.7), (2.6, 19.7), (2.6, 13.9),
                 (6.1, 13.9), (6.1, 18.2), (30.5, 18.2), (30.6, 24.3), (56.9, 24.3), (56.9, 6.4), (35.4, 6.4),
                 (35.4, 1.0), (39.2, 1.0), (39.2, -10.9), (2.8, -10.9), (2.8, -18.5), (-20.5, -18.5), (-20.5, -9.7),
                 (-25.8, -9.7), (-25.8, -24.8), (-41.4, -24.8), (-41.4, -10.0), (-57.9, -10.0)])]
    return {'o': o, 'p': p, 'v': 352, 'g': mark}
