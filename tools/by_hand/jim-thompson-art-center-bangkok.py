"""Jim Thompson Art Center, 10/1 Soi Kasemsan 2, Bangkok (design qua: Malina Palasthira, John Erskine and Titinart
Thumchuchaorat; built about 2018 to 2021 on the old car park of the Jim Thompson House; opened November 2021).

This is the art centre's new building, not the teak houses of the Jim Thompson House museum, which stand across the
garden wall to the north. The pin stands inside the art centre's outline. The building is an L of galleries set on a
podium of automated car parking: a south wing (Gallery 1) and an east range along the street holding the lobby,
stairs and offices, with Gallery 2 as a box held out over a planted terrace in the court the L makes; the court opens
north-west towards the roofs of the Jim Thompson House and the older Henry B. Thompson Building (four storeys, to the
west, not part of this drawing). The street front faces east onto the soi: a concrete pier at the south end, a bay of
coloured fins over the car entrance with a recessed top storey behind a ledge, a brick-clad box held out over a glazed
ground floor at the north end, and a narrow concrete and glass strip beside it.

Sources: OpenStreetMap's outline (way 1147659014, "Jim Thompson Art Center"), taken as it is; ArchDaily's project page
(photographs of the street front; site plan, ground and third floor plans, sections 01 and 03), which give the L, the
court, the parking podium and the floating Gallery 2. Published: the floor area (3,800 m2), the L plan, the court and
the car park beneath. Estimated: every height. The total of about 21 m is read from the street photograph (frontage
25 m from the outline) and from section 01 against the four-storey Henry B. Thompson Building; the podium and terrace
at 7.5 m and Gallery 2 at 12 to 20.5 m are read from section 03; the brick box from 6 to 21 m and the ledge of the
recessed top storey at 17 m from the photograph. Wing widths are read from the third floor plan scaled onto the outline.

`along` runs north by east (bearing 10), along the street front; `out` runs east by south, towards the soi, so the
street front is at out = 15.6 and the west side at out = -15.6; the south side is at along = -10.1 and the north side
at along = 14.8. The court (west of out = -3.6, north of along = 5.4 to 7.6) lies outside the outline.
"""

TOP = 21.0        # galleries and the street range
PODIUM = 7.5      # the car park and the court terrace
LEDGE = 17.0      # the ledge in front of the recessed top storey


def draw(h):
    s = h.site(10)
    part = h.part
    outline = s.ring([(5.4, -15.6), (-10.1, -15.6), (-10.1, 15.6), (14.8, 15.6), (14.8, -3.6), (7.6, -3.6),
                      (7.6, -11.9), (5.4, -11.9)])
    p = []
    # The parking podium, on the whole outline.
    p.append(part(outline, 0, PODIUM))
    # Gallery 1: the south wing.
    p.append(part(s.box(-10.1, 3.8, -15.6, 4.1), PODIUM, TOP))
    # The planted terrace roof under Gallery 2 is the podium; Gallery 2 floats above it.
    p.append(part(s.box(6.1, 14.8, -3.6, 4.1), 12.0, 20.5))
    # The street range, south to north.
    p.append(part(s.box(-10.1, -7.3, 4.1, 15.6), 0, TOP + 0.8))          # the concrete pier at the south end
    p.append(part(s.box(-7.3, 4.0, 4.1, 15.0), 0, LEDGE))                # the bay of fins over the car entrance
    p.append(part(s.box(-7.3, 4.0, 4.1, 13.5), LEDGE, TOP))              # the recessed top storey
    p.append(part(s.box(4.0, 12.8, 4.1, 14.8), 0, 6.0))                  # the glazed ground floor
    p.append(part(s.box(4.0, 12.8, 4.1, 15.6), 6.0, TOP))                # the brick box
    p.append(part(s.box(12.8, 14.8, 4.1, 15.2), 0, TOP))                 # the concrete and glass strip
    return {
        'o': [outline],
        'p': p,
        'v': 280,
        'g': [
            '###########',
            '#.....#####',
            '#.....#.###',
            '#.#.#.#.###',
            '#.#.#.#####',
            '#.#.#.##.##',
            '#.#.#.#####',
            '#.#.#.#####',
            '#.#.#.#####',
            '##.........',
            '##.###...##',
        ],
    }
