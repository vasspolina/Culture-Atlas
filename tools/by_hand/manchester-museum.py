"""Manchester Museum, Oxford Road, Manchester (Alfred Waterhouse, east range 1883-7, opened 1888; extensions by Paul and
Michael Waterhouse 1911-27; the former Dental Hospital, Charles Heathcote and Sons 1908, taken over in 1977; a two-storey
extension by Purcell, opened February 2023).

The museum is the run of buildings on the west side of Oxford Road between the Whitworth Arch and Bridgeford Street. From
south to north, as the Historic England list entries (1271428, 1246283) describe them and the photographs on Wikimedia
Commons show ("The Manchester Museum.jpg" and "Manchester Museum.jpg", both from across Oxford Road to the south-east;
"Manchester Museum exterior 001.jpg", from the south along the pavement; "Manchester Museums Extension Building now Cafe
Muse.jpg", the Dental Hospital face-on):
  - Waterhouse's east range of 1883-7, the museum's first building: a very large rectangular tower with a saddle-back
    roof and an octagonal stair turret at its south end, beside the Whitworth Arch; a four-storey range of seven bays
    north of it, with a red-tiled roof; a turreted gable at its north end, on Coupland Street; a short wing back along
    Coupland Street to the Beyer Building.
  - The archway over the end of Coupland Street, with the bridge behind it that joins old and new (1911-12).
  - The 1912 pavilion: two tall storeys, five bays, an embattled parapet and a steep lead hipped roof with a fleche.
  - A lower two-storey centre of three bays with a gable.
  - The 1927 cross wing: four storeys and an attic under a gable that faces the road, with octagonal turrets at its
    corners and arcaded pinnacles.
  - The former Dental Hospital on the corner of Bridgeford Street: three storeys in banded stone and brick, a slate hipped
    roof and a bowed corner.
The 2023 extension (Exhibition Hall below, South Asia Gallery above; 5,400 sq ft on the ground floor, in green terracotta
over limestone) was built, as Place North West reported the approved plan, in the museum's courtyard facing Coupland
Street. It is placed in the recess OpenStreetMap leaves in its outline there, which the older aerial view shows open
with trees.
Positions are OpenStreetMap's: way 217170609 ("Whitworth Building") for the east range and tower, way 79819877 and its
mapped parts for the buildings north of Coupland Street (the pavilion as its three-level part, the fleche as its small
round part). The rest of the Old Quadrangle (the arch and Whitworth Hall to the south, the Beyer and John Owens
buildings behind) is not part of the museum and is left out, as are the buildings west of the courtyard.
No heights are published. Estimated from the photographs and storey counts: the east range's walls at 19 m and its ridge
at 27 m, its north gable at 28 m; the tower's walls at 34 m and its roof at 42 m; the pavilion's parapet at 13.5 m, its
roof at 21 m and the fleche at 29 m; the centre at 9 m (gable 13 m); the 1927 wing's walls at 20 m, its gable at 27 m and
its turrets at 28.5 m; the Dental Hospital at 16 m (roof 19.5 m); the 2023 extension at 13 m; the courts behind at 12 to
17 m.
`along` runs north up Oxford Road (bearing 332) from the south side of Coupland Street; `out` runs square to it, towards
the road. The frontage lies on out = 0 (the east range on out = 1.3); Coupland Street lies between along = 0 and 12.3.
"""


def draw(h):
    s = h.site(332.03, 53.4661024, -2.2338855)
    part = h.part
    p = []
    # Waterhouse's east range: four storeys under a long red-tiled roof, and the gable with two spirelets at its north end.
    p.append(part(s.box(-36, -8, -17.8, 1.3), 0, 27.0, 8.0, 'gabled'))
    p.append(part(s.box(-8, 0, -17.8, 1.3), 0, 28.0, 8.0, 'gabled'))
    for o in (0.3, -16.8):
        p.append(part(s.circle(-1.0, o, 1.1, 8), 19.0, 31.0, 5.0, 'cone'))
    # Its wing back along Coupland Street to the Beyer Building.
    p.append(part(s.box(-9.1, 0, -29.1, -17.8), 0, 22.0, 5.0, 'gabled'))
    # The south end: the stair hall behind the tower, at the range's height.
    p.append(part(s.box(-52.5, -36, -22.5, -3.1), 0, 26.0, 7.0, 'hipped'))
    # The tower: six stages under a steep saddle-back roof, and its octagonal stair turret on the north-east corner.
    p.append(part(s.box(-52.4, -43.4, -9.0, 5.0), 0, 42.0, 8.0, 'gabled'))
    p.append(part(s.circle(-43.6, 4.6, 2.2, 8), 0, 39.0, 4.0, 'cone'))
    # The archway over the end of Coupland Street, and the bridge behind it that joins the old range and the new.
    p.append(part(s.box(0, 12.3, -11.4, 0), 0, 17.0, 3.5, 'gabled'))
    p.append(part(s.box(1.0, 11.0, -29.1, -11.4), 6.0, 15.0, 3.0, 'gabled'))
    # The 1912 pavilion: two tall storeys, a steep lead hipped roof and the fleche on its ridge.
    p.append(part(s.box(12.3, 27.8, -11.4, 0), 0, 21.0, 7.5, 'hipped'))
    for a in (12.3, 25.8):
        p.append(part(s.box(a, a + 2.0, -1.0, 0), 13.5, 15.0))
    p.append(part(s.circle(18.3, -5.5, 1.0, 8), 21.0, 29.0, 6.0, 'cone'))
    # The lower centre, its gable to the road.
    p.append(part(s.box(27.8, 37.4, -6.0, 0), 0, 13.0, 4.0, 'gabled'))
    # The 1927 cross wing: four storeys and an attic under a gable that faces the road, with octagonal corner turrets.
    p.append(part(s.box(37.4, 47.5, -24.0, 0), 0, 27.0, 7.0, 'gabled'))
    for a in (37.9, 47.0):
        p.append(part(s.circle(a, -0.4, 1.4, 8), 0, 28.5, 4.5, 'cone'))
    # The former Dental Hospital: three storeys under a slate hipped roof, its bowed corner on Bridgeford Street.
    p.append(part(s.box(47.5, 60.6, -21.0, 0), 0, 19.5, 3.5, 'hipped'))
    p.append(part(s.circle(61.2, -4.2, 4.0, 18), 0, 17.0))
    # Behind the front: the galleries along Coupland Street, the red-roofed court range, the yards along Bridgeford Street.
    p.append(part(s.box(12.3, 37.4, -44.0, -11.4), 0, 14.0))
    p.append(part(s.box(27.8, 37.4, -11.4, -6.0), 0, 15.0))
    p.append(part(s.box(37.4, 47.5, -44.0, -24.0), 0, 14.0))
    p.append(part(s.box(12.3, 44.0, -70.0, -44.0), 0, 17.0, 5.0, 'gabled'))
    p.append(part(s.box(44.0, 60.6, -44.0, -21.0), 0, 12.0))
    p.append(part(s.box(44.0, 63.7, -70.0, -44.0), 0, 12.0))
    p.append(part(s.box(60.6, 63.7, -44.0, -28.3), 0, 12.0))
    # The 2023 extension in the courtyard on Coupland Street: limestone below, green terracotta above, a flat top.
    p.append(part(s.box(12.3, 30.0, -96.0, -70.0), 0, 5.0))
    p.append(part(s.box(12.3, 30.0, -96.0, -70.0), 5.0, 13.0))
    # The ground it covers.
    outline = s.ring([(-52.4, 5.0), (-43.4, 5.0), (-43.4, 1.3), (0, 1.3), (0, 0), (60.6, 0), (62.4, -0.7), (65.0, -3.0),
                      (64.0, -6.5), (60.6, -8.1), (60.6, -28.3), (63.7, -28.3), (63.7, -70.0), (30.0, -70.0),
                      (30.0, -96.0), (12.3, -96.0), (12.3, -29.1), (-9.1, -29.1), (-9.1, -17.8), (-36.0, -17.8),
                      (-36.0, -22.5), (-52.5, -22.5)])
    # Its mark on the map: the 1927 wing's gable between its two turrets, as it is seen from across Oxford Road.
    mark = ['#....#....#',
            '#...###...#',
            '##.#####.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##..###..##',
            '##.#####.##',
            '###########']
    # Seen from across Oxford Road, a little from the south: the camera looks west-south-west at the frontage.
    return {'o': [outline], 'p': p, 'v': 250, 'g': mark}
