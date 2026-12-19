"""Horta Museum: Victor Horta's house and studio, Rue Américaine 23-25, Saint-Gilles, Brussels (Victor Horta, 1898-1901;
street front altered and the winter garden and terrace added up to 1911).

Two adjoining townhouses on two plots: the house at no. 25 (east, on the left as seen from the street) and the studio at
no. 23 (west, on the right). Sources: OpenStreetMap way 110901960 ("Maison & Atelier Horta", Wikidata Q109928815, address
23-25), which outlines both houses as one block 12.4 m wide on the street and 18-19 m deep, with Maison Hilst (no. 27)
to the east and no. 19 to the west, both mapped separately; the rectified street-front photograph on Wikimedia Commons
("Hortamuseum.tif", house left and studio right) and two others ("Hortamuseum Elsene 01.jpg", "Houses - Brussels,
Belgium - DSC09125.jpg"); a schematic section of the house on Commons (attic over three floors, the winter garden and
terrace on the top floor); and Esri aerial imagery, which shows the house's grey attic roof edged in white at the front
and lower roofs and light walls towards the garden. Heights are measured from the rectified photograph, scaled on the
mapped frontage (12.4 m; doors about 2.6 m): the house's stone cornice at about 11.6 m, its slate mansard attic with two
arched dormers to about 13.4 m, chimneys to about 14.5-14.9 m; the studio's top glazed storey under a low tiled roof
with its eaves at about 11.2 m. The house front's two right-hand bays project slightly above the bel-etage balcony.
Published: the address, the dates, the floor uses. Estimated: every height, the frontage split (house 6.3 m, studio
6.1 m, from the photograph), and the rear: the depth of the full-height front blocks and the heights of the rear parts
(no photograph of the garden side was found; the aerial view only shows that the rear is lower and broken up).
`along` runs along the street front (bearing 115.7, west to east) from the west corner of no. 23; `out` runs into the
plot (south-south-west), the front wall at out 0.
"""


def draw(h):
    s = h.site(115.7, 50.8242905, 4.3553647)
    part = h.part
    p = []
    a0, am, a1 = 0.0, 6.1, 12.4            # studio from a0 to am, house from am to a1
    # The studio (no. 23): the front block under its low tiled roof, lower parts behind towards the garden.
    p.append(part(s.box(a0, am, 0, 8.5), 0, 11.6, 0.4, 'hipped'))
    p.append(part(s.box(a0, am, 8.5, 14.6), 0, 9.0))
    p.append(part(s.box(a0, 4.6, 14.6, 19.0), 0, 4.0))
    # The house (no. 25): the stone front block to the cornice, the rear block a storey lower (terrace above).
    p.append(part(s.box(am, a1, 0, 11.0), 0, 11.6))
    p.append(part(s.box(am, a1, 11.0, 18.2), 0, 10.5))
    p.append(part(s.box(4.6, am, 18.6, 19.0), 0, 4.0))
    # The slate mansard attic, set back in two steps behind the cornice, flat on top.
    p.append(part(s.box(am, a1, 0.3, 10.4), 11.6, 12.5))
    p.append(part(s.box(am, a1, 0.8, 9.8), 12.5, 13.4))
    # Its two arched dormers on the street.
    for d0, d1 in ((7.6, 9.0), (10.4, 11.8)):
        p.append(part(s.box(d0, d1, 0.2, 1.2), 11.6, 13.6, 0.6, 'round'))
    # Chimneys: one by the east party wall, one by the studio.
    p.append(part(s.box(11.0, 11.9, 0.6, 1.4), 13.4, 14.9))
    p.append(part(s.box(am, 6.6, 1.0, 1.8), 13.4, 14.5))
    # The house front's projecting bays over the bel-etage, and the balcony beneath them.
    p.append(part(s.box(6.4, 10.4, -0.5, 0), 7.3, 11.6))
    p.append(part(s.box(6.4, 10.4, -0.9, 0), 3.2, 4.2))
    # The ground both houses cover, as OpenStreetMap outlines it.
    o = [[4.3552731, 50.8241727], [4.3553647, 50.8242905], [4.3555238, 50.8242416], [4.3554083, 50.8240957],
         [4.3553528, 50.8241132], [4.3553489, 50.8241077], [4.3553073, 50.8241194], [4.3553065, 50.8241181],
         [4.3552455, 50.8241374], [4.3552731, 50.8241727]]
    # Its mark: the taller house with its two dormers on the left, the lower studio with its glazed top on the right.
    mark = ['.#..#......',
            '######.....',
            '#.#.#######',
            '######....#',
            '#.#.#######',
            '######.#.##',
            '#.#.#######',
            '#######.#.#',
            '#.###.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the street, looking south-south-west at the front.
    return {'o': [o], 'p': p, 'v': 206, 'g': mark}
