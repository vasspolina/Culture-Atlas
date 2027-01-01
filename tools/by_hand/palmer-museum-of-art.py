"""Palmer Museum of Art, Penn State, University Park: the new museum at the Arboretum by Allied Works (Brad Cloepfil),
opened on 1 June 2024: sandstone-clad pavilions set along Bigler Road, plain tall blocks and lower galleries under
rows of skylights, in two groups joined by a glazed bridge at the upper floor.

The plan is traced block by block from the Esri aerial picture of the finished building (OpenStreetMap's outline,
drawn from pictures of the building site, is rougher and was used to place it). No heights are published. One height
is read from a photograph (Architectural Record's view through the gap under the bridge, people beside the wall): the
eastern group about 14.5 m, the bridge between about 6 and 10.5 m. The other heights follow from the lengths of the
blocks' shadows on the same aerial picture, scaled by that one: the pavilions 12.3 m, the skylit galleries 8.2 m,
which agrees with the oblique views on the university's and the architects' pages.
`along` runs east-south-east with the building (bearing 111), `out` runs away from Bigler Road, to the gardens.
"""


def draw(h):
    s = h.site(111.2, 40.80682, -77.86795)
    part, box = h.part, s.box
    p = [
        # The galleries under skylights.
        part(box(-61.5, -29.0, -12.0, 6.5), 0, 8.2),
        part(box(-29.0, -17.5, -2.8, 6.5), 0, 8.2),
        part(box(-63.5, -17.5, 6.5, 19.5), 0, 8.2),
        part(box(-37.6, -17.5, 19.5, 24.5), 0, 8.2),
        part(box(-17.5, 11.2, -1.5, 14.0), 0, 8.2),
        # The pavilion toward the road and the one toward the gardens.
        part(box(-29.0, -12.0, -22.0, -2.8), 0, 12.3),
        part(box(-9.8, 11.2, 12.6, 34.3), 0, 12.3),
        # The glazed bridge and the eastern group.
        part(box(11.2, 18.2, 15.5, 20.5), 6.0, 10.5),
        part(box(18.2, 54.6, 12.6, 22.4), 0, 14.5),
        part(box(19.6, 30.0, 22.4, 39.2), 0, 14.5),
        part(box(42.7, 56.0, 22.4, 41.3), 0, 14.5),
    ]
    outline = s.ring([(-61.5, -12.0), (-29.0, -12.0), (-29.0, -22.0), (-12.0, -22.0), (-12.0, -1.5), (11.2, -1.5), (11.2, 15.5), (18.2, 15.5),
                      (18.2, 12.6), (54.6, 12.6), (54.6, 22.4), (56.0, 22.4), (56.0, 41.3), (42.7, 41.3), (42.7, 22.4), (30.0, 22.4),
                      (30.0, 39.2), (19.6, 39.2), (19.6, 22.4), (18.2, 22.4), (18.2, 20.5), (11.2, 20.5), (11.2, 34.3), (-9.8, 34.3),
                      (-9.8, 14.0), (-17.5, 14.0), (-17.5, 24.5), (-37.6, 24.5), (-37.6, 19.5), (-63.5, 19.5), (-63.5, 6.5), (-61.5, 6.5)])
    # Plain stone blocks of two heights, the bridge between the two groups.
    mark = ['...........',
            '...........',
            '...........',
            '####.......',
            '####...####',
            '####...####',
            '########.##',
            '###########',
            '####.######',
            '####.######',
            '####.######']
    return {'o': [outline], 'p': p, 'v': 201, 'g': mark}
