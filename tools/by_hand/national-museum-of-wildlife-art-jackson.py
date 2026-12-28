"""National Museum of Wildlife Art, 2820 Rungius Road, Jackson, Wyoming: a rough stone building dug into the hillside
above the road north of the town, opened in 1994.

Long and low: from the valley it shows a broken stone wall with a curved bay at its south end, square projections,
a round tower and an upper storey near the north end, and a splayed north wing with a rounded corner. From the drive on
the hill side only the roofs show, with a gabled log porch at the entrance.

Measured, from the USGS laser scan of 2014 (USGS_LPC_WY_GrandTetonElkRefuge_2014), in metres above the ground at the foot
of the valley side (1920.8 m above sea): all wall lines (within about 1 m) and all heights: galleries 5.5, south-west arm
6.2, piers 7.4 and 8.1, upper storey 10.9, round tower 10, north wing 5.9, porch ridge 10.6 and eaves 8.9. OpenStreetMap's
outline (way 480373923) leaves out the projections and the tower and lies 1 to 2 m to the west.
The ground on the hill side is 5.2 m higher than on the valley side; the block under the log porch stands for that
ground, as the street map is flat. Estimated: the porch posts (photographs), and the porch and north wing where trees
hide their edges from the scan.
Left out: windows, buttresses, terrace walls, steps, sculpture, and the addition the county approved in March 2026.
The opening year is from Buckrail (11 March 2026). Seen: the valley side from north, east and south, and the porch, in
photographs; the whole from the air.

`along` runs north-north-east with the building (bearing 17), `out` runs down to the valley and the road.
"""


def draw(h):
    s = h.site(17, 43.519, -110.749)
    part, box = h.part, s.box
    galleries = [(-44.5, -14.5), (27.8, -14.5), (27.8, 20), (25.5, 20), (25.5, 29), (9, 29), (9, 26), (2.3, 26), (2.3, 21.5), (-3.2, 21.5),
                 (-3.2, 30), (-16.7, 30), (-16.7, 26), (-22.7, 26), (-22.7, 23.2), (-37, 23.2), (-38, 25), (-42, 25), (-44.8, 23),
                 (-46.6, 21), (-47.4, 18.5), (-47.3, 15.5), (-46.2, 12.5), (-44.2, 11), (-44.2, 0), (-46.2, -2), (-46.2, -7)]
    arm = [(-58, -14.5), (-44.5, -14.5), (-44.5, -6.8), (-58, -6.8)]
    upper = [(27.6, -2.5), (41, -2.5), (48.7, 2), (46.9, 14), (44.6, 24.7), (39.5, 21), (27.6, 21)]
    north = [(48.7, 2), (52.5, -3), (56, -5), (70, 0), (69.3, 3), (56, 28.5), (54.3, 31.2), (51.5, 32.7), (48.3, 32.3), (45, 30.6), (43, 27.5),
             (44.6, 24.7), (46.9, 14)]
    p = [
        part(s.ring(galleries), 0, 5.5),
        part(s.ring(arm), 0, 6.2),
        part(box(-47.3, -43.8, 8, 11), 0, 8.1),            # the pier beside the curved bay
        part(box(-7.6, -3.2, 28.4, 30.2), 0, 7.4),         # the pier of the middle projection
        part(s.ring(upper), 0, 10.9),
        part(s.circle(28.6, 22.4, 4.4, 28), 0, 10),        # the round tower
        part(s.ring(north), 0, 5.9),
    ]
    # The log porch at the entrance, on the higher ground of the hill side.
    roof = s.ring([(38.8, -17.4), (44.9, -18.2), (43.6, -2.5), (35.6, -2.5)])
    p.append(part(s.ring([(38.8, -17.4), (44.9, -18.2), (43.6, -2.5), (35.6, -2.5)]), 0, 5.2))
    for a0, a1, o in ((39.6, 44, -16.6), (38.9, 43.7, -12), (38.1, 43.4, -7.4)):
        for a in (a0, a1):
            p.append(part(s.circle(a, o, .35, 12), 5.2, 8.6))
    p.append([[roof], 8.6, 10.6, 1.7, 'gabled', None, 0])

    outline = s.ring([(-58, -14.5), (27.8, -14.5), (27.8, -2.5), (35.6, -2.5), (38.8, -17.4), (44.9, -18.2), (43.6, -2.5), (48.7, 2)]
                     + north[1:12] + [(39.5, 21), (33, 21), (32.9, 23.5), (31.2, 26), (28.6, 26.8), (25.5, 26)] + galleries[4:] + [(-46.2, -6.8), (-58, -6.8)])
    # From the valley: the upper storey and round tower above the long stone wall.
    mark = ['.....####..',
            '...######..',
            '#..######..',
            '##.######.#',
            '###########',
            '###########']
    return {'o': [outline], 'p': p, 'v': 315, 'g': mark}
