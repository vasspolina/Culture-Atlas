"""Museo del Novecento, Milan: the Palazzo dell'Arengario on the south side of Piazza del Duomo, two twin marble blocks
(Piero Portaluppi, Giovanni Muzio, Pier Giulio Magistretti and Enrico Agostino Griffini, competition 1937, built 1939 to
1956, reliefs by Arturo Martini), converted to the museum by Italo Rota and Fabio Fornasari (opened 6 December 2010),
with the low link on the south side of the eastern block that carries the museum across to the second floor of the
Palazzo Reale. The Palazzo Reale and the Duomo are separate buildings and are left out, as is the footbridge between
the two blocks that the "Novecentopiùcento" extension adds: work on it began only in October 2026 (Il Foglio).

There is no mapped file. OpenStreetMap maps the Arengario as relation 14353674, outer ways 416169906 (the western
block) and 139242416 (the eastern block, which holds the record's pin and the museum's own node); the link to the
Palazzo Reale as ways 1078593841 (the colonnaded link against the eastern block's south face) and 1078593840 (the low
block in front of it with the museum's side entrance). Their corners are kept here. Way 139242417 to the south, along
Via Marconi, belongs to the Palazzo Reale and is left out.
Sources for the massing: Esri World Imagery (a low hipped roof over each block, about 16.5 by 26.5 m, and the glazed
box on the link), and photographs on Wikimedia Commons: "Arengario Milano Museo 900.jpg" (both blocks from the piazza),
"Arengario da Piazzetta Reale.jpg" (the eastern block's five-bay east face, the podium with its staircase and balcony,
the colonnaded link with the glass box on top), "MI arengario2 esterno.jpg" and "MI Arengario portici meridionali.jpg"
(night views from the north-east and from across the piazza).
Published: architects and dates only; Wikipedia gives no heights. Estimated from "Arengario da Piazzetta Reale.jpg",
scaled by the 26.5 m depth of the block in OpenStreetMap: the podium with the balcony 11.5 m, the middle cornice about
20 m (not drawn), the main cornice and parapet 30.4 m, the hipped roof behind it about 1.2 m more; the link's
colonnade and entablature 19 m, the glass box on it 21.5 m; the low block in front about 7 m. The tower over each
podium is about 16.4 m wide (three bays on the piazza, matching the roofs on the imagery), standing over the western
part of the eastern outline and the eastern part of the western one; the remaining strips are podium only.
`along` runs east, along the facades on the piazza, from the pin; `out` runs south, into the buildings.
"""

WEST = [[9.1895913, 45.4633349], [9.1896745, 45.463335], [9.1896745, 45.4633233], [9.1898461, 45.4633245],
        [9.1898919, 45.4633237], [9.1898912, 45.4635653], [9.1898488, 45.4635649], [9.1895906, 45.4635648],
        [9.1895913, 45.4633349]]
EAST = [[9.1901204, 45.4633233], [9.1901107, 45.463561], [9.1901392, 45.463561], [9.1903584, 45.4635622],
        [9.1903862, 45.4635624], [9.1903868, 45.4635075], [9.1903879, 45.4634124], [9.1903206, 45.463412],
        [9.1903215, 45.463324], [9.190308, 45.4633239], [9.1901444, 45.4633234], [9.1901294, 45.4633233],
        [9.1901204, 45.4633233]]
LINK = [[9.190308, 45.4633239], [9.1903065, 45.4632203], [9.1902873, 45.4632187], [9.1901463, 45.4632223],
        [9.190123, 45.4632215], [9.1901294, 45.4633233], [9.1901444, 45.4633234], [9.190308, 45.4633239]]
FRONT = [[9.1904596, 45.4633247], [9.1904599, 45.4632949], [9.1904606, 45.4632244], [9.1903065, 45.4632203],
         [9.190308, 45.4633239], [9.1903215, 45.463324], [9.1903545, 45.4633241], [9.1904262, 45.4633245],
         [9.1904596, 45.4633247]]


def draw(h):
    s = h.site(90)     # at the pin: along = east, out = south (north is negative out)
    part = h.part

    def B(e0, e1, n0, n1):
        """A box by metres east and north of the pin."""
        return s.box(e0, e1, -n1, -n0)

    p = []
    for ring, (e0, e1) in ((WEST, (-42.9, -26.5)), (EAST, (-9.3, 7.1))):
        # The podium under the balcony, over the whole outline.
        p.append(part(ring, 0, 11.5))
        # The tower of two tiers of tall round arches, to the main cornice and parapet.
        p.append(part(B(e0, e1, -7.4, 19.2), 11.5, 30.4))
        # The low hipped roof behind the parapet.
        p.append(part(B(e0 + 0.6, e1 - 0.6, -6.8, 18.6), 30.4, 31.6, 1.2, 'hipped'))
    # The link to the Palazzo Reale: the colonnaded block against the eastern tower's south face, with the glass box
    # on top, and the low block in front of it.
    p.append(part(LINK, 0, 19.0))
    p.append(part(B(-2.6, 2.6, -17.0, -7.4), 19.0, 21.5))
    p.append(part(FRONT, 0, 7.0))
    # Its mark: one block from the piazza, two tiers of three arches over the podium and its three portals.
    mark = ['##########',
            '#..#..#..#',
            '#..#..#..#',
            '##########',
            '#..#..#..#',
            '#..#..#..#',
            '##########',
            '##########',
            '#.##..##.#',
            '#.##..##.#']
    # Seen from the piazza and the Piazzetta Reale: the camera looks south-south-west, at the north and east faces.
    return {'o': [WEST, EAST, LINK, FRONT], 'p': p, 'v': 200, 'g': mark}
