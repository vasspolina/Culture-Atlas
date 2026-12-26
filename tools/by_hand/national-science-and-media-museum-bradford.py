"""National Science and Media Museum, Bradford: the concrete drum of a theatre begun in the 1960s and never finished, opened as
the National Museum of Photography, Film and Television in 1983, and the curved glass front added with the rebuilding of
1997-99 (Wikipedia, which names no architect).

The museum fills the north end of a larger block. The ice rink and the office tower (47 m) behind it, on the same
base, and the library and its tower to the east are other buildings and are left out, so the drum ends at the line where
OpenStreetMap divides them.

The outline is OpenStreetMap's. Heights are measured on the Environment Agency's 1 m lidar surface model, above the forecourt
(109.3 m): the drum 20.7 m, the glass front and the east wing 14 to 15 m, the plant room 23 m. The curve of the drum and the
lines of the roofs were read from it and from Esri's aerial picture. Checked against photographs of the front from the north
and north-east (University of Bradford, Art Fund, Creative Tourist, ADC Journal) and one from before the glass front
(Sheffield Hallam University's SHIMMER), which shows the drum's great framed window, still visible above the glass. The
thickness of the parapet and the size of that window are estimated. `along` runs with the front, west to east (bearing
120.5), `out` runs back from it.
"""


def draw(h):
    s = h.site(120.5, 53.790556, -1.755556)
    b, r, part = s.box, s.ring, h.part
    front = [(-74.9, -2.8), (-70.4, -5.2), (-66.0, -7.0), (-61.4, -8.6), (-56.0, -9.9), (-50.0, -10.5), (-44.0, -10.4), (-38.0, -9.5), (-32.5, -7.6),
             (-27.5, -4.8), (-23.2, -1.4)]
    inner = [(a * 0.985 - 0.7, o + 1.6) for a, o in front]
    glass = [(-56.7, -9.3), (-53.4, -14.7), (-48.2, -15.2), (-43.9, -15.4), (-38.4, -14.8), (-35.1, -14.1), (-31.2, -13.3), (-27.0, -13.8), (-23.7, -14.9),
             (-20.9, -16.6), (-18.3, -18.1)]
    p = [
        # The drum: its body up to the sunken roof, then the curved wall standing above it.
        part(r(front + [(-23.2, 17.6), (-75.0, 17.6)]), 0, 16.6),
        part(r(front + inner[::-1]), 16.6, 20.7),
        # The roofs inside the curve: a high strip at each end, the auditorium roof rising in steps to the back, the plant room.
        part(r([(-74.9, -2.8), (-70.4, -5.2), (-66.0, -7.0), (-63.4, -7.8), (-63.4, 17.6), (-75.0, 17.6)]), 16.6, 20.6),
        part(r([(-32.0, -7.4), (-27.5, -4.8), (-23.2, -1.4), (-23.2, 17.6), (-32.0, 17.6)]), 16.6, 20.5),
        part(b(-59.0, -36.4, -7.4, 1.6), 16.6, 18.0),
        part(b(-59.0, -36.4, 1.6, 6.6), 16.6, 18.8),
        part(b(-59.0, -36.4, 6.6, 10.4), 16.6, 19.4),
        part(b(-59.0, -36.4, 10.4, 17.6), 16.6, 20.8),
        part(b(-63.4, -59.0, 4.2, 17.6), 16.6, 23.0),
        part(b(-36.6, -32.0, -5.6, 1.2), 16.6, 21.4),
        # The frame of the old great window, above the glass front.
        part(b(-53.0, -51.8, -11.4, -9.0), 14.6, 19.0),
        part(b(-34.8, -33.6, -10.0, -7.4), 14.6, 19.0),
        part(r([(-53.0, -11.4), (-44.0, -11.6), (-33.6, -9.8), (-33.6, -8.0), (-44.0, -9.8), (-53.0, -9.6)]), 18.0, 19.0),
        # The glass front: bulging at the west, curving in past the doors, then out to a point; the entrance drums.
        part(r(glass + [(-18.1, 0.0), (-23.2, 0.0), (-23.2, -1.4)] + front[4:10][::-1]), 0, 14.6),
        part(r([(-18.3, -18.1), (-18.1, -22.7), (-9.1, -17.1), (-1.6, -10.7), (-1.6, 0.0), (-18.1, 0.0)]), 0, 14.4),
        part(s.circle(-29.6, -14.2, 1.7, 14), 0, 3.0),
        part(s.circle(-23.6, -15.8, 1.7, 14), 0, 3.0),
        # The east wing and the higher strip against the drum.
        part(b(-18.1, -1.6, 0.0, 29.5), 0, 14.1),
        part(b(-23.2, -17.4, -1.4, 17.8), 0, 16.4),
        part(b(-17.4, -15.4, -14.0, 17.8), 14.1, 15.2),
    ]
    outline = r([(-75.1, 17.6), (-23.2, 17.6), (-18.5, 18.3), (-17.7, 29.5), (-1.5, 29.6), (-1.6, -10.7), (-9.1, -17.1), (-18.1, -22.7), (-18.3, -18.1),
                 (-20.9, -16.6), (-23.7, -14.9), (-27.0, -13.8), (-31.2, -13.3), (-35.1, -14.1), (-38.4, -14.8), (-43.9, -15.4), (-48.2, -15.2), (-53.4, -14.7),
                 (-56.7, -9.3), (-61.4, -8.4), (-67.0, -6.6), (-70.4, -5.2), (-73.3, -3.7), (-74.8, -2.8)])
    # From the road: the drum on the right with its framed window, the glass front running out to the left.
    mark = ['.....####..',
            '...########',
            '..##....###',
            '..#.....###',
            '########.##',
            '#.#.#.#.###',
            '########.##',
            '#.#.#.#.###',
            '########.##',
            '#.#.#.#.###']
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
