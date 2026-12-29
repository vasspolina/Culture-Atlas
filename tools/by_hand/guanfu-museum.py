"""Guanfu Museum, Beijing: Ma Weidu's private museum, three two-storey wings with steep roofs round a garden court.

The long west wing joins a north and a south wing; the court is open to the east. A round glass bay stands out from the
north wing over a glazed gallery, and a small pavilion over an arcade from the west wing. From the museum's own
photograph of the court (guanfumuseum.org.cn), which shows the bay, the north wing and part of the west wing, and Esri's
satellite picture, which gives the wings, the ridges, the bay and the court. OpenStreetMap maps the whole walled plot as
one square; the wings are set inside it. The street side was not seen in a photograph. The heights are estimated from the
storeys in the photograph: eaves about 8 m, ridges about 12.5 m. The sheds south of the museum and the lean-tos at the
end of the south wing are left out.
`along` runs east-north-east (77.6 degrees), `out` runs south.
"""


def draw(h):
    s = h.site(77.6, 40.0058, 116.5281)
    p = [
        # The west wing, with the north and south wings running into it.
        h.part(s.box(-21, -4, -35, 26), 0, 12.5, 4.5, 'hipped'),
        h.part(s.box(-12.5, 23.5, -35, -22.4), 0, 12.5, 4.5, 'gabled'),
        h.part(s.box(-12.5, 14, 14.8, 26), 0, 12.3, 4.3, 'gabled'),
        # The glazed gallery along the north wing, and the round glass bay under its own roof.
        h.part(s.box(-4, 23.5, -22.4, -19.6), 0, 4.3),
        h.part(s.circle(10.5, -20.6, 3.9, 28), 0, 10.6, 2.6, 'mansard'),
        # The arcade in front of the west wing, and the room above it.
        h.part(s.box(-4, 2.6, -14.5, -6.5), 0, 4.3),
        h.part(s.box(-4, 1, -14.5, -6.5), 4.3, 8, 1.6, 'hipped'),
    ]
    o = s.ring([(-21, -35), (23.5, -35), (23.5, -19.6), (-4, -19.6), (-4, -14.5), (2.6, -14.5), (2.6, -6.5), (-4, -6.5), (-4, 14.8),
                (14, 14.8), (14, 26), (-21, 26)])
    mark = ['.......##..',
            '......####.',
            '.....######',
            '..#########',
            '.####.#####',
            '.####.#####',
            '.#.#.#.....',
            '.#.#.######',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    return {'o': [o], 'p': p, 'v': 320, 'g': mark}
