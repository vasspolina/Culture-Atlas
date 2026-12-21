"""San Jose Museum of Art, 110 South Market Street, San Jose: the Old Post Office (Willoughby J. Edbrooke, 1892, in
Greystone Quarry sandstone, Richardsonian Romanesque; the clock tower lost its steeple in the 1906 earthquake and was
rebuilt with a flat top about 1908; later the city library, the museum since 1969) and the New Wing behind it along
West San Fernando Street (Skidmore, Owings & Merrill, opened 1991, 45,000 sq ft).

OpenStreetMap maps the building as a relation (9566144) with good parts, several carrying heights that read as
surveyed (the tower 26.53 m), but the Old Post Office itself carries no height and its outline is
one irregular ring under a single hipped roof. The massing was read from two photographs: the corner of Market and San
Fernando (Preservation Action Council of San Jose, landmark page), showing the square flat-topped clock tower at the
corner, the round turret with its conical slate roof beside it, the hipped slate roofs and the gabled entrance bay on
San Fernando; and a panorama of the San Fernando front (PCAD), showing the wing as a stone block with a low barrel
vault set back behind its parapet, and the entrance between the two.

Published: the tower 26.53 m and the wing's crown 15.89 m (OpenStreetMap heights), the dates and the wing's area. Plan
positions come from the mapped outline and parts (simplified to 0.35 m). Estimated from the photographs: the Old Post
Office's eaves 11 m and ridges 16 m, the turret 12 m with its cone to 16.5 m, the entrance bay's gable 14 m, the
wing's parapet 12 m (in the panorama its front, in the plane of the tower's front, stands level with the Old Post
Office's eaves; OpenStreetMap gives 15.89 m to every wing part, read here as the crown of the barrel vault). The lift
block at 19 m behind the Old Post Office, the lower link (8.5 m) and the court in the wing's north band (7.5 m) are
kept at their mapped heights.

`along` runs east-north-east (bearing 59), with West San Fernando Street; `out` runs south-south-east, towards that
street, so the San Fernando fronts are at out = 17 to 20, the Market Street front of the Old Post Office at along = -35,
and the wing runs from along = -2 to 36.5. The pin stands on the wing, just behind the link.
"""

EAVE = 11.0
RIDGE = 16.0
WING = 12.0          # the wing's parapet, from the panorama (OpenStreetMap: 15.89, the vault's crown)
VAULT = 15.89


def draw(h):
    s = h.site(59, 37.33367, -121.89004)
    part = h.part
    outline = s.ring([
        (-33.1, -17.5), (-19.4, -17.4), (-19.4, -16.7), (-5.8, -16.6), (-5.9, -5.9), (-1.6, -5.9), (-1.6, -7.5),
        (-0.9, -7.5), (-0.9, -10.3), (-1.8, -10.3), (-1.7, -16.4), (36.3, -16.2), (36.2, -10.0), (35.7, -10.0),
        (35.7, -7.2), (36.6, -7.2), (36.5, 8.4), (35.5, 8.4), (35.5, 11.2), (36.4, 11.2), (36.3, 17.3), (-1.8, 17.1),
        (-1.8, 12.7), (-8.8, 12.7), (-8.8, 13.8), (-13.0, 13.8), (-13.0, 19.7), (-19.0, 19.7), (-19.8, 21.8),
        (-21.7, 23.0), (-23.4, 23.1), (-25.1, 22.3), (-26.1, 21.0), (-26.5, 19.4), (-33.0, 19.3), (-32.9, 13.7),
        (-34.9, 13.7), (-34.8, 1.7), (-33.2, 1.7)])
    p = []
    # The Old Post Office: the main hipped block on Market Street, the lower back range, the range to San Fernando.
    p.append(part(s.box(-33.1, -15.3, -17.5, 13.8), 0, RIDGE, RIDGE - EAVE, 'hipped'))
    p.append(part(s.box(-15.3, -5.9, -17.5, -6.4), 0, 14.5, 3.5, 'hipped'))
    p.append(part(s.box(-15.3, -8.7, 1.7, 13.8), 0, 15.0, 4.0, 'hipped'))
    # The gabled entrance bay on San Fernando, and the bay on Market.
    p.append(part(s.box(-13.0, -8.8, 12.0, 19.7), 0, 14.0, 3.0, 'gabled'))
    p.append(part(s.box(-34.9, -33.0, 1.7, 13.7), 0, EAVE))
    # The clock tower, flat-topped since its rebuilding, and the round turret beside it.
    p.append(part(s.box(-32.9, -25.2, 11.3, 19.4), 0, 26.53))
    p.append(part(s.circle(-23.2, 19.4, 3.7, 24), 0, 16.5, 4.5, 'cone'))
    # The link behind the Old Post Office, as mapped: two levels, the main link, a lift block.
    p.append(part(s.box(-20.1, -15.3, -4.1, 1.6), 0, 8.53))
    p.append(part(s.ring([(-10.8, -4.0), (-10.8, -3.4), (-8.7, -3.4), (-8.7, 1.7), (-15.3, 1.7), (-15.3, -4.1)]),
                  0, WING))
    p.append(part(s.box(-10.8, -6.6, -6.4, -3.4), 0, 19.01))
    # The New Wing: the band on San Fernando with the entrance, the vaulted middle, the north band round a court.
    p.append(part(s.ring([(-5.9, -5.9), (-1.6, -5.9), (-1.7, 8.2), (35.5, 8.4), (35.5, 11.2), (36.4, 11.2),
                          (36.3, 17.3), (-1.8, 17.1), (-1.8, 12.7), (-8.8, 12.7), (-8.7, -3.4), (-6.6, -3.4),
                          (-6.6, -6.0)]), 0, WING))
    p.append(part(s.box(-1.7, 36.5, -7.5, 8.3), 0, VAULT, VAULT - WING, 'round'))
    p.append(part(s.ring([(-0.9, -7.5), (-0.9, -10.3), (-1.8, -10.3), (-1.7, -16.4), (4.7, -16.4), (4.7, -7.5)]),
                  0, WING))
    p.append(part(s.ring([(12.0, -7.5), (12.0, -16.3), (36.3, -16.2), (36.2, -10.0), (35.7, -10.0), (35.7, -7.2)]),
                  0, WING))
    p.append(part(s.box(4.7, 12.0, -11.0, -7.5), 0, WING))
    p.append(part(s.box(4.7, 12.0, -16.4, -14.8), 0, WING))
    p.append(part(s.box(4.7, 12.0, -14.8, -11.0), 0, 7.51))
    return {
        'o': [outline],
        'p': p,
        'v': 335,
        'g': [
            '.###.......',
            '.###.......',
            '.###.......',
            '.###.......',
            '.###.......',
            '.###.#.....',
            '.###.##....',
            '.#########.',
            '##########.',
            '##########.',
            '###########',
        ],
    }
