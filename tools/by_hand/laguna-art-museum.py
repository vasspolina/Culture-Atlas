"""Laguna Art Museum, 307 Cliff Drive at Pacific Coast Highway, Laguna Beach (gallery by Myron Hunt, 1929; enlarged
1951; rebuilt and enlarged to 19,000 sq ft in 1985-86).

From OpenStreetMap's footprint (way 1551234794, named Laguna Art Museum, no heights) and three photographs on Wikimedia
Commons ("Laguna Art Museum pic.jpg", the long Cliff Drive front in late sun from across the street, the corner with
Pacific Coast Highway on the left; "Laguna Art Museum.jpg" and "Laguna Art Museum2.jpg", close-ups of the stepped stucco
and glass at the entrance). The front is a stucco ground storey with a long band of upright glass above it, set back,
under a sloping glass roof; at the north end the corner is cut away for the glazed entrance, under glass roofs that
step down towards the corner; at the south end a stucco block rises to the full height. The floor area is published;
every height is estimated from the photographs (people for scale): ground storey 4.5 m, top about 9.8 m. The roof
behind the glass slope, which no photograph shows, is drawn flat at that height, with one plant box.
`along` runs up Cliff Drive from south to north (the footprint is a near rectangle, along -17.2 to 11.5); `out` runs
east, away from Cliff Drive: the Cliff Drive front is at out = -14.4, the Pacific Coast Highway front at along = 11.5.
"""

OUTLINE = [(-117.7880223, 33.5435924), (-117.7882232, 33.5436637), (-117.788239, 33.543635), (-117.7883115, 33.5436617),
           (-117.7883327, 33.5436216), (-117.7883455, 33.5436263), (-117.788435, 33.5434597), (-117.7883843, 33.5434415),
           (-117.7881503, 33.5433575), (-117.7880748, 33.5435019), (-117.7880664, 33.5434997)]


def draw(h):
    s = h.site(23, 33.54355, -117.78822)
    part = h.part
    W, E = -14.4, 14.6            # the Cliff Drive front and the back (east) wall
    S, N = -17.2, 11.5            # the south party wall (Las Brisas) and the Pacific Coast Highway front
    p = []
    # The main block on Cliff Drive: a stucco ground storey, then the upright glass band set back over it.
    p.append(part(s.box(S, 3.3, W, E), 0, 4.5))
    p.append(part(s.box(S, 3.3, W + 1.5, E), 4.5, 7.4))
    # The sloping glass roof over the band, in three steps rising away from the street, to the flat roof.
    for i, (lo, hi) in enumerate(((7.4, 8.2), (8.2, 9.0), (9.0, 9.8))):
        p.append(part(s.box(S, 3.3, W + 1.5 + 1.5 * (i + 1), E), lo, hi))
    # The south end: a stucco block flush with the front, to the full height.
    p.append(part(s.box(S, S + 2.8, W, E), 0, 9.8))
    # The Pacific Coast Highway range, behind the cut corner: stucco on two storeys.
    p.append(part(s.box(8.0, N, -5.2, E), 0, 8.4))
    p.append(part(s.box(3.3, 8.0, -5.2, E), 0, 9.0))
    # The cut corner: the glazed entrance, its glass roofs stepping down towards the corner.
    p.append(part(s.box(3.3, 8.0, -12.7, -10.2), 0, 4.5))
    p.append(part(s.box(3.3, 8.0, -10.2, -7.7), 0, 6.0))
    p.append(part(s.box(3.3, 8.0, -7.7, -5.2), 0, 7.5))
    # A small box on the roof, seen over the glass slope.
    p.append(part(s.box(-7.0, -2.0, 1.0, 5.0), 9.8, 10.9))
    o = [[x, y] for x, y in OUTLINE]
    # Its mark: the Cliff Drive front, the glass steps at the entrance corner and the long glass band.
    mark = ['......##...',
            '..#########',
            '.##.#.#.#.#',
            '.##########',
            '###########',
            '#.#.#######',
            '#.#.#######']
    # Seen from across Cliff Drive, as in the photograph: the camera looks east-south-east at the long front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 113, 'g': mark}
