"""National Museum of China, Beijing (built 1958 to 1959 as one of the Ten Great Buildings, on the east side of
Tiananmen Square; rebuilt and extended by von Gerkan, Marg and Partners, 2007 to 2011).

OpenStreetMap maps the building in good detail (tools/by_hand/mapped/national-museum-of-china.json): the 1959 ranges
round the two planted courts, the entrance colonnade and its two towers, gmp's long Forum hall behind the west range,
the central hall and the eastern galleries, all matching the satellite view (Esri World Imagery). Its heights for the
1959 parts are too high, though: it stands the west range at 33 m and the towers at 43 m, where a straight view of the
west front (Wikimedia Commons, "National Museum of China west facade, straight view", Daniel Case) shows the range's
eave at about two thirds of the tower. Published: the front is 313 m long and the building 40 m high (Wikipedia), with
ten square pillars in the centre of the front. Estimated from that photograph, scaled by the 87 m colonnade in the
mapped plan: the 1959 ranges 27 m to the eave, the colonnade's pillars to 25.5 m, its entablature to 29.5 m and attic
to 34 m, the towers 34 m with caps to 40 m, the centres of the north and south fronts 30 m. gmp's parts keep their
mapped heights (Forum 43 m, central hall 46 m, eastern galleries 31 m), which a view from the Gate of Heavenly Peace
(Commons) agrees with: the new block rises a storey above the old ranges under a wide projecting roof, given here as a
plate on the central hall. The mapped 4 m slab under the whole outline is replaced by the entrance terrace.

`along` runs north up the west front, along the square (bearing 358.1, the old city's axis); `out` runs east, into
the building. The west front stands at out = -96, the colonnade at out = -88, between the towers at along -58..-47
and 40..51.
"""


def draw(h):
    s = h.site(358.1)
    part = h.part
    m = h.mapped
    p = []
    for i, q in enumerate(m['p']):
        q = [q[0], q[1], q[2], q[3], q[4], q[5], q[6]]
        if i in (0, 1, 2, 3, 4, 17):
            continue                 # entrance court, colonnade, towers and the slab: drawn below
        if i in (6, 8):              # the 1959 west, north and south ranges
            q[2] = 27.0
        elif i in (5, 7):            # the centres of the north and south fronts
            q[2] = 30.0
        elif i == 16:                # central hall: walls to 44 m, under a projecting roof plate
            q[2] = 44.0
        p.append(q)
    # The plate of the central hall's roof, reaching out 3 m.
    p.append(part(s.box(-52.3, 41.0, -43.9, 21.1), 44.0, 46.0))
    # The entrance terrace behind the steps, between the towers and up to the Forum.
    p.append(part(s.box(-47.0, 39.8, -95.7, -48.8), 0, 3.5))
    # The side ranges of the entrance court.
    p.append(part(s.box(-57.7, -47.0, -76.7, -34.4), 0, 27.0))
    p.append(part(s.box(39.8, 51.1, -77.3, -35.0), 0, 27.0))
    # The two towers framing the colonnade, with their caps.
    for a0, a1, o0, o1 in ((-57.7, -47.0, -89.3, -76.7), (39.8, 51.1, -90.9, -77.3)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 34.0))
        p.append(part(s.box(a0 + 1.5, a1 - 1.5, o0 + 1.5, o1 - 1.5), 34.0, 40.0, 2.0, 'hipped'))
    # The colonnade: ten square pillars on the terrace, the entablature and the attic over them.
    bay = (39.8 + 47.0) / 11
    for k in range(1, 11):
        a = -47.0 + bay * k
        p.append(part(s.box(a - 1.15, a + 1.15, -88.4, -86.1), 3.5, 25.5))
    p.append(part(s.box(-47.0, 39.8, -88.4, -79.6), 25.5, 29.5))
    p.append(part(s.box(-47.0, 39.8, -88.0, -81.0), 29.5, 34.0))
    # The west front: two towers, the colonnade between them.
    mark = ['.#.......#.',
            '##.......##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Tiananmen Square, looking east at the colonnade.
    return {'o': m['o'], 'p': p, 'v': 88, 'g': mark}
