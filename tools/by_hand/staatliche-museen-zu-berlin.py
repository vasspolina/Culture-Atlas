"""Staatliche Museen zu Berlin: the seat of its Generaldirektion, Stauffenbergstrasse 41, Berlin-Tiergarten, a short
walk west of the Kulturforum.

The record is the museum organisation, not one museum; its pin falls on its head office. That is the Villa (Palais)
Gontard, a listed sandstone town villa of 1908 (Berlin monument list 09050390), the general directorate's seat since
1969/70, between two white rendered office wings of the later twentieth century, which OpenStreetMap maps with it as one
group and names, on the north wing, "Staatliche Museen zu Berlin Generaldirektion". The pin (52.509463, 13.364562) lies
on that north wing.

Sources: OpenStreetMap's six mapped parts (outlines, heights 6 to 17 m, materials, roofs), taken as they are; three
photographs of the street front on Wikimedia Commons (files "09050390 Berlin Tiergarten, Stauffenbergstrasse 41
001-003"): a five-bay sandstone front of raised ground floor and two tall storeys, a central bay rising into a curved
gable, a steep red-tiled mansard roof with three wide and two narrow dormers, a white wing with a sandstone plinth and
a flat top at about the villa's eaves to its south, and a white wing with a grey metal roof to its north.
Published: the date (1908), the address, the use. Estimated: the villa's eaves at 12.5 m and roof top at 17 m (OSM's
17 m, read against the photographs: the cornice lies at about 12.5 m on a 20 m wide front), the curved gable to 14.5 m;
the wings' heights as OSM gives them (14, 15, 11 and 6 m), the north wing's metal roof drawn as a 3 m mansard.

`along` runs north-north-east (bearing 16) up Stauffenbergstrasse along the street front, from the villa's south corner
(along = 0); `out` runs east-south-east, square to it, into the block (out = 0 on the street line).
"""

LAT, LON = 52.5092137, 13.3642666   # the villa's south front corner, on the street line

# The six mapped parts, as OpenStreetMap draws them ([lon, lat]).
VILLA = [(13.3643449, 52.509383), (13.3643275, 52.5093464), (13.3642782, 52.5092388), (13.3642666, 52.5092137),
         (13.3643984, 52.5091897), (13.3644152, 52.5092267), (13.3644593, 52.5093237), (13.3644633, 52.5093325),
         (13.3644317, 52.5093373), (13.364444, 52.5093652)]
SOUTH_WING = [(13.3646114, 52.5091523), (13.3645707, 52.5091595), (13.3644559, 52.5091785), (13.3643984, 52.5091897),
              (13.3642666, 52.5092137), (13.3642476, 52.5091765), (13.3641763, 52.509014), (13.3642134, 52.5090078),
              (13.364516, 52.508957), (13.3645225, 52.508956)]
SOUTH_STRIP = [(13.3642032, 52.5089861), (13.3645045, 52.5089329), (13.364516, 52.508957), (13.3642134, 52.5090078)]
REAR = [(13.3644559, 52.5091785), (13.3644728, 52.5092167), (13.3644152, 52.5092267), (13.3644593, 52.5093237),
        (13.3645452, 52.5093086), (13.3645774, 52.5093127), (13.3645927, 52.509347), (13.3646919, 52.5093314),
        (13.3647007, 52.5093278), (13.3647081, 52.509322), (13.3647117, 52.5093149), (13.3647114, 52.5093079),
        (13.3647049, 52.5093013), (13.3646965, 52.5092972), (13.3646863, 52.5092956), (13.3646753, 52.5092962),
        (13.3646362, 52.5092094), (13.3645955, 52.509216), (13.3645707, 52.5091595)]
LINK = [(13.3645707, 52.5091595), (13.3645955, 52.509216), (13.3646362, 52.5092094), (13.3646114, 52.5091523)]
NORTH_WING = [(13.3643449, 52.509383), (13.3643583, 52.5094126), (13.3644232, 52.5095552), (13.3647574, 52.5094968),
              (13.3646919, 52.5093314), (13.3645927, 52.509347), (13.3646151, 52.5094044), (13.3644744, 52.5094287),
              (13.364444, 52.5093652)]


def ring(pts):
    r = [[x, y] for x, y in pts]
    return r + [r[0]]


def draw(h):
    s = h.site(16, LAT, LON)
    part = h.part
    p = []

    # The villa: sandstone front block under a steep tiled mansard roof.
    p.append(part(ring(VILLA), 0, 17, 4.5, 'mansard'))
    # The central bay's curved gable, rising out of the roof's front slope (bay about 6 m wide, centre of the front).
    p.append(part(s.box(7.0, 13.0, 0.0, 1.6), 12.5, 14.5, 2.0, 'round'))
    # The white wings either side and behind.
    p.append(part(ring(SOUTH_WING), 0, 14))
    p.append(part(ring(SOUTH_STRIP), 0, 11))
    p.append(part(ring(REAR), 0, 15))
    p.append(part(ring(LINK), 0, 6))
    p.append(part(ring(NORTH_WING), 0, 14, 3, 'mansard'))

    o = [ring(VILLA), ring(SOUTH_WING), ring(SOUTH_STRIP), ring(REAR), ring(LINK), ring(NORTH_WING)]

    # Its mark: the villa front, mansard roof with dormers, the curved gable over the central bay.
    mark = ['...........',
            '..#######..',
            '.##.#.#.##.',
            '.####.####.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # The street front faces west-north-west onto Stauffenbergstrasse: the camera looks east-south-east.
    return {'o': o, 'p': p, 'v': 106, 'g': mark}
