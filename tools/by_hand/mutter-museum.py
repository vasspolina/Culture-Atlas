"""Mütter Museum, in the College of Physicians of Philadelphia, 19 South 22nd Street (Cope & Stewardson, 1907 to 1909;
a later wing to the south-east).

The museum fills a two-storey galleried room in the north-east of the College's building, so the building drawn is the
College's. It is two tall storeys of red brick with limestone trim, flat-roofed behind a balustrade, and is known from
its west front on 22nd Street. That front has three large upper windows and a Doric entrance in the middle, with the
gates and fence in front of it.

Sources: OpenStreetMap way 333714500 "College of Physicians of Philadelphia" (no heights), whose outline is used as it
is; Cope & Stewardson's plan of 1908 and the 1909 plaster model (Commons "College of Physicians 02" and "03"); Commons
photographs "College of Physicians 1.JPG" and "College of Physicians of Philadelphia - IMG 7249" (the 22nd Street front),
"IMG 7238" (from 22nd Street looking north-east along the garden side), and the Esri World Imagery aerial (flat roofs,
the skylight over Mitchell Hall). Published: two storeys; Mitchell Hall 71 by 48 ft; the rotunda 30 ft (Wikipedia).
Estimated from the photographs, scaled by the entrance door and steps: the front block's cornice at about 14.6 m and
its balustrade at 16 m; the garden-side range behind it about 2 m lower (it steps down in IMG 7238); the east range and
the south-east wing (red brick, plainer, not on the 1908 plan) at the heights they show there. Every height is an
estimate. The aerial is offset about 5 m east of OpenStreetMap here; the outline follows OpenStreetMap, as the street
map does.

Frame: h.site(10.3) at the pin: `along` runs north up 22nd Street (the city grid's bearing), `out` runs east, away from
the street, in metres. The 22nd Street front is at out = -9.6, from along -13.7 to 10.3, with its corner bays set back
about 1 m; the lot runs back to out = 40.7 at Van Pelt Street.
"""

LAT, LON = 39.95328, -75.17655
BEARING = 10.3

# The outline as OpenStreetMap maps it, in (along, out) of the frame.
OUTLINE = [(-35.0, 27.1), (-15.9, 27.0), (-16.0, 8.3), (-18.3, 8.3), (-18.3, -7.9), (-13.7, -7.9), (-13.7, -9.5),
           (10.3, -9.6), (10.4, -8.5), (15.7, -8.6), (15.8, 8.4), (13.6, 8.4), (13.7, 26.0), (16.0, 26.0), (16.1, 37.2),
           (3.2, 37.3), (3.2, 40.7), (-9.3, 40.8), (-9.3, 39.4), (-12.1, 39.4), (-12.2, 37.0), (-34.9, 37.0)]


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []

    def walls(a0, a1, o0, o1, base, top, w=0.45):
        """A balustrade or parapet: four thin walls round a roof."""
        for box in ((a0, a1, o0, o0 + w), (a0, a1, o1 - w, o1), (a0, a0 + w, o0 + w, o1 - w), (a1 - w, a1, o0 + w, o1 - w)):
            p.append(part(s.box(*box), base, top))

    # The front block on 22nd Street, Mitchell Hall over the entrance floor: the main face and its set-back corner bays.
    def front(d=0.0):
        """The block's plan, its walls pushed out by d on the three street and garden sides."""
        return s.ring([(-18.3 - d, -7.9 - d), (-13.7 - d, -7.9 - d), (-13.7 - d, -9.6 - d), (10.3 + d, -9.6 - d),
                       (10.3 + d, -8.5 - d), (15.8 + d, -8.5 - d), (15.8 + d, 8.4), (-18.3 - d, 8.4)])
    p.append(part(front(), 0, 14.0))
    # The cornice, a little wider than the walls, and the balustrade round the roof.
    p.append(part(front(0.4), 14.0, 14.6))
    w = 0.45
    for box in ((-18.3, -13.7, -7.9, -7.9 + w), (-13.7, 10.3, -9.6, -9.6 + w), (10.3, 15.8, -8.5, -8.5 + w),
                (-13.7 - w, -13.7, -9.6, -7.9), (10.3, 10.3 + w, -9.6, -8.5),
                (-18.3, -18.3 + w, -7.9, 8.4), (15.8 - w, 15.8, -8.5, 8.4), (-18.3, 15.8, 8.4 - w, 8.4)):
        p.append(part(s.box(*box), 14.6, 16.0))
    # The skylight over Mitchell Hall (71 by 48 ft), seen on the aerial.
    p.append(part(s.box(-7.0, 4.4, -4.6, 4.2), 14.6, 15.6, 0.8, 'hipped'))
    # The entrance: the Doric doorcase and its entablature stand forward of the wall, with the steps before it.
    p.append(part(s.box(-5.2, 1.2, -10.5, -9.6), 0, 6.6))
    p.append(part(s.box(-3.8, -0.2, -12.2, -10.5), 0, 1.2))
    # The belt course at the top of the entrance floor, round the front block.
    p.append(part(front(0.2), 6.6, 7.1))

    # Behind it, the range on the garden side: the rotunda and stair between two reading rooms, about 2 m lower.
    p.append(part(s.box(-16.0, 13.6, 8.4, 26.0), 0, 12.2))
    p.append(part(s.box(-16.3, 13.6, 8.4, 26.0), 12.2, 12.8))
    walls(-16.2, 13.6, 8.4, 26.0, 12.8, 13.9)
    # The east range on Van Pelt Street (the library stacks of 1908), with its small projections to the east.
    east = s.ring([(-16.0, 26.0), (16.1, 26.0), (16.1, 37.2), (3.2, 37.3), (3.2, 40.7), (-9.3, 40.8), (-9.3, 39.4),
                   (-12.1, 39.4), (-12.2, 37.0), (-16.0, 37.0)])
    p.append(part(east, 0, 12.8))
    walls(-16.0, 16.1, 26.0, 37.2, 12.8, 13.6, 0.35)
    # The later wing that runs south into the garden, plainer red brick.
    p.append(part(s.box(-35.0, -16.0, 27.0, 37.0), 0, 11.5))

    o = s.ring(OUTLINE)
    # Its mark: the 22nd Street front, the balustrade, three tall windows over the doorcase.
    mark = ['#.#.#.#.#.#',
            '###########',
            '###########',
            '#.........#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '#...#.#...#',
            '###########']
    # Seen from 22nd Street to the south-west, looking a little north of east at the front and the garden side.
    return {'o': [o], 'p': p, 'v': 80, 'g': mark}
