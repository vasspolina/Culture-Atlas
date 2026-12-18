"""National History Museum of Romania, Bucharest: the former Palace of the Post (Palatul Postelor), Calea Victoriei 12
(Alexandru Savulescu, 1894 to 1900).

OpenStreetMap maps the palace closely in plan, a trapezoid about 89 m on Calea Victoriei and 102 m deep with a ring of
light wells round a central hall, and draws its two domes and many roof pieces as parts, but all at one height of 8 m.
Here the mapped outline is kept (copied below, since the build overwrites assets/buildings) and the massing is drawn
from photographs (the Calea Victoriei front head on and from both ends, a side street; Wikimedia Commons) and from
aerial imagery. Published (Romanian Wikipedia): a basement, ground floor and two upper floors; a portico of ten Doric
columns over steps the length of the front; the two end volumes raised and each under a dome. Plan positions come from
the mapped outline and parts (dome rings 13.5 m across, four small cupolas round each). All heights are estimates from
the photographs: wings to 18 m, the street ranges to 21 m, the Calea Victoriei range between the pavilions to 22 m, the
pavilions to 25 m, the ribbed domes to 32 m and their lanterns to 34.5 m; the hipped block on the north wing and the
star-roofed hall in the middle are from the aerial view.

`along` runs north-north-east up Calea Victoriei from the south-west corner of the palace; `out` runs east-south-east,
into the block. The front is out = 0 (the portico line out = 3); the back, on the east street, out = 102. The north and
south sides are skewed, so the plan widens from 89 m at the front to about 124 m at the back.
"""

OUTLINE = [
    [[26.097053,44.431214],[26.097037,44.431153],[26.097028,44.431155],[26.097013,44.431103],
     [26.097087,44.43109],[26.09709,44.431095],[26.09717,44.431082],[26.097168,44.431076],[26.09723,44.431068],
     [26.097227,44.431055],[26.097551,44.430949],[26.097542,44.430935],[26.097594,44.430917],
     [26.097599,44.430923],[26.097782,44.430863],[26.097779,44.430857],[26.097818,44.430844],
     [26.097826,44.430856],[26.098165,44.430744],[26.098186,44.430743],[26.098209,44.43075],
     [26.098224,44.430764],[26.098238,44.430813],[26.098249,44.430813],[26.098271,44.43088],
     [26.098259,44.430884],[26.09828,44.430949],[26.098266,44.430953],[26.098326,44.431171],
     [26.098342,44.431169],[26.098425,44.431416],[26.098406,44.431421],[26.098474,44.431628],
     [26.098483,44.431628],[26.098499,44.431677],[26.098512,44.431674],[26.098534,44.431745],
     [26.09852,44.431747],[26.098534,44.431804],[26.098524,44.43182],[26.098503,44.431829],[26.098481,44.431832],
     [26.098193,44.431841],[26.098194,44.431852],[26.09814,44.431853],[26.098139,44.431841],
     [26.097851,44.431852],[26.097852,44.431863],[26.097795,44.431866],[26.097794,44.431855],
     [26.097499,44.431865],[26.097496,44.431824],[26.097472,44.431825],[26.09748,44.431853],
     [26.097422,44.431861],[26.097419,44.431854],[26.097307,44.431871],[26.097308,44.431878],
     [26.097245,44.431888],[26.09723,44.431834],[26.097239,44.431832],[26.097221,44.431771],
     [26.097212,44.431773],[26.097198,44.431718],[26.097232,44.431711],[26.097096,44.431264],
     [26.09706,44.431269],[26.097046,44.431216],[26.097053,44.431214]],
    [[26.097619,44.431277],[26.097642,44.431349],[26.097577,44.431359],[26.097529,44.431198],
     [26.097678,44.431148],[26.097698,44.431179],[26.097741,44.431165],[26.097735,44.43116],
     [26.097927,44.431096],[26.097931,44.431103],[26.097977,44.431088],[26.097954,44.431051],
     [26.098092,44.431008],[26.098104,44.431045],[26.098093,44.431048],[26.098121,44.431143],
     [26.098133,44.431141],[26.098149,44.431196],[26.098115,44.431202],[26.098124,44.431233],
     [26.098132,44.431232],[26.098189,44.431426],[26.098182,44.431427],[26.098189,44.431452],
     [26.098223,44.431447],[26.098242,44.431507],[26.09823,44.431509],[26.09826,44.431597],[26.098273,44.431595],
     [26.098286,44.431634],[26.098179,44.431637],[26.098176,44.4316],[26.098122,44.431602],[26.098122,44.431608],
     [26.097838,44.431618],[26.097836,44.431611],[26.097785,44.431615],[26.097788,44.431655],
     [26.097667,44.43166],[26.097628,44.431527],[26.097694,44.431517],[26.097714,44.43159],[26.098151,44.431523],
     [26.098056,44.431209],[26.097619,44.431277]],
]


def draw(h):
    s = h.site(12, 44.431103, 26.097013)
    part = h.part
    p = [[OUTLINE, 0, 18.0, 0, '', None, 0]]

    # The north and south street ranges follow the skewed sides; along of each side at a given out.
    def north(o):
        return 88.6 + 0.153 * o

    def south(o):
        return -0.204 * o
    p.append(part(s.ring([(south(18), 18), (south(18) + 16, 18), (south(87) + 16, 87), (south(87), 87)]), 0, 21.0))
    p.append(part(s.ring([(north(18) - 14, 18), (north(18), 18), (north(87), 87), (north(87) - 14, 87)]), 0, 21.0))
    # The east range, on the back street.
    p.append(part(s.ring([(south(87), 87), (north(87), 87), (north(102.5), 102.5), (south(102.5), 102.5)]), 0, 20.0))
    # The Calea Victoriei range between the pavilions, behind the portico.
    p.append(part(s.box(19, 70, 3, 20), 0, 22.0))
    # The two end pavilions, each with its ribbed dome, lantern and four small cupolas.
    for a0, ca, co in ((0, 8.5, 9.4), (70.5, 79.0, 9.8)):
        p.append(part(s.box(a0, a0 + 18.5, 0, 18.5), 0, 25.0))
        p.append(part(s.circle(ca, co, 6.75, 24), 25.0, 32.0, 7.0, 'dome'))
        p.append(part(s.circle(ca, co, 1.6, 12), 32.0, 34.5, 1.5, 'dome'))
        for da, do in ((-6, -6.5), (6.8, -6.3), (-6.1, 6.5), (6.8, 6.7)):
            p.append(part(s.circle(ca + da, co + do, 1.1, 10), 25.0, 28.0, 1.5, 'dome'))
    # On the north wing, the raised hipped block and the north-east corner block.
    p.append(part(s.ring([(north(51) - 22, 51), (north(51), 51), (north(73), 73), (north(73) - 22, 73)]), 0, 24.0, 5.0, 'hipped'))
    p.append(part(s.ring([(north(79) - 22, 79), (north(79), 79), (north(102.5), 102.5), (north(102.5) - 22, 102.5)]), 0, 24.0, 3.5, 'hipped'))
    # The round turret at the south-east corner.
    p.append(part(s.circle(south(100) + 3, 99.5, 3.0, 16), 0, 24.0, 3.0, 'dome'))
    # The central hall under its star roof, and its link to the front range.
    p.append(part(s.box(29, 65, 43, 79), 0, 21.0, 7.0, 'pyramidal'))
    p.append(part(s.box(37, 56, 37, 43), 0, 12.0))
    # Its mark: the Calea Victoriei front, the colonnade between the two domed pavilions.
    mark = ['.#.......#.',
            '###.....###',
            '###.....###',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Calea Victoriei, looking east-south-east at the portico.
    return {'o': OUTLINE, 'p': p, 'v': 102, 'g': mark}
