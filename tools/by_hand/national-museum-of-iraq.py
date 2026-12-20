"""National Museum of Iraq (the Iraq Museum), Al-Salhiya, Baghdad (Werner March; the collection moved in 1966).

A two-storey ring of gallery wings around courts, about 210 m by 220 m, with a gateway on the street front in the
form of an Assyrian city gate: two crenellated towers flanking an arched passage guarded by lamassu. OpenStreetMap
maps the complex as one multipolygon (relation 1242962, "Iraq Museum") with three inner courts, and Esri aerial
imagery shows that outline is right; it is kept here and stood at 11 m (two gallery storeys, estimated). The modern
entrance pavilion at its south corner (the stone box with the Nabu statue, Commons "Iraq National Museum.jpg",
geotagged there) is split off at 10 m with its round roof light. The gate is drawn from two Commons photographs
(001126-IraqMuseum-IMG_8269-2.jpg, frontal and geotagged on the street south of the west block, and
"Almathaf al-watani al-iraqi 01"): its widths and heights are estimated from the replica lamassu (about 4.4 m) and
the proportions in those views, towers about 20 m, the bay between them 15 m, the lower side blocks 15 m. Where the
gate sits along the west block's south front is taken from the photograph's geotag, within some metres. The
separate polygonal hall east of the complex is not tagged as the museum and is left out.
No dimension here is published except the 45,000 m2 site area; every height is an estimate.
`along` runs east-south-east (bearing 105) along the street front; `out` runs south-south-west, toward the street.
The south front of the west block is at out = 160.
"""

BODY = [[44.3853313, 33.3278506], [44.3852742, 33.3276789], [44.3845199, 33.3278558], [44.3845514, 33.3279536], [44.3845121, 33.3279627], [44.3846824, 33.3284651], [44.3847258, 33.3284537], [44.3847554, 33.3285463], [44.3847108, 33.3285553], [44.3848132, 33.3288530], [44.3848567, 33.3288427], [44.3848817, 33.3289152], [44.3848370, 33.3289253], [44.3849646, 33.3293183], [44.3850169, 33.3293077], [44.3850549, 33.3294260], [44.3850090, 33.3294333], [44.3850831, 33.3296279], [44.3852788, 33.3295773], [44.3852169, 33.3293932], [44.3856456, 33.3292925], [44.3857056, 33.3292784], [44.3857493, 33.3294085], [44.3853990, 33.3294908], [44.3854463, 33.3296316], [44.3858903, 33.3295244], [44.3856244, 33.3287576], [44.3860013, 33.3286719], [44.3861982, 33.3292827], [44.3859134, 33.3293502], [44.3859543, 33.3294636], [44.3859768, 33.3294586], [44.3863191, 33.3293840], [44.3862129, 33.3290416], [44.3868250, 33.3288935], [44.3866620, 33.3284193], [44.3869156, 33.3283599], [44.3870304, 33.3283287], [44.3869872, 33.3282237], [44.3869806, 33.3282253], [44.3866203, 33.3283083], [44.3866115, 33.3282849], [44.3864643, 33.3283147], [44.3865162, 33.3284706], [44.3866043, 33.3287355], [44.3866338, 33.3288240], [44.3864084, 33.3288763], [44.3862995, 33.3289016], [44.3862697, 33.3288120], [44.3861788, 33.3285386], [44.3856042, 33.3286719], [44.3853688, 33.3279634], [44.3853313, 33.3278506]]
# The entrance pavilion's edge, from where it leaves the body's south-east side round to where it rejoins it.
PAV = [[44.3853688, 33.3279634], [44.3855062, 33.3279292], [44.3855135, 33.3279498], [44.3855760, 33.3279342], [44.3856344, 33.3279579], [44.3856610, 33.3279119], [44.3857167, 33.3278982], [44.3856983, 33.3278457], [44.3857482, 33.3277630], [44.3856603, 33.3277259], [44.3856141, 33.3277065], [44.3855636, 33.3276852], [44.3855131, 33.3277688], [44.3854549, 33.3277815], [44.3854560, 33.3278194], [44.3853313, 33.3278506]]
C1 = [[44.3848950, 33.3285282], [44.3849715, 33.3287551], [44.3854939, 33.3286322], [44.3854175, 33.3284054], [44.3848950, 33.3285282]]
C2 = [[44.3851482, 33.3292470], [44.3856015, 33.3291368], [44.3854796, 33.3287867], [44.3850262, 33.3288969], [44.3851482, 33.3292470]]
C3 = [[44.3853877, 33.3282637], [44.3848270, 33.3284005], [44.3846893, 33.3280064], [44.3852500, 33.3278696], [44.3853877, 33.3282637]]


def draw(h):
    s = h.site(105, 33.329, 44.386)
    part = h.part
    p = [[[BODY, C1, C2, C3], 0, 11.0, 0, '', None, 0]]
    p.append(part(PAV + [PAV[0]], 0, 10.0))
    # Round roof light on the entrance pavilion.
    p.append(part(s.circle(-13, 136, 3.2, 24), 10.0, 12.2, 2.2, 'dome'))
    # The Assyrian gate on the street front of the west block, centred at along = -68.
    c = -68.0
    o0, o1 = 149.0, 162.0
    for side in (-1, 1):
        # towers, crenellated tops left out
        t0, t1 = sorted((c + side * 5.5, c + side * 14.5))
        p.append(part(s.box(t0, t1, o0, o1 + 0.5), 0, 20.0))
        # lower side blocks
        b0, b1 = sorted((c + side * 14.5, c + side * 20.5))
        p.append(part(s.box(b0, b1, o0, o1 - 1.0), 0, 15.0))
    # the bay between the towers, over the arched passage
    p.append(part(s.box(c - 5.5, c + 5.5, o0, o1 - 1.5), 0, 15.0))
    mark = ['...........',
            '#.#.....#.#',
            '###.....###',
            '###.#.#.###',
            '###########',
            '###########',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###']
    # Looking north-north-east at the gate from the street.
    return {'o': [BODY[:-1] + PAV[1:], C1, C2, C3], 'p': p, 'v': 15, 'g': mark}
