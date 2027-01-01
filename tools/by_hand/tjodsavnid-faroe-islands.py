"""Tjóðsavnið, the National Museum of the Faroe Islands: the exhibition building at Brekkutún 6, Hoyvík.

From the museum's own photograph of the building ("Brekkutun.jpg", in its article on the search for a new
store, tjodsavnid.fo), taken from the field below its east side: one long, low, flat-roofed hall in pale
cladding with bands of windows and the museum's round emblem on the wall. The plan is OpenStreetMap's outline,
which carries the museum's name: 22 by 72 m, the long sides facing east and west; the Esri aerial view shows
the same flat roof. The height, about 6.5 m, is read from the photograph against the van parked at the south
end. `along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 62.0319, -6.7649)
    ring = s.ring([(10.8, -48.9), (7.9, 23.5), (-14.3, 22.6), (-12.2, -31.7), (-11.5, -49.8)])
    mark = ['...........',
            '###########',
            '#.####...##',
            '###########',
            '###########']
    # Seen from the field on the east, as in the photograph: the camera looks west at the long wall.
    return {'o': [ring], 'p': [h.part(ring, 0, 6.5)], 'v': 270, 'g': mark}
