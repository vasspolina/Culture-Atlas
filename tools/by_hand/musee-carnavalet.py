"""Musee Carnavalet, 23 and 29 rue de Sevigne, Paris (Hotel Carnavalet, about 1548, attributed to Pierre Lescot,
raised and refronted by Francois Mansart, 1660 to 1661, enlarged round its garden for the museum to 1914; Hotel Le
Peletier de Saint-Fargeau, Pierre Bullet, 1688 to 1690, joined to it in 1989).

The museum fills two houses: OpenStreetMap's museum relation (Musee Carnavalet, Q640447) has both as its outers. The
Hotel Carnavalet is the whole block between the rue de Sevigne, the rue des Francs-Bourgeois and the rue Payenne, with
four inner courts; Le Peletier stands 27 m further up the rue de Sevigne, past the lycee Victor-Hugo, at the corner of
the rue du Parc-Royal. OpenStreetMap outlines both well (cadastre) and its building parts mark the right pavilions,
but stands everything at 6.4 m, two storeys at the default height. Here the outlines are kept (Carnavalet with its
four courts, Le Peletier with its two) and stand to about the cornice; the roofs and pavilions are added where the
sources show them. `o` is the Carnavalet block alone (the pin's building; an outline is one ring and its holes); Le
Peletier stands as parts only.

Sources: Marot's engraving of Mansart's street front (two pavilions with tall hipped roofs either side of the portal
wing); the court of Louis XIV seen from the gate (Wikimedia Commons, 30 September 2016), with the tall slate roof of
the main house and the small pavilion roofs at its ends; the garden and its arcaded galleries (Commons); the 1890s
elevation of the gallery on the rue des Francs-Bourgeois (Paris Musees), with its roofed gateway pavilion; the 1897
photograph of the street front; a photograph of Le Peletier's street front from the south; aerial imagery. No height
is published: every height here is estimated from the photographs and engravings (storeys of about 5 m; cornices
10.5 to 12 m; Mansart's pavilion roofs to about 17 m, the roof of the main house to 17.5 m). Plan positions come from
OpenStreetMap's outline and parts.

`along` runs west-north-west along the rue des Francs-Bourgeois from its corner with the rue de Sevigne (along 0) to
the rue Payenne (along 76); `out` runs north-north-east up the rue de Sevigne. The court of Louis XIV lies between
along 7 and 27, out 5 and 23; the garden between along 35 and 68, out 5 and 27; Le Peletier between out 84 and 144.
"""

CARNAVALET = [
    [[2.36311, 48.857405], [2.362938, 48.857161], [2.362941, 48.857159], [2.362908, 48.857112], [2.362903, 48.857113],
     [2.362829, 48.857008], [2.362833, 48.857007], [2.362788, 48.856951], [2.36187, 48.857248], [2.36186, 48.857275],
     [2.362176, 48.857708], [2.36311, 48.857405]],
    [[2.362896, 48.857239], [2.362981, 48.857367], [2.362779, 48.857433], [2.362768, 48.857423], [2.362756, 48.857418],
     [2.362735, 48.857417], [2.362723, 48.85742], [2.362668, 48.857345], [2.362685, 48.857336], [2.362692, 48.857327],
     [2.362686, 48.857307], [2.362896, 48.857239]],
    [[2.362531, 48.857332], [2.362624, 48.857458], [2.362565, 48.857478], [2.362582, 48.857502], [2.362297, 48.857595],
     [2.36228, 48.857571], [2.362222, 48.857589], [2.362131, 48.857462], [2.362273, 48.857416], [2.36228, 48.857422],
     [2.36239, 48.857387], [2.362385, 48.85738], [2.362531, 48.857332]],
    [[2.362265, 48.857161], [2.362376, 48.857127], [2.362507, 48.857301], [2.362361, 48.857349], [2.362354, 48.85734],
     [2.362244, 48.857377], [2.362249, 48.857383], [2.362111, 48.857428], [2.362078, 48.857385], [2.362088, 48.85738],
     [2.362029, 48.857304], [2.362032, 48.857302], [2.362027, 48.857296], [2.362015, 48.857298], [2.361982, 48.857255],
     [2.361984, 48.857251], [2.362124, 48.857207], [2.362127, 48.857206], [2.362131, 48.857211], [2.362221, 48.857181],
     [2.362218, 48.857176], [2.362227, 48.857176], [2.362265, 48.857161]],
    [[2.362586, 48.857242], [2.362837, 48.857162], [2.362735, 48.857017], [2.362482, 48.857097], [2.362586, 48.857242]],
]

PELETIER = [
    [[2.363279, 48.85763], [2.363266, 48.857634], [2.362884, 48.857771], [2.362891, 48.857778], [2.362899, 48.857776],
     [2.362989, 48.857897], [2.362985, 48.857899], [2.36299, 48.857907], [2.362995, 48.857906], [2.363128, 48.858084],
     [2.363105, 48.858094], [2.363142, 48.858147], [2.363117, 48.858156], [2.362682, 48.858318], [2.36262, 48.858341],
     [2.362617, 48.858339], [2.362608, 48.858342], [2.362659, 48.858413], [2.363572, 48.858079], [2.363491, 48.85796],
     [2.363511, 48.857952], [2.363434, 48.857845], [2.363368, 48.857753], [2.363279, 48.85763]],
    [[2.363256, 48.857717], [2.363291, 48.857764], [2.363289, 48.857766], [2.363317, 48.857806], [2.363321, 48.857805],
     [2.363357, 48.857855], [2.363285, 48.857878], [2.363281, 48.857874], [2.363245, 48.857887], [2.363247, 48.85789],
     [2.363139, 48.857926], [2.363041, 48.857792], [2.363256, 48.857717]],
    [[2.363354, 48.857906], [2.363408, 48.857986], [2.3633, 48.858023], [2.363241, 48.857945], [2.363271, 48.857934],
     [2.36329, 48.857943], [2.363308, 48.857943], [2.36332, 48.85793], [2.363318, 48.857918], [2.363354, 48.857906]],
]


def draw(h):
    s = h.site(295, 48.856951, 2.362788)
    part = h.part
    p = []

    def roof(a0, a1, o0, o1, wall, top, shape='hipped', base=None):
        """A wing or pavilion standing on the block: walls to `wall`, its roof to `top`."""
        p.append(part(s.box(a0, a1, o0, o1), wall if base is None else base, top, top - wall, shape))

    # Hotel Carnavalet: the block with its four courts, to the cornice.
    p.append([CARNAVALET, 0, 11.0, 0, '', None, 0])
    # Mansart's front on the rue de Sevigne: two pavilions under tall hipped roofs, the portal wing between them.
    roof(0, 7, 0, 7, 11.5, 17.0, base=0)
    roof(0, 7, 20, 27, 11.5, 17.0, base=0)
    roof(0, 7, 7, 20, 11.0, 14.5, base=11.0)
    # Round the court of Louis XIV: the side wings Mansart raised (balustrade, low roof behind), the main house across
    # the back under its tall slate roof, and the small pavilions where they meet.
    roof(7, 24, 0, 5, 11.5, 14.0, 'mansard', base=0)
    roof(7, 23, 23, 31, 11.5, 14.0, 'mansard', base=0)
    roof(27, 35, 5, 23, 11.5, 17.5, base=0)
    roof(23, 27.5, 0, 5.5, 11.5, 18.0, base=0)
    roof(23, 27.5, 23, 31, 11.5, 18.0, base=0)
    # The museum's wings round the garden (to 1914): low galleries on the rue des Francs-Bourgeois and the rue Payenne,
    # a gateway pavilion on the street, the corner pavilion on the rue Payenne, the middle pavilion on that street,
    # and the wing across the north of the garden with its pavilion on the garden's axis.
    roof(35, 68, 0, 5, 11.0, 12.5, 'mansard', base=0)
    roof(68, 76, 8, 48, 11.0, 13.0, 'mansard', base=0)
    roof(48, 56, 0, 6, 11.0, 16.0, base=0)
    roof(68, 76, 0, 8, 12.0, 17.0, base=0)
    roof(69, 75, 14, 21, 11.5, 15.5, base=0)
    roof(27, 68, 27, 31, 12.0, 15.5, 'mansard', base=0)
    roof(47, 56, 26, 32, 12.0, 17.0, 'pyramidal', base=0)
    # The north: the wing on the rue de Sevigne up to the lycee, the wing between the two northern courts, and the
    # long wing along the lycee.
    roof(0, 6, 27, 57, 12.0, 16.0, 'mansard', base=0)
    roof(27, 35, 31, 48, 12.0, 15.5, 'mansard', base=0)
    roof(0, 76, 48, 57, 12.0, 16.5, 'mansard', base=0)

    # Hotel Le Peletier de Saint-Fargeau: the house with its two courts and the orangery on the rue du Parc-Royal.
    p.append([PELETIER, 0, 7.5, 0, '', None, 0])
    roof(33.5, 76, 134, 142, 7.5, 9.5, base=7.5)                # the orangery's roof
    roof(-1, 5, 92, 125, 10.5, 12.0, base=0)                   # the street wing, two storeys
    roof(-1, 31, 84, 92, 14.5, 16.5, base=0)                   # the three-storey pavilion at its south end
    roof(23, 31, 92, 125, 11.0, 18.0, base=0)                  # the main house, under its tall hipped roof
    roof(5, 23, 109, 114, 10.5, 12.0, base=0)
    roof(5, 7.5, 114, 124, 10.5, 12.0, base=0)
    roof(16, 23, 114, 124, 10.5, 12.0, base=0)
    roof(-1, 33, 124, 137, 14.0, 17.0, base=0)                 # the corner on the rue du Parc-Royal

    # Its mark: Mansart's street front, the two pavilions under their tall roofs and the portal between them.
    mark = ['.#.......#.',
            '###.....###',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '###########']
    # Seen from the rue de Sevigne: the camera looks west-north-west at Mansart's front and over it into the court.
    return {'o': CARNAVALET, 'p': p, 'v': 295, 'g': mark}
