"""Victory Museum (Central Museum of the Great Patriotic War), Poklonnaya Hill, Moscow (Anatoly Polyansky and others;
built 1986-1995, opened 9 May 1995).

From OpenStreetMap's outline of the museum (relation 2219994, "Музей Победы") and three photographs on Wikimedia
Commons: the front from high up across Victory Square ("Poklonnaya October 2008.jpg"), the back from the park's main
alley ("Museum of the Great Patriotic War Moscow.jpg") and the ground-floor gallery under a wing ("Museum of the Great
Patriotic War - panoramio.jpg"). The building is a concave arc of two wings, about 18 m deep, centred on the Victory
Monument obelisk (the outline's front and back arcs fit circles of 155.6 m and 173.7 m round it), with a square block
about 84 m a side behind the middle that carries a low dome with a spire. Published: the four storeys, the dome's
15 m spire. Estimated from the photographs, scaled by the outline: the wings about 21 m with their open gallery of
piers about 7 m high, the end pavilions about 25 m, the square block about 25 m, the drum to about 31 m, the dome
about 52 m wide rising to about 45 m, the spire's top about 60 m. The dome's place (the middle of the square block)
is read from the two views, not published.
`along` runs from the obelisk out along the museum's axis (bearing 235, towards the southwest); `out` runs square to
it, towards the northwest wing. The arc's centre is the obelisk.
"""


OUTLINE = [[37.504506, 55.73213], [37.504796, 55.7321], [37.504728, 55.731904], [37.504709, 55.731716],
           [37.504747, 55.731537], [37.504824, 55.731371], [37.504933, 55.731204], [37.505081, 55.731043],
           [37.505243, 55.730909], [37.505475, 55.730768], [37.505726, 55.73065], [37.505978, 55.730554],
           [37.506265, 55.730475], [37.506566, 55.730418], [37.506899, 55.73039], [37.506876, 55.730224],
           [37.506511, 55.730256], [37.506178, 55.73032], [37.505853, 55.730405], [37.505545, 55.73051],
           [37.505276, 55.730648], [37.504883, 55.730501], [37.504839, 55.730533], [37.504716, 55.730484],
           [37.504579, 55.730438], [37.504706, 55.730334], [37.503613, 55.729897], [37.50286, 55.73052],
           [37.503963, 55.730951], [37.50408, 55.730854], [37.504234, 55.730911], [37.50441, 55.73098],
           [37.504368, 55.73102], [37.504675, 55.731133], [37.504541, 55.731323], [37.504461, 55.731509],
           [37.504428, 55.731712], [37.504442, 55.731919], [37.504506, 55.73213]]


def draw(h):
    s = h.site(235, 55.731773, 37.507197)      # at the obelisk, the arc's centre
    part = h.part
    r_in, r_out = 155.6, 173.7                  # the wings' front and back, from the outline
    a0, a1 = -48.0, 48.5                        # where the arc ends: southeast, northwest
    p = []
    # The wings: an open gallery of piers on the ground (the solid back part only), then the full depth above it.
    p.append(part(s.arc(0, 0, r_in + 6.0, r_out, a0 + 4, a1 - 4, 40), 0, 7.0))
    for d0, d1 in ((a0 + 4, -10), (-6, 6), (10, a1 - 4)):
        p.append(part(s.arc(0, 0, r_in + 0.6, r_in + 1.6, d0, d1, 12), 0, 7.0))   # the row of piers, as a thin band
    p.append(part(s.arc(0, 0, r_in, r_out, a0 + 4, a1 - 4, 40), 7.0, 21.0))
    # The end pavilions, a little taller, with the sculptures on top.
    p.append(part(s.arc(0, 0, r_in, r_out, a0, a0 + 4, 4), 0, 25.0))
    p.append(part(s.arc(0, 0, r_in, r_out, a1 - 4, a1, 4), 0, 25.0))
    # Behind the middle: the body that joins the arc to the square block, and the square block itself.
    sq = [s.of(OUTLINE[i]) for i in (28, 27, 26, 25)]
    p.append(part(s.ring([(r_out - 2, -33), (sq[0][0], -33), (sq[0][0], 33), (r_out - 2, 33)]), 0, 23.0))
    p.append(part(s.ring(sq), 0, 25.0))
    ca = sum(q[0] for q in sq) / 4
    co = sum(q[1] for q in sq) / 4
    # The drum, the low dome and its spire.
    p.append(part(s.circle(ca, co, 24.0), 25.0, 31.0))
    p.append(part(s.circle(ca, co, 26.0), 31.0, 45.0, 13.5, 'dome'))
    p.append(part(s.circle(ca, co, 2.5, 12), 44.5, 46.5))
    p.append(part(s.circle(ca, co, 1.2, 12), 46.5, 60.0, 13.5, 'cone'))
    o = OUTLINE
    # Its mark: the arc's front, the gallery of piers under it, the dome and spire behind.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '..#######..',
            '#.#######.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from Victory Square: the camera looks southwest past the obelisk at the concave front.
    return {'o': [o], 'p': p, 'v': 235, 'g': mark}
