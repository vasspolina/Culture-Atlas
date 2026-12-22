"""Whanki Museum, Buam-dong, Seoul: the main building (본관), Jahamun-ro 40-gil 63.

Kyu Sung Woo (우규승) designed it for the Whanki Foundation; built 1990-92, opened 5 November 1992, Kim Swoo-geun
Architecture Prize 1994. Three storeys on a slope about 8 m above the access road (Segye Ilbo, 2023). The museum site
(whankimuseum.org, architecture page) describes stone and panel stone below and lead-coated copper sheet above. The
north part holds the galleries and the south part the entrance, set at a slight angle to each other. The
recognisable form: two barrel vaults side by side over the top-floor galleries, their half-round ends facing a
one-storey court ringed by glass-block walls. A clerestory band with a flat eave runs under the vaults' long sides. A
stone cube of a stair tower stands at the south-east, a low entrance wing lies in front of it, and a stepped stone
stair wall runs along the south face. The annexes (1993, and Dalgwan/Suhyangsanbang, 1997) are not drawn.

Where it stands: OpenStreetMap maps no building outline here, only two museum nodes. The building is at about
37.5944, 126.9663, the same as Wikipedia's coordinates. The record's pin (37.593, 126.964) is rounded and lies about
250 m to the south-west, among houses.

Sources: Google and Esri satellite images (the two agree within about 3 m and match the OSM streets), which give the
footprint, the two vaults and the court. Photographs on whankimuseum.org: the court with the two vault ends
(looking west), and the south front with the vaults, clerestory, stair wall and cube tower (from the south-west).
The museum's floor plans give the 3F gallery under the vaults as about 1.8 times as long as it is deep. The Commons
photograph "환기미술관_외부.jpg" shows only the gate and the annex. Published: architect, dates, three storeys, the
materials. Estimated: the plan sizes, measured from the satellite image (vault block about 13.5 x 17.6 m, the court
block about 14.5 x 14 m), and every height: walls 11.5 m, clerestory to 13.5 m, vault crowns about 17.7 m above the
court level, tower 12.5 m, court ring 5 m, entrance wing 4.5 m.

Frame: origin at the north-west corner of the vault block. `along` runs east-north-east (bearing 79) with the vaults'
axes toward the court. `out` runs south-south-east across the two vaults toward the entrance side.
"""


def draw(h):
    s = h.site(79, 37.5945096, 126.9661979)
    P = h.part
    o = s.ring([(0, 0), (13.6, 0), (28.2, 0.8), (27.8, 13.5), (28.2, 24.5), (11.5, 25.6), (11.4, 21.0),
                (-2.8, 21.0), (-2.8, 17.6), (0, 17.6)])
    parts = [
        # the vault block: stone walls, a clerestory band, a flat eave, then the two lead-clad barrel vaults
        P(s.box(0, 13.2, 0, 17.6), 0, 11.5),
        P(s.box(0.4, 12.8, 0.4, 17.2), 11.5, 13.3),
        P(s.box(-0.3, 13.5, -0.4, 18.0), 13.3, 13.6),
        # the little gabled dormer between the vault ends, over the court
        P(s.box(11.8, 13.2, 8.3, 9.3), 13.6, 15.0, 0.8, 'gabled'),
        # the one-storey court ring with glass-block walls round an open court
        P(s.box(13.2, 17.5, 0.6, 14.0), 0, 5.0),
        P(s.box(23.5, 27.8, 0.9, 14.0), 0, 5.0),
        P(s.box(17.5, 23.5, 0.7, 4.5), 0, 5.0),
        P(s.box(17.5, 23.5, 10.5, 14.0), 0, 5.0),
        # the stone stair tower at the south-east, its thin roof slab standing out
        P(s.box(18.0, 27.2, 13.6, 21.6), 0, 12.5),
        P(s.box(17.6, 27.6, 13.2, 22.0), 12.5, 13.0),
        # the low entrance wing, turned a little from the north part
        P(s.ring([(12.0, 19.4), (28.2, 21.6), (28.0, 24.5), (11.5, 25.6)]), 0, 4.5),
        # the stepped stone stair wall along the south face, rising toward the entrance
        P(s.box(-2.8, 2.0, 17.6, 21.0), 0, 2.2),
        P(s.box(2.0, 7.0, 17.6, 21.0), 0, 4.2),
        P(s.box(7.0, 12.0, 17.6, 21.0), 0, 6.2),
    ]
    # the two barrel vaults, each a half-round of radius 4.2 m built from slabs running the vault's length
    for c in (4.35, 13.25):
        for i in range(6):
            z0, z1 = 4.2 * i / 6, 4.2 * (i + 1) / 6
            hw = (4.2 ** 2 - z0 ** 2) ** 0.5
            parts.append(P(s.box(0.2, 13.0, c - hw, c + hw), 13.6 + z0, 13.6 + z1))
    g = ['...........',
         '.###...###.',
         '#####.#####',
         '#####.#####',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '###########',
         '###########']
    return {'o': [o], 'p': parts, 'v': 20, 'g': g}
