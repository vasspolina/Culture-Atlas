"""Institute of Modern Art, Brisbane: the ground floor of the Judith Wright Arts Centre, 420 Brunswick Street, on the
corner of Berwick Street, Fortitude Valley.

The IMA is an organisation; the building it stands in is the arts centre it has been a resident of since 2001 (the
IMA's visit page, December 2026: ground floor, entrance on Berwick Street; the state's statement of June 2026 on the
centre's $10 million upgrade, an interior refit now finished, still lists the IMA among its tenants; no move found).
The centre is three buildings joined by COX Architects' conversion of 2001: the former Automatic Bakeries (Walter
Carey Voller, 1913), a two-storey range on Brunswick Street with a three-storey corner tower; behind it, facing
Berwick Street, the Bushells tea factory of the late 1950s, its painted "Bushells Tea" sign still on the parapet, with
the IMA's door under a concrete canopy on its ground floor (Berwick Street falls away from Brunswick Street, so this
floor lies below the Brunswick Street shops); and between the two, Cox's dark brick stair tower with a glass louvred
bay (Brisbane City Council heritage citation 709; Wikipedia; RealTime, 2001).

Seen: photographs of the corner tower and the Brunswick range from across the junction (Flickr, 2021; Wikimedia
Commons "Judith Wright Centre of Contemporary Art.jpg"), of the Brunswick shopfronts, of the IMA entrance, stair tower
and forecourt on Berwick Street (IMA website, Dylan Evans), of the Bushells sign; Esri aerial imagery, read for the
roof layout and for the shadows the higher roofs cast on the lower ones. Published: the storeys (tower three, range
two), the dates, the corner site. Estimated: every height (range parapet 10.5 m, tower cornice 14.5 m and its low
hipped roof, measured against the range on the corner photograph; the Bushells block 15.5 m, from the shadow it casts
on the range, from its ground floor plus three floors and the sign band seen at the IMA door less the fall of Berwick
Street, and because it does not show above the range from across Brunswick Street; the stair tower 19.5 m, seen
standing above the corner tower), the raised middle roof and the plant, the depth of the range (15 m, from the
aerial), the canopy and the awnings. Heights are taken from Brunswick Street. The footprint is OpenStreetMap's (way
244039517, the centre), which the aerial view confirms, save the stair tower, which stands in the notch on Berwick
Street and is drawn as seen. The record's pin is inside the Bushells block, 6 m behind the IMA's facade.
`along` runs up Berwick Street from the corner with Brunswick Street (the building is 62 m long that way); `out`
runs from the Berwick Street side down Brunswick Street into the block, to the far wall at 45 m.
"""

LAT, LON = -27.4595351, 153.0365033   # the corner of Brunswick and Berwick Streets


def draw(h):
    s = h.site(42, LAT, LON)
    part = h.part
    outline = s.ring([(0.0, 0.0), (14.0, 0.0), (14.1, 11.5), (61.9, 11.4), (62.0, 44.9), (0.1, 45.1)])
    p = []
    # The corner tower of 1913: three storeys, a bracketed cornice and a low hipped roof, piers at its two street corners.
    p.append(part(s.box(0, 14.0, 0, 11.0), 0, 14.5))
    p.append(part(s.box(0.3, 13.7, 0.3, 10.7), 14.5, 16.5, 2.0, 'hipped'))
    p.append(part(s.box(0, 1.4, 0, 1.4), 14.5, 16.9))
    p.append(part(s.box(0, 1.4, 9.6, 11.0), 14.5, 16.5))
    # The two-storey range along Brunswick Street, its parapet on the street front.
    p.append(part(s.box(0, 15.0, 11.0, 45.0), 0, 9.8))
    p.append(part(s.box(0, 0.6, 11.0, 45.0), 9.8, 10.6))
    # The lift room on its roof, just behind the corner tower.
    p.append(part(s.box(5.0, 9.0, 11.5, 14.5), 9.8, 11.8))
    # The Bushells block on Berwick Street, the IMA on its ground floor; its roof raised over the middle; plant.
    p.append(part(s.box(15.0, 62.0, 11.5, 45.0), 0, 15.5))
    p.append(part(s.box(35.0, 44.0, 12.5, 42.0), 15.5, 17.5))
    p.append(part(s.box(45.0, 51.0, 25.0, 31.0), 15.5, 17.3))
    p.append(part(s.box(20.0, 24.0, 30.0, 34.0), 15.5, 16.8))
    # Cox's stair tower of 2001 in the notch on Berwick Street, with its glass bay towards the street.
    p.append(part(s.box(14.0, 20.5, 6.0, 11.5), 0, 19.5))
    p.append(part(s.box(15.2, 19.3, 4.6, 6.0), 4.0, 18.5))
    # The IMA's concrete canopy over its door, and the shop awnings on the two street fronts of the old bakery.
    p.append(part(s.box(20.5, 35.0, 8.3, 11.5), 3.8, 4.8))
    p.append(part(s.box(-3.0, 0, 0, 45.0), 3.4, 3.7))
    p.append(part(s.box(0, 14.0, -3.0, 0), 3.4, 3.7))
    return {
        'o': [outline],
        'p': p,
        'v': 80,
        'g': [
            '.#....#....',
            '#######....',
            '#.#.#.#....',
            '#######....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#..#..#.',
            '###########',
        ],
    }
