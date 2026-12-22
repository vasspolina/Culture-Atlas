"""Pushkinskaya-10 Art Centre, St Petersburg: the artists' commune that took over the emptied tenement house at
Pushkinskaya ulitsa 10 in 1989 and, since the house was rebuilt, is entered from Ligovsky prospekt 53 through the
arch of that street building and a covered passage into the courtyard. Nineteenth-century courtyard tenement, architect
not established here.

The record is an organisation (Free Culture society, 14 venues, about 40 studios); by the organisation rule it is
drawn as the building it occupies: the Pushkinskaya 10 house, OSM relation 955028 (outer way 61485517, courtyard way
61485523), a closed perimeter block about 105 m by 80 m around one long courtyard, with light wells cut into its
north and south sides, plus the narrow courtyard wing 10 lit. Zh (OSM way 114541173) on its east end, where OSM puts
the art centre's node (5844613928, with its Wikidata link) and where Wikidata's coordinates fall. The street building
Ligovsky 53 (OSM way 61485529), whose arch is the way in, is not drawn. The front on Pushkinskaya is now also used by
offices and a hotel; the whole house is drawn, as the organisation rule draws the building, not the rented share.

Sources: OSM ways 61485517, 61485523, 114541173 (outlines, no heights); ru.wikipedia "Пушкинская, 10 (арт-центр)";
photographs seen: the courtyard (lidenz.com, 2019): plastered yellow walls of six storeys of windows, a blank
firewall with a mural, a low red-brick shed; the entrance porch in the courtyard (Commons, Muziy SPb 2010 3381 and
Pushkinskaya 10 .jpg): a one-storey gabled porch before a five- to six-storey yellow wing; the street arch at
Ligovsky 53 (Commons, Muziy SPb 2010 3383). No aerial view was seen.
Published: none of the heights. Estimated: the house 21 m to the eaves (six storeys of about 3.4 m), drawn flat
because its roof runs round a courtyard; the Zh wing at 17 m (five storeys; no photograph confirms it).

No metre frame: every part reuses the OSM corners directly, as [lon, lat]. The camera looks north-west from the
Ligovsky side, where the art centre's wing is (v = 300).
"""

OUTER = [[30.3574265, 59.9298161], [30.3573944, 59.9297569], [30.3573571, 59.9296883], [30.3573381, 59.9296533], [30.3572876, 59.9295605], [30.3572147, 59.9294221], [30.3571569, 59.9293123], [30.3571492, 59.9292976], [30.357156, 59.9292876], [30.3571634, 59.9292776], [30.3573069, 59.9292582], [30.3575475, 59.9292248], [30.3575688, 59.9292644], [30.3574524, 59.9292801], [30.3574706, 59.929314], [30.3577858, 59.9292723], [30.3577491, 59.9291985], [30.3578961, 59.9291786], [30.35793, 59.9292523], [30.3581261, 59.9292269], [30.3580883, 59.9291528], [30.3581714, 59.9291408], [30.3581785, 59.9291569], [30.3582424, 59.9291464], [30.3582739, 59.9292071], [30.358388, 59.9291927], [30.3583914, 59.9291855], [30.358442, 59.9291787], [30.3584524, 59.929185], [30.3584995, 59.9291804], [30.3585204, 59.9291859], [30.358529, 59.9291984], [30.358536, 59.9292108], [30.3585489, 59.9292108], [30.3585595, 59.9292072], [30.3585125, 59.9291127], [30.3587534, 59.9290834], [30.3587796, 59.9291314], [30.3588033, 59.9291281], [30.3588101, 59.9291475], [30.3587957, 59.9291547], [30.3588261, 59.9292128], [30.3588658, 59.9292887], [30.3588992, 59.9293504], [30.3589219, 59.9293959], [30.3589426, 59.9294389], [30.3588792, 59.929446], [30.3588983, 59.9294805], [30.3589615, 59.9294737], [30.3590068, 59.9295571], [30.3587693, 59.9295908], [30.3587475, 59.9295499], [30.3586811, 59.9295583], [30.3586491, 59.9295623], [30.358661, 59.9295907], [30.3586414, 59.9295907], [30.3586072, 59.92957], [30.3585267, 59.9295811], [30.3585375, 59.9296059], [30.3585222, 59.9296077], [30.3585019, 59.9295849], [30.3583489, 59.9296018], [30.3583523, 59.9296147], [30.3582181, 59.9296312], [30.3582083, 59.9296228], [30.358139, 59.9296301], [30.3581794, 59.9297064], [30.3580266, 59.9297279], [30.3579867, 59.9296522], [30.3577011, 59.9296904], [30.3576852, 59.9296849], [30.3576664, 59.929655], [30.3576526, 59.9296573], [30.3576543, 59.9296604], [30.3576139, 59.9296668], [30.3576576, 59.9297465], [30.3577546, 59.9297328], [30.3577725, 59.9297642], [30.3574265, 59.9298161]]
COURT = [[30.3575903, 59.9295683], [30.3575684, 59.9295223], [30.3575296, 59.9294414], [30.3585873, 59.9293122], [30.3586011, 59.9293106], [30.3586149, 59.9293089], [30.3586209, 59.9293211], [30.3586499, 59.9293805], [30.3586768, 59.9294357], [30.3586598, 59.9294378], [30.3586472, 59.9294393], [30.3586187, 59.9294427], [30.358596, 59.9294454], [30.3575903, 59.9295683]]
ZH = [[30.3587539, 59.9290672], [30.3587765, 59.9291031], [30.358817, 59.9290968], [30.3588233, 59.9291068], [30.3588678, 59.9290999], [30.3589418, 59.9292142], [30.3590422, 59.929378], [30.3591685, 59.9293583], [30.3591261, 59.9292907], [30.3590631, 59.9291891], [30.3590141, 59.9291122], [30.3589652, 59.9290343], [30.3587539, 59.9290672]]


def draw(h):
    p = [
        # The house: a six-storey perimeter block round its courtyard, roof drawn flat.
        [[OUTER, COURT], 0, 21.0, 0, 'flat', None, 0],
        # Courtyard wing 10 lit. Zh on the Ligovsky side, where OSM and Wikidata put the art centre.
        h.part(ZH, 0, 17.0),
    ]
    mark = [
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###.....###',
        '#.#.###.#.#',
        '###.#.#.###',
        '#.#.#.#.#.#',
    ]
    return {'o': [OUTER, COURT, ZH], 'p': p, 'v': 300, 'g': mark}
