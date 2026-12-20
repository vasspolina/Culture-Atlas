"""The Light, Aykley Heads, Durham (the former Durham Light Infantry Museum and Durham Art Gallery, 1968-69; remodelled
and extended by NORR for Durham County Council, opened 22 August 2026).

The record stands for the art centre in the former DLI Museum building, OpenStreetMap way 27332047 "The Light"
(old_name "The Durham Light Infantry Museum & Durham Art Gallery", wikidata Q113015102), edited in November 2026 after
the reopening. The pin sits on it. After the rebuild the building reads as one long box: a glazed ground floor
with brise-soleil fins along the south front, recessed under an upper storey clad in pale panels, and a band of dark
standing-seam metal above that, set back a little. Beside the entrance on the east end the ground floor is dark
brick. OpenStreetMap places the main entrance at the south-east corner, and the paved walk runs along the south front.

Sources: OpenStreetMap way 27332047 for the outline, which is rectilinear: 42 by 30 m, with a small bay 6.6 by 8.2 m
on the west end. Photographs seen: the venue's press image on blooloop.com (the south-east corner from the forecourt,
May to August 2026) and Cultured North East's photograph of the same corner during the fit-out. Published: the
project doubled the floor area, with gallery ceilings up to 5 m in the extension (press reports). Estimated from the
photographs, against the door height: ground floor 4.5 m, pale upper storey to 9.5 m, dark band to 11.5 m. Also
estimated: the ground floor's 1.2 m recess under the upper storey on the south front, and the dark band's 0.6 m setback.
The west bay is drawn as one storey because no photograph shows it.

Frame: h.site(294) at the south-east corner of the outline (54.7841501, -1.5807612): `along` runs west-north-west
along the south front, `out` runs north-north-east into the building, in metres.
"""

LAT, LON = 54.7841501, -1.5807612

# The outline from OpenStreetMap way 27332047, in (along, out).
OUTLINE = [(0, 0), (24.4, -0.1), (40.3, -0.1), (40.3, 6.5), (46.9, 6.5), (47.0, 14.7), (41.9, 14.7), (42.0, 30.1),
           (0.1, 30.3), (0, 4.0)]
MAIN = [(0, 0), (40.3, 0), (40.3, 6.5), (42.0, 6.5), (42.0, 30.1), (0.1, 30.3)]

GROUND, UPPER, TOP = 4.5, 9.5, 11.5
RECESS, SETBACK = 1.2, 0.6


def draw(h):
    s = h.site(294, LAT, LON)
    part = h.part
    p = [
        # glazed ground floor, recessed under the upper storey along the south front
        part(s.ring([(0, RECESS), (40.3, RECESS), (40.3, 6.5), (42.0, 6.5), (42.0, 30.1), (0.1, 30.3)]), 0, GROUND),
        # brick entrance bay at the east end, flush with the upper storey
        part(s.box(0, 6.0, 0, 8.0), 0, GROUND),
        # pale panelled upper storey over the whole main block
        part(s.ring(MAIN), GROUND, UPPER),
        # dark metal band, set back
        part(s.ring([(SETBACK, SETBACK), (40.3 - SETBACK, SETBACK), (40.3 - SETBACK, 6.5 + SETBACK),
                     (42.0 - SETBACK, 6.5 + SETBACK), (42.0 - SETBACK, 30.1 - SETBACK),
                     (0.1 + SETBACK, 30.3 - SETBACK)]), UPPER, TOP),
        # the single-storey bay on the west end
        part(s.box(40.0, 47.0, 6.5, 14.7), 0, GROUND),
    ]
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 345,
        'g': [
            '...........',
            '###########',
            '###########',
            '#.........#',
            '#......##.#',
            '#......##.#',
            '#.........#',
            '###########',
            '.#.#.#.#.##',
            '.#.#.#.#.##',
            '###########',
        ],
    }
