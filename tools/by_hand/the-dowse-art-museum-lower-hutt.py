"""The Dowse Art Museum, 45 Laings Road, Lower Hutt, New Zealand (opened 1971; a wing for the pataka Nuku Te Whatewha
about 1982; remodelled with a new front onto Dowse Square by Athfield Architects, 2006).

The record's pin sits in the museum's inner light court. OpenStreetMap's way 167957697 "The Dowse Art Museum"
(wikidata Q17049879) is the whole complex, and it matches the Esri World Imagery aerial to about 1 m, so the outline is
kept. The famous side is the long west front on Dowse Square: from the south, a tall box clad in perforated metal
screens, a strip of pale blue glazing, the white entrance box with the museum's mark over a glazed ground floor, and at
the north end the lower white wing lettered THE DOWSE ART MUSEUM.

Sources: OpenStreetMap (outline, no heights); the Esri aerial (a large low hipped roof over the northern half, an open
court at the middle, rooftop plant on the flat entrance box, lower pitched gallery roofs over the southern half with a
hipped centre, a small hipped wing in the notch on the east side); Wikimedia Commons "Dowse art museum.JPG" and "Dowse
Art Museum 2021-09-25.jpg" (both the west front from the square). Published: nothing on heights or plan sizes was
found. Estimated: every height, from people standing on the terrace in the 2021 photograph (the screened box about
11.5 m, the entrance box 10.5 m, the north wing's wall about 7 m) and from the aerial for the roofs behind; the split
of the south half between the screened front and the galleries behind it is read from the aerial.

Frame: h.site(24) at the pin: `along` runs north-north-east up the west front, `out` runs east-south-east into the
building, in metres. The west wall lies at out -24.5, the south wall at along -35 to -39, the north wall at along 33.
"""

LAT, LON = -41.211816, 174.90444


def draw(h):
    s = h.site(24, LAT, LON)
    part = h.part
    box = s.box
    o = [h.mapped['o'][0]] if h.mapped else [s.ring([(33.3, -23.0), (32.8, 15.4), (13.0, 16.0), (13.1, 24.0),
                                                       (4.1, 24.0), (4.2, 15.1), (-35.0, 14.5), (-34.6, -17.2),
                                                       (-38.9, -17.3), (-38.8, -24.5)])]
    p = [
        # North block, the 1971 museum: white walls to the square, a low hipped roof behind the parapet.
        part(box(8, 33.1, -23.8, 15.6), 0, 10.5, 3.5, 'hipped'),
        # White entrance box with the mark, flat roof with plant on it.
        part(box(-6, 8, -24.3, -12), 0, 10.5),
        part(box(-3, 0, -20, -15), 10.5, 12),          # rooftop plant
        # Pale blue glazed strip between the entrance box and the screened box.
        part(box(-8.5, -6, -24.4, -14), 0, 10.0),
        # Tall box behind perforated metal screens, the south half of the west front.
        part(box(-34.8, -8.5, -24.5, -14), 0, 11.5),
        part(box(-38.9, -34.8, -24.5, -17.3), 0, 11.5),
        # Galleries behind it, lower, pitched roofs with a hipped middle.
        part(box(-35, -3, -14, 14.5), 0, 6.5),
        part(box(-27, -9, -8, 8), 6.5, 9.5, 3, 'hipped'),
        # Wings either side of the open light court (along -3..8, out -6..6, left open).
        part(box(-3, 8, -12, -6), 0, 7),
        part(box(-3, 8, 6, 15.2), 0, 7),
        # Small hipped wing in the notch on the east side.
        part(box(4.1, 13.1, 15.1, 24), 0, 7.5, 2.5, 'hipped'),
    ]
    # Its mark: the west front, low lettered wing, white entrance box, screened box with its dots.
    mark = ['....###.###',
            '....#.#.#.#',
            '###.###.###',
            '###.#.#.#.#',
            '###########']
    # Seen from Dowse Square, looking east-south-east at the west front.
    return {'o': o, 'p': p, 'v': 114, 'g': mark}
