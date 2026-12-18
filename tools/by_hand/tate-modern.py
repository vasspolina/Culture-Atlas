"""Tate Modern, Bankside, London (Bankside Power Station, Giles Gilbert Scott, 1947 to 1963; converted by Herzog & de
Meuron, 2000; Blavatnik Building, or Switch House, Herzog & de Meuron, 2016).

OpenStreetMap maps the power station well: the outline, the brick body, the chimney, the glass 'light beam' on the roof
and the low pieces beside it are kept from it (tools/by_hand/mapped/tate-modern.json). Published figures (the
Wikipedia articles on Tate Modern and Bankside Power Station): the building 155 m long and 73 m wide, which the mapped
outline matches; the chimney 99 m; the Switch House a ten-storey tower 65 m from the ground (64.5 m as mapped).
Measured against the chimney in a photograph from across the Thames (Wikimedia Commons, "Tate Modern - Bankside Power
Station.jpg"): the brick parapet at about 25 m, as mapped, and the top of the light beam at about 35 m (mapped 34).
The Switch House was mapped as nine slivers with sloping roofs, some of no width; it is drawn again here as a twisted
pyramid cut off at the top, in ten steps from its mapped ground outline to its mapped flat top, after the view from
the south-west (Commons, "Tate Modern Switch House (27633103611).jpg"). The steps and the even lean are estimates:
the real faces are creased and lean by different amounts. `along` runs east with the river front (bearing 94.6);
`out` runs south, from the Thames to the Switch House.
"""


def draw(h):
    part = h.part
    m = h.mapped
    chimney, body, beam, annex, left, right = (m['p'][i] for i in (0, 1, 2, 12, 13, 14))
    p = []
    # The brick power station, to its parapet.
    p.append([body[0], 0, 25.0, 0, '', None, 0])
    # The light beam: two glass storeys the whole length of the roof, behind the river front.
    p.append([beam[0], 25.0, 35.0, 0, '', None, 0])
    # The chimney, in the middle of the river front, from the ground.
    p.append([chimney[0], 0, 99.0, 0, '', None, 0])
    # The low wing at the east end and the two low pieces either side of the chimney's foot.
    p.append([annex[0], 0, 7.0, 0, '', None, 0])
    p.append([left[0], 0, 12.0, 0, '', None, 0])
    p.append([right[0], 0, 12.0, 0, '', None, 0])
    # The Switch House: from its ground outline (west, south, east and north corners) in to the flat top, which sits
    # turned on it (south-west, south-east, north-east and north-west corners), so that the faces twist as they rise.
    foot = [(-0.100628, 51.507072), (-0.100091, 51.506878), (-0.099742, 51.507277), (-0.100475, 51.507455)]
    top = [(-0.100523, 51.507070), (-0.100081, 51.507049), (-0.100050, 51.507289), (-0.100490, 51.507312)]
    steps, height = 10, 64.5
    for i in range(steps):
        t = i / (steps - 1)
        ring = [[round(a[0] + (b[0] - a[0]) * t, 6), round(a[1] + (b[1] - a[1]) * t, 6)] for a, b in zip(foot, top)]
        p.append(part(ring + [ring[0]], round(height * i / steps, 2), round(height * (i + 1) / steps, 2)))
    # Its mark: the river front, with the chimney in the middle, the light beam, and the Switch House behind.
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '.....#..##.',
            '.....#.####',
            '.#########.',
            '...........',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########']
    # Seen from the Thames and the Millennium Bridge: the camera looks south, square to the river front.
    return {'o': m['o'], 'p': p, 'v': 185, 'g': mark}
