"""Dundee Contemporary Arts, 152 Nethergate, Dundee (Richard Murphy Architects, competition won July 1996, opened
19 March 1999).

The building is L-shaped in plan, on a site that falls three storeys from Nethergate down to Greenmarket (architect's
project page). One arm is the brick warehouse of the former Macleans garage, reused and raised: a long block that runs
south-west to north-east along the Greenmarket side, four brick storeys under a set-back glazed and copper-clad top
storey and one shallow overhanging roof. The other arm runs up the slope behind St Andrew's RC Cathedral to a narrow
frontage on Nethergate, where the entrance sits under an angled canopy beside a curved white rendered wall. The café
and foyer are at the inside corner of the L, opening west onto a terrace.

Sources: OpenStreetMap way 29062609 "Dundee Contemporary Arts" (the outline, kept as it is; no heights), the
neighbouring cathedral (way 43282593) and the streets around it. Photographs seen: e-architect's "dca_ext" (café
glazing beside the brick warehouse with the copper storey and clerestory above), "dca_prow" (the Nethergate entrance:
curved white wall, canopy, cathedral roof behind), "dca_ext78" and "dca_ext76" (the south-west corner: four brick
storeys, the set-back copper and glass storey, the overhanging low-pitched roof and a copper-clad rise behind it).
Published: the plan form, the three-storey fall, the reused garage. Estimated from the photographs (storeys of about
3.5 m): the brick block 14 m, its top storey to 17.5 m and the roof to 19 m above Greenmarket. The Nethergate arm is
drawn 11 m (it stands on higher ground), and the entrance block 8 m with a canopy at about 6 m. Each part stands on
its own ground: the model has no slope.

Frame: h.site(39) at the pin: `along` runs north-east, with the long Greenmarket front, `out` runs south-east, towards
Greenmarket. The pin (56.457156, -2.974652) is inside the outline, in the long block.
"""

OUTLINE = [(-2.9750223, 56.4567439), (-2.9745163, 56.4570853), (-2.9743615, 56.4571897), (-2.9750062, 56.4574832),
           (-2.9750997, 56.4575258), (-2.975164, 56.4574823), (-2.9750585, 56.4573986), (-2.9750973, 56.4573826),
           (-2.9751335, 56.4573678), (-2.9750934, 56.4573324), (-2.9749299, 56.4571881), (-2.9748567, 56.4571235),
           (-2.9750816, 56.456965), (-2.9752541, 56.4568435)]


def draw(h):
    s = h.site(39)
    part = h.part
    o = [[list(p) for p in OUTLINE] + [list(OUTLINE[0])]]
    p = []
    # The long block: the old garage's brick walls, four storeys.
    p.append(part(s.box(-50.2, 14.3, -7.1, 11.3), 0, 14))
    # The set-back top storey of glass and copper, held back from the south-east face.
    p.append(part(s.box(-49.8, 14.0, -7.1, 9.6), 14, 17.5))
    # The one shallow roof over it, with wide eaves.
    p.append(part(s.box(-51.0, 15.0, -8.0, 10.6), 17.5, 19, 1.3, 'gabled'))
    # The copper-clad rise behind the roof at the south-west end.
    p.append(part(s.box(-44.0, -36.0, -6.0, 3.0), 17.5, 20.5, 2.0, 'hipped'))
    # The arm behind the cathedral, up the slope to Nethergate (it stands three storeys higher).
    p.append(part(s.ring([(14.4, -7.1), (14.6, -36.0), (5.3, -36.4), (2.4, -37.2), (-0.3, -37.9), (-1.8, -33.5),
                          (-8.0, -15.5), (-10.7, -7.5)]), 0, 11))
    # Clerestory over the foyer at the inside corner.
    p.append(part(s.box(-9.0, 13.0, -14.0, -7.1), 11, 12.5))
    # The entrance block on Nethergate: curved white wall, then the canopy.
    p.append(part(s.ring([(14.6, -36.0), (14.7, -47.3), (8.4, -47.3), (5.3, -36.4)]), 0, 8))
    p.append(part(s.box(6.0, 15.0, -50.5, -44.0), 5.8, 6.4))
    return {
        'o': o,
        'p': p,
        'v': 129,
        'g': [
            '.#########.',
            '###########',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
        ],
    }
