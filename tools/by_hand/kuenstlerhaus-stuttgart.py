"""Künstlerhaus Stuttgart, Reuchlinstraße 4b, Stuttgart-West: the former factory of Nördlinger & Pollock (leather goods
and luggage, trade mark NORD-POL). Front building by Lehenherr & Landauer (Aaron Landauer and Gustav Heinrich Jooß),
building application 27 February 1909, finished 1910; the rear wing ("Flügelbau") by Paul Georg Gessinger, application
27 March 1922. Owned by the City of Stuttgart since 1936, rented by the Künstlerhaus since 1978.

The complex is two volumes. The front building stands along the street: seven bays between colossal brick pilasters,
a cast-stone base about 3 m high at its north (lower) end, where Reuchlinstraße falls away, five rows of windows, a
deep eave, and a two-storey roof of red tile with five low dormers toward the street (seven originally). A yellow
stair and lift head rises from the roof near the south end, and a steel flue near the middle. The four-storey wing of
yellow brick runs back from the middle of its rear wall into the yard, seven bays long, with a narrow annex at its far
south-east corner (built for washrooms) and small shafts on its north side.

Sources: Hans Dieter Huber, "Als der Nordpol noch in Stuttgart lag" (Künstlerhaus Stuttgart 40 Jahre, 2019), for the
builders, dates, storeys, the seven bays and the roof; photographs: the Künstlerhaus's own "KHStuttgart02" (Julian
Bauer, the street front from the north) and Frank Kleinbach's frontal view of the street front (e-flux, Maria Eichhorn
announcement, 2024); the Esri World Imagery aerial (red tile roof on the front building, flat grey roofs on the wing
and annex). Outlines: OpenStreetMap ways 964069595 (front building), 964069594 (wing and annex), 964069593, 964069592
and 964069591 (the small boxes on the wing's north side), which match the aerial; they are square in this frame to
0.1 m and are used as they are, without the 0.2 to 0.6 m pilaster projections.
Published: four storeys over a souterrain, a two-storey roof, seven bays, the 3 m base, a four-storey wing.
Estimated: every height. Scaled from the frontal photograph (30.5 m facade = 1140 px): the eave about 17 m above the
pavement at the north end, the roof's top about 25 m; the roof is drawn as a mansard, as its ends slope in steeply and
its top barely shows from the street. The wing is drawn 15.5 m (four factory storeys and a parapet; the aerial's lean
puts its roof a little below the front building's eave); the stair head 27 m and the flue 27 m.

Frame: h.site(334.7) at the front building's south-west corner (48.7692372, 9.1611136): `along` runs north-north-west
along the street front, `out` runs east-north-east from the street into the yard, in metres.
"""

LAT, LON = 48.7692372, 9.1611136
EAVE, TOP = 17.0, 25.0     # front building: walls, and the top of its mansard roof
WING = 15.5                # the rear wing, flat roof


def draw(h):
    s = h.site(334.7, LAT, LON)
    part = h.part
    p = [
        part(s.box(0, 30.5, 0, 13.2), 0, TOP, TOP - EAVE, 'mansard'),   # front building, 1909-10
        part(s.box(3.3, 6.7, 4.5, 9.0), EAVE, 27.0),                     # yellow stair and lift head on the roof
        part(s.box(12.7, 13.3, 5.5, 6.1), EAVE, 27.0),                   # steel flue
        part(s.box(4.7, 17.7, 13.2, 44.8), 0, WING),                     # rear wing, 1922
        part(s.box(-2.4, 4.7, 40.4, 44.8), 0, WING),                     # south-east annex of the wing
        part(s.box(17.7, 18.7, 17.5, 20.6), 0, WING),                    # small boxes on the wing's north side
        part(s.box(17.7, 19.6, 25.2, 28.2), 0, WING + 1.5),              # (this one shows above the roof on the aerial)
        part(s.box(17.7, 21.9, 40.4, 44.8), 0, WING),
    ]
    # Five low dormers in the street slope, over bays two to six.
    for a0 in (6.4, 10.3, 14.1, 17.9, 21.8):
        p.append(part(s.box(a0, a0 + 1.9, 0.8, 2.6), EAVE, EAVE + 2.4))
    o = [s.ring([(0, 0), (30.5, 0), (30.5, 13.2), (17.7, 13.2), (17.7, 17.5), (18.7, 17.5), (18.7, 20.6), (17.7, 20.6),
                 (17.7, 25.2), (19.6, 25.2), (19.6, 28.2), (17.7, 28.2), (17.7, 40.4), (21.9, 40.4), (21.9, 44.8),
                 (-2.4, 44.8), (-2.4, 40.4), (4.7, 40.4), (4.7, 13.2), (0, 13.2)])]
    # Its mark: the street front, pilasters between tall windows, under the deep eave and the tiled roof.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the street, a little from the south, looking north-east at the front with the wing behind.
    return {'o': o, 'p': p, 'v': 50, 'g': mark}
