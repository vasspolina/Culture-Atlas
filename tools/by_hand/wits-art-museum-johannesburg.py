"""Wits Art Museum, corner of Jorissen and Bertha Streets, Braamfontein (gallery conversion Nina Cohen and Fiona Garson,
opened 2012, in the lower floors of University Corner, the former Lawson's Corner, which Wits bought in 1976).

The museum has no building of its own: it fills the ground and lower floors of the University Corner block, on whose
outline OpenStreetMap puts the name Wits Art Museum (way 739519845; Wikidata Q121359940 has the same point). OpenStreetMap
also maps the block's parts with heights, and these are kept: a podium of 10 m over the whole block; the older office
slab along Bertha Street (Jan Smuts Avenue) to 30 m; the tower behind it, its body to 55 m, a cap to 62 m, the
round former revolving restaurant from 62 to 66 m, and its service core to 70 m. Sources say the tower has 19 to 22
storeys, which fits those heights; the heights themselves are the mappers' and are not published. Added from two
photographs (The Heritage Portal: the Bertha Street front in 2018, and the Jorissen Street entrance in 2012): the
slab's thin projecting roof, its ground floor set back behind the glass, and the brown perforated brick screen that
the museum hung over the glass ground floor on both streets, rising about two storeys above it. The screen, roof and
ground-floor heights (5.5, 12.5 to 13, 29 to 30 m) are estimated from the photographs by counting floors.
`along` runs east along Jorissen Street, from the block's west end (along = -29.5) to Bertha Street (29.7); `out`
runs south, toward Jorissen Street: the Jorissen front is at out = 16, the block's north side at out = -16 to -18.5.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(82.8)
    part = h.part

    def rel(pts):
        """A ring given in metres east and north of the pin (OpenStreetMap's corners)."""
        r = [[round(lon + e / s.k, 6), round(lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = []
    # The podium over the whole block, as mapped: the corner part and the west part, 10 m.
    p.append(part(rel([(-14.9, 14.3), (14.6, 18.1), (14.9, 15.7), (18.2, -11.0), (18.6, -13.8), (-11.0, -17.5),
                       (-11.6, -11.9), (-14.1, 8.0)]), 0, 10.0))
    p.append(part(rel([(-31.3, 12.2), (-14.9, 14.3), (-14.1, 8.0), (-11.6, -11.9), (-11.0, -17.5), (-27.3, -19.6)]), 0, 10.0))
    # A five-storey strip between the slab and the tower, as mapped, 10 to 15 m.
    p.append(part(rel([(7.8, 14.7), (14.9, 15.7), (18.2, -11.0), (11.3, -11.9)]), 10.0, 15.0))
    # The University Corner slab on Bertha Street: the ground floor set back behind its glass, the eight office floors,
    # and the thin roof that projects on the three free sides.
    p.append(part(s.box(16.7, 28.7, -17.5, 14.0), 0, 5.5))
    p.append(part(s.box(16.7, 29.7, -18.5, 15.0), 5.5, 29.0))
    p.append(part(s.box(16.0, 31.0, -19.8, 16.3), 29.0, 30.0))
    # The museum's brown brick screen over the glass ground floor: on Bertha Street over the slab's south half, round
    # the corner and the whole way along Jorissen Street.
    p.append(part(s.box(29.7, 31.2, -1.0, 17.4), 5.5, 13.0))
    p.append(part(s.box(-29.5, 31.2, 16.0, 17.4), 5.0, 12.5))
    # The tower: its body to 55 m, the cap to 62 m, the round former revolving restaurant, and the service core to 70 m.
    p.append(part(rel([(-13.3, 3.6), (3.2, 5.9), (4.5, -4.3), (-12.1, -6.7)]), 10.0, 55.0))
    p.append(part(rel([(-13.5, 5.1), (3.0, 7.3), (4.7, -5.9), (-11.9, -8.1)]), 55.0, 62.0))
    p.append(part(s.circle(-7.6, 0.3, 11.4), 62.0, 66.0))
    p.append(part(rel([(11.4, 9.9), (13.1, -3.0), (4.5, -4.3), (2.8, 8.6)]), 10.0, 70.0))
    # The ground the block covers, as OpenStreetMap outlines it.
    o = rel([(31.4, -12.2), (27.1, 22.1), (14.3, 20.5), (14.6, 18.1), (-31.3, 12.2), (-27.3, -19.6), (18.6, -13.8)])
    # Its mark: the tower with the restaurant drum and the core above it, the slab under its flat roof, and the screen
    # over the glass ground floor.
    mark = ['....#......',
            '.#####.....',
            '..###......',
            '..###......',
            '..###......',
            '..###......',
            '..#########',
            '..###.####.',
            '..###.####.',
            '##########.',
            '#..#..#.##.']
    # Seen from the corner of Jorissen and Bertha Streets: the camera looks north-west at the two glass fronts.
    return {'o': [o], 'p': p, 'v': 308, 'g': mark}
