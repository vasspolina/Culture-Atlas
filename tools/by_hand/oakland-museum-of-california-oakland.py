"""Oakland Museum of California, 1000 Oak Street (Kevin Roche John Dinkeloo and Associates, 1969; gardens Dan Kiley and
Geraldine Knight Scott; renovations Mark Cavagnero Associates, 2010-2013, and the gardens, 2021).

A low concrete building on the whole block between Oak Street, 10th Street, 12th Street and the lakeside, in three
tiers where the roof of one gallery is the garden terrace of the next. The museum's own 2022 visitor map gives the
order: the art gallery on the upper level on the Oak Street side, over the garage; history and the Great Hall (along
10th Street) on the mid level; natural sciences, the koi pond and the sunken Great Lawn on the lower level towards the
lake. Positions come from an Esri World Imagery aerial (roof planters, skylight strips, the tree square on the garage
roof, the lawn and its one-storey colonnade) and OpenStreetMap's outline of the block, whose inner ring is the sunken
court round the lawn; photographs seen: the Oak Street entrance (Wikimedia Commons, "Oakland museum of california
(9114782562).jpg") and the lawn and colonnade ("Friday night at OMCA.jpg"). No heights are published: the tiers are
taken as about 4.5 m each above the lawn (lower roofs 4.5 m, mid 9 m, upper 13.5 m), estimated from the photographs.
`along` runs up Oak Street from 10th Street towards 12th; `out` runs from Oak Street east towards Lake Merritt.
"""


def draw(h):
    s = h.site(26, 37.798614, -122.263604)
    part = h.part
    p = []
    # Upper tier: the art gallery on the Oak Street side, south half, with its long skylight monitors.
    p.append(part(s.box(-47, 2, -52, 8), 0, 13.5))
    for o in (-42, -30, -18, -6):
        p.append(part(s.box(-43, -2, o, o + 4), 13.5, 14.6))
    # Over the garage, north half of the Oak Street side: a plinth at the mid level, the tree square planted on it,
    # and the white-roofed pavilion at the corner of 12th Street.
    p.append(part(s.box(2, 72, -52, -3), 0, 9.0))
    p.append(part(s.box(12, 46, -42, -12), 9.0, 10.2))
    p.append(part(s.box(56, 72, -42, -18), 9.0, 12.0))
    # Mid tier: the Great Hall along 10th Street and the history gallery east of the art gallery.
    p.append(part(s.box(-56, -47, -52, 45), 0, 9.0))
    p.append(part(s.box(-47, 8, 8, 30), 0, 9.0))
    p.append(part(s.box(-40, -10, 14, 26), 9.0, 10.0))
    # The middle of the block: terraces stepping down from the mid level to the lower one between long planters.
    p.append(part(s.box(8, 58, -3, 16), 0, 7.5))
    p.append(part(s.box(-47, 58, 16, 30), 0, 6.0))
    p.append(part(s.box(-47, 58, 30, 44), 0, 4.5))
    # Lower tier: the strip along 12th Street with the sculpture court, and the colonnade round the sunken lawn.
    p.append(part(s.box(58, 75, -3, 72), 0, 4.5))
    p.append(part(s.box(60, 72, 18, 40), 4.5, 6.0))
    p.append(part(s.box(-20, 3, 44, 112), 0, 4.5))
    p.append(part(s.box(3, 62, 105, 114), 0, 4.5))
    p.append(part(s.box(62, 75, 72, 105), 0, 3.5))
    # The café and lecture hall south of the lawn, above the 10th Street amphitheatre.
    p.append(part(s.box(-32, -20, 44, 95), 0, 4.5))
    p.append(part(s.box(-47, -32, 44, 60), 0, 4.5))
    # The ground: OpenStreetMap's outline of the block with the sunken court round the lawn left open.
    outer = [(-56, -52), (74, -51), (73, 115), (49, 115), (49, 111), (-43, 111), (-42, 59), (-42, 44), (-57, 44),
             (-57, 31), (-52, 31), (-52, -2), (-57, -2)]
    court = [(50, 47), (25, 47), (25, 56), (3, 56), (3, 83), (-6, 83), (-6, 89), (3, 89), (3, 99), (36, 99),
             (37, 105), (48, 105), (48, 92), (62, 92), (62, 44), (50, 44)]
    # Its mark: the terraces stepping down, seen across the lawn.
    mark = ['...........',
            '#####......',
            '#.#.#......',
            '########...',
            '########...',
            '##########.',
            '###########',
            '###########']
    # Seen from the lake side across the lawn, the tiers rising towards Oak Street: the camera looks west-northwest.
    return {'o': [s.ring(outer), s.ring(court)], 'p': p, 'v': 296, 'g': mark}
