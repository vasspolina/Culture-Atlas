"""The Joyce Theater, 175 Eighth Avenue, Chelsea (the Elgin cinema, Simon Zelnik, 1941; gut-renovated as a dance house
by Hugh Hardy of Hardy Holzman Pfeiffer, 1981 to 1982, with a new backstage built at the rear).

From the photograph from across the intersection of Eighth Avenue and 19th Street (Wikimedia Commons, "Joyce Theater
(54877811551).jpg"), Esri aerial imagery and OpenStreetMap's footprint (NYC building import, way 264629134, height 9.8 m).
A low two-storey box on the southwest corner of the intersection: the Art Moderne front on the avenue in buff brick with
dark stripes, a red brick panel over the projecting marquee, a taller corner block, and a plain red brick wall down 19th
Street to the stage end; a flat roof with ductwork, two air-handling units and a small bulkhead at the rear.
Published: the footprint (21 m on the avenue, 31.5 m down 19th Street, and the marquee's place, 6.6 m wide) and the
mapped roof height of 9.8 m. Estimated from the photograph (people for scale): the front's parapets (9.6 to 10.8 m),
the marquee (2.7 to 5.3 m, 3 m deep), the canopy, and the rooftop units, placed from the aerial view.
`along` runs up Eighth Avenue (north-northeast) and ends at the corner of 19th Street, along = 0; the building starts
at along = -21. `out` runs from the building toward the avenue: the frontage is out = 0, the rear wall out = -31.5.
"""


def draw(h):
    s = h.site(29, 40.7428315, -74.0004874)     # the corner of Eighth Avenue and 19th Street
    part = h.part
    p = []
    # The body: auditorium and stage under one flat roof, its parapet just above.
    p.append(part(s.box(-21, 0, -31.5, -3), 0, 9.4))
    p.append(part(s.box(-21, 0, -31.5, -30.9), 9.4, 9.8))
    p.append(part(s.box(-0.6, 0, -31.5, -3), 9.4, 9.8))
    p.append(part(s.box(-21, -20.4, -31.5, -3), 9.4, 9.8))
    # The front on the avenue, three blocks: the lower buff block to the south, the red brick panel over the marquee,
    # and the taller corner block, its parapet stepping down where it turns into 19th Street.
    p.append(part(s.box(-21, -13.6, -3, 0), 0, 9.6))
    p.append(part(s.box(-13.6, -8.5, -3, 0), 0, 10.8))
    p.append(part(s.box(-8.5, -2.5, -3, 0), 0, 10.8))
    p.append(part(s.box(-2.5, 0, -3, 0), 0, 10.2))
    # The marquee, a box over the doors, and the thin canopy that runs on round the corner block.
    p.append(part(s.box(-13.6, -7.0, 0, 3.0), 2.7, 5.3))
    p.append(part(s.box(-7.0, 0, 0, 1.0), 2.9, 3.5))
    # On the roof: the large air-handling unit behind the corner, a smaller one to the south, the rear bulkhead.
    p.append(part(s.box(-7.0, -1.5, -9.5, -5.0), 9.4, 12.2))
    p.append(part(s.box(-19.0, -15.0, -8.0, -4.5), 9.4, 11.4))
    p.append(part(s.box(-6.5, -1.0, -31.0, -28.0), 9.4, 12.0))
    # The ground it covers: OpenStreetMap's footprint, without the marquee over the sidewalk.
    o = s.box(-21, 0, -31.5, 0)
    # Its mark: the stepped front with the lit marquee over the doors.
    mark = ['....#######',
            '#####.....#',
            '#.........#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.........#',
            '#.##.##...#',
            '###########']
    # Seen as in the photograph, from the far corner of the intersection: the camera looks west-southwest at the front,
    # with the 19th Street side running off to the right.
    return {'o': [o], 'p': p, 'v': 255, 'g': mark}
