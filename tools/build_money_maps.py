"""Build assets/money-maps.json, the data behind money-maps.html.

For each record in institutions.json this reads who funds it (the funding text, funder_links,
flags, Epstein and WikiLeaks records) into a short list of nodes and edges, and links records that
name the same funder. Funders are read out of free text, so a name can be split or grouped wrongly;
the record itself stays the authority. Nothing is fetched and nothing is added to the records.

Run from anywhere:  python3 tools/build_money_maps.py
"""
import json,re,collections,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=os.path.join(ROOT,'institutions.json')
OUT=os.path.join(ROOT,'assets','money-maps.json')
d=json.load(open(SRC,encoding='utf-8'))
# A record whose Epstein tie is written only in its notes ("Epstein link · Crown Princess Mette-Marit: ...") has no
# epstein_records; the person is read from that note, so the map names who links the space, not "Jeffrey Epstein".
def epstein_of(x):
    if x.get('epstein_records'): return x['epstein_records']
    out=[]
    for part in re.split(r"\s+\|\s+",(x.get('other_findings') or '').strip()):
        m=re.match(r"^Epstein link\s*·\s*([^:·]+?):\s*(.+)$",part,re.S)
        if m and m.group(1).strip().lower()!='jeffrey epstein': out.append({'person':m.group(1).strip(),'summary':m.group(2).strip(),'status':'documented'})
    return out
# The whole record, never cut: what it shows, the tie, and what happened, which is where a denial or the person's own
# account sits. A person's card shows this beside the space's name, so a cut there drops the response mid-sentence.
def epstein_text(e):
    return ' '.join(s for s in ((e.get('summary') or '').strip(),(e.get('tie') or '').strip(),(e.get('consequence') or '').strip()) if s)
GOV=re.compile(r"\b(dcms|statutory|grant-in-aid|ministry|ministerio|ministère|government|govt|council|state|city|municipal|municipality|federal|national endowment|lottery|lotto|culture fund|cultural affairs|department|commission|agency|region|regional|province|provincial|county|kommune|länder|land |bund|crown|canton|cantonal|kanton|generalitat|junta|comune|commune|gemeente|ayuntamiento|municipio|prefecture|diputaci[oó]n|treasury|european union|\bEU\b|creative europe|arts council|heritage fund|canada council|ville de|stadt|gemeente|prefecture|republic|embassy|consulate|parliament|senate|congress)\b",re.I)
FOUND=re.compile(r"\b(foundations?|funds?|fonds|fondation|fondazione|stiftung|fundación|trusts?|family|philanthrop\w*|endowments?|society|friends|patrons?|board|trustees?|donors?|bequest|legacy|charit\w*|institute|association)\b",re.I)
GENERIC=set(x.lower() for x in """Admissions Admission Tickets Ticket Donations Donation Memberships Membership Sponsorship Sponsors Sponsor Visitors Earned income Individual donors Grants Grant Revenue Public funding Private donors Private funding Corporate sponsors Retail Shop Events Rentals Fundraising Income Budget Operating budget Endowment Mostly Mainly Plus Also Other Others Various Several Some Many Free Funding Support Supported Founded""".split('\n')[0].split())
GENERIC|={'admissions','tickets','donations','memberships','sponsors','visitors','earned income','individual donors','private donors','public funding','ticket sales','retail','shop','events','income','budget','endowment','revenue','grants'}
PREFIX=re.compile(r"^(?:paid for by|paid by|funded (?:mainly |mostly |largely |directly |primarily |partly |chiefly |principally |wholly |entirely |jointly |largely |in part )?by|financed (?:mainly |mostly |largely |directly |primarily |partly )?by|supported (?:mainly |mostly |largely |directly |primarily |partly |principally )?by|funding (?:comes )?from|mainly|mostly|largely|plus|also|and|with|including|sponsors include|sponsors:|sponsored by|backed by|run by|owned by|operated by|founder|donors? include)\s+",re.I)
# The letters before a dollar sign are part of the sum: 'C$99,000' had left 'BC Arts Council C' and 'DBS S' as funders (26 Dec 2026).
MONEY=re.compile(r"(?:\b(?:US|A|C|CA|AU|NZ|S|NT|HK|CI|EC|Bds|R|J|TT|BZ|FJ)\$|\bB/\.|\bRs\.?|\bMK|[$£€¥₩₹₺₽₪]|CHF|JPY|RON|DKK|SEK|NOK|AUD|CAD|NZD|BRL|MXN|INR|CNY|RMB|KRW|PLN|CZK|HUF|ZAR|TRY|RUB|UAH)\s?\d[\d.,]*\s?(?:[MmBbKk]\b|million|billion|bn|m\b)?",re.I)
SPLIT=re.compile(r",|;|\band\b|\bplus\b|\bwith\b|\bvia\b|\bthrough\b|\bfrom\b| & |\bplus\b|:")
def norm(s):
    s=s.lower(); s=re.sub(r"\b(the|foundations?|funds?|fonds|stiftung|fondation|inc|ltd|llc|plc|co|corp|corporation|group|philanthropies)\b"," ",s); return re.sub(r"[^a-z0-9]","",s)
# Names that are not funders (the free text yields a few), and names that mean the same funder.
JUNK={'created','frank','german','spanish','projectsponsors','friendsassociation','eur','usd','gbp','municipal','triennial','artistrun','foundationcontributing','corporate','founding','privatephilanthropic','publicculturalbody','botdeal','francophonie','cabinet','senate','family','france','poland','namibianlaw','partnerscommittee','departement','christie','sotheby','expenses','culture','members','arts','tourism','501nonprofit','nonprofit','nonprofitassociation','related','founderfunded','selffunded','sports','shne','members','it','brandlicensingpartners','brandlicensing','agnciabrasil','artnewspaper','jakobsondeclinedto','paypal','other','others','public','private','local','national','regional'}
# Fiscal years, percentages, counts and amounts are figures from the funding text, not funders.
JUNK_RE=re.compile(r"(\b(?:says|said|reports|reported|describes|described|wrote|writes)\b|registered charity|subsidiary of|part of |sat on |shows credit|residenc|\bno\. ?\d|\b(19|20)\d\d\b"
                   r"|\bFY\s?\d|\d\s?%|^\d[\d.,]*\+?\s+(?:works|members|individuals|families|for|non-?profit|edition|report|artists|donors|people|employees)\b"
                   r"|^\d|^(?:a|per)\s+year$|\b(?:report|expenses)$|^about\s+\d|\bof it\b|\b(?:EUR|USD|GBP|CHF|NIS|FCFA|JPY|DKK|SEK|NOK|EU)\s?\d"
                   r"|\bcost about$|^the \d+(?:st|nd|rd|th) edition|\b(?:donated|gave|funded its|co-funded|was)\b|^holds\b|\bis an?$|\b[A-Z]\.[A-Z]$|^main partner\b)",re.I)
SUFFIX_RE=re.compile(r"\s+(funds it|support|lead|founding gift|sat on its board|for the prize|as maintainer|media partner|collection|endowment|project grants|grants|bequest|gift|donation|contract|returns|civic environmental agreements|partners?|programme|program|partnership|preservation|civic|own|fortune|also)$",re.I)
LEAD_RE=re.compile(r"^under the (?:non-profit )?",re.I)
ROLE_RE=re.compile(r"\s+as\s+(?:the\s+|an?\s+|its\s+)?[a-z].*$")
# A sum glued to a name ('Intesa Sanpaolo 464k', 'Ministry of Culture 2.9M', 'Enel 600k as a promoter member') is cut off
# at the sum; a number without a unit ('Fonds 21', 'Tequila 1800', 'WDR 3') is part of the name and stays.
TRAIL_SUM_RE=re.compile(r"\s+\d[\d.,]*\s?(?:[kKmMbB]|million|billion|thousand|mn|bn)\b.*$")
ALIAS={'warhol':'andywarhol','andywarholforvisualarts':'andywarhol','nea':'nationalendowmentforarts','canadacouncil':'canadacouncilforarts','nycdcla':'nycdepartmentofculturalaffairs','artscouncilenglandnationalportfolio':'artscouncilengland',
       # Open Society's national and regional foundations and its old names are one network (George Soros).
       'opensocietyinstitute':'opensociety','soros':'opensociety','sorosfoundations':'opensociety','kosovaforopensociety':'opensociety','opensocietyinitiativeforwestafrica':'opensociety','osiwa':'opensociety','mongolianforanopensociety':'opensociety','openinstitute':'opensociety'}  # values are norm() forms
GENERIC_GOV={'city government','state government','regional government','government','ministry of culture','county government','local authority','federal government','regional state',
  # unnamed levels of government stay with their record too: 'Municipal government' had joined every French commune into one funder
  'municipal government','provincial government','canton','departmental government'}
# A funding sentence's verb rides along with the last name in it ("Mondriaan Fund also give", "Ville de Marseille support it",
# "Stadt Wien gives an annual subsidy", "Logos include the National Lottery"): the verb and what follows it are cut off, so the
# name keys with the same funder named elsewhere instead of making a second funder called "...also give" (user, 19 Nov 2026:
# the Beisheim foundation's page was titled from "Beisheim foundations also give").
# A closing "help" goes too: "Indigenous bodies, Air North and Northwestel help" made a second Northwestel, "Northwestel
# help", beside the ledger's (8 Dec 2026).
VERB_TAIL_RE=re.compile(r"\s+(?:also\s+|each\s+|both\s+)?(?:gives?|support(?:s)?(?=\s+(?:it|its|the|in)\b)|fund(?:s)?\s+it|leads?\s+support|takes?\s+gifts?|helps?(?=\s+(?:fund|it|pay)\b|\s*$))\b.*$",re.I)
VERB_LEAD_RE=re.compile(r"^(?:logos|(?:prize |corporate |main |other )?partners|sponsors|funders|supporters)\s+include\s+(?:the\s+)?",re.I)
# The rebuild for the 2,083 spaces of 25 Dec 2026 read their lines the same way and named 'Statens Kunstfond pay for it', 'Zinnia
# Foundation set it up' and 'City of Vienna core funding' as funders. In a name every word that begins with a small letter is a
# particle, a family or a kind of body ('de', 'family', 'municipality'); a small-letter verb, or a word for the money itself, ends it.
TAIL_WORDS="""pay pays paying paid give gives gave giving fund funds funded back backs backed share shares shared sponsor sponsors sponsored support
supports supported help helps helped raise raises raised own owns owned hold holds held set sets put puts lead leads led lend lends lent let lets launched
launch started start began begins created creates made makes joined joins carry carries carried covers covered cover covering cut cuts lists listed list come comes
came brought bring brings went goes go took take takes keep keeps kept left leave became become commissioned contributes contribute contributed co-finance
co-finances co-financed co-funds co-sponsored co-sponsor co-produces co-presents co-owns co-chairs allotted allocated assigned awarded awards agreed announced advised
authorised approved added asks aside assisted bought borrowed budgeted budgets built builds calls called chairs chaired claimed committed completed
completes counts counted declined decided designated developed donated drew earned earns ended ends endowed equipped finances fits follow
follows furnished gets greets guaranteed heads helped-to hired honoured houses hosts host implemented increased inherited initiated initiates inspected invests invested
instituted joins jointly keeps leases looks look maintains maintain made match matches must named names nearly obtained offered offers opened organise organised
organises own overseen owns solicited secured froze directs controls control buys stopped handed deposited part-funds part-finance partnered passed passes plans planned presented presents presenting produced promotes proposed provides
provided publishes ran run runs rebuilt redesigned refused remains renovated rents rent rescued restore restored restores restoring reached sat serves settled
shows show showed shown sit sits sought speaks spends spend spent staffs staged stood subsidise subsidises subsidised subsidize subsidizes supervises supervised
supplies supplied supervise takes told transferred transfers trains treats undertakes won works worked wrote is are was were has have had does did can could may
will would which who whose that where when until while if but not so each alone together about almost nearly too also still later earlier mostly wholly mainly
below above cited money subsidy subsidies subvention subventions donations gifts grant grants grant-in-aid funding appropriation appropriations allocation subsidise deal sponsorship recurrent
unrestricted statutory a year-round as at after before since during by within under over against inside into out up its it their his her our your this these those some
part-owns lets promised pledged approves administers administer accepts appoint appoints authorised redirects replaced returned signed sold sells moved opens""".split()
# ... unless the word belongs to the name in another language ('Bibliothèque a ...'), or the name goes on with a capital after 'by'
# or 'at' ('Kampala by Night'): those few stay whole.
KEEP_WHOLE=re.compile(r"\b(?:President at|Comhairle nan|Vilanova i la|Institut français$|Friends of|Not-for-profit|United States Agency|Made in|Women at|Institute at|Foundation at|School at|College at|Center at|Centre at|University at|Fund at|Trust at)\b")
TAIL_RE=re.compile(r"\s+(?!fund$|fund for\b|grants? agency\b)(?:"+"|".join(sorted({re.escape(w) for w in TAIL_WORDS},key=len,reverse=True))+r")(?=\s|$|[.,;'\u2019]).*$")
EU_RE=re.compile(r"^(?:EU|European Union|European)(?:\s+(?:public|recovery|regional|project|programmes?|structural|shared|cohesion|social|development|repairs|delegation))*$")
# 'Donations', 'Ticket sales', 'One of Spain's national museums', 'Corporate museum of ...': money of the space's own, or the space itself.
NOT_FUNDER=re.compile(r"^(?:(?:average |annual |online |public |private |named |major |main |largest |principal |other |undated |project |start-up |second-phase |very |free |foreign |thai |guest |resident |member )*"
  r"(?:admissions?|donations?|gifts?|grants?|tickets?|ticket sales|contributions?|revenues?|rents?|members?(?:'|\u2019)?|memberships?|artists?(?:'|\u2019)?|artist dues|endowments?|events?|legacies|investments?|repairs?|volunteers?|trading|earned revenues|takings|turnover|"
  r"visitors?|adults|patrons?|donors?|sponsors?|sponsor (?:companies|page)|companies|partners?|supporters|funders?|friends(?:'|\u2019)? (?:fees|scheme)|benefactors|appeals|purchases|restoration|foundations?|money|investment|backers|classes|structural|spending|sales|appropriations|auditors|councillors|founders|galleries|owners?|proceeds|loans|rentals|"
  r"space rentals|room hire|venue hire|studio rents|student fees|shop|book fair|art sales|art purchases|city (?:bonds|purchases|support|transfers|arts|money)|state (?:money|operating|contributions|transfers|core|puts|subsidies|lends|funding)|government (?:operating|subsidies)|federal (?:base|appropriations)|"
  r"culture (?:unit|public)|earthquake repairs|flood repairs|fire insurance|open-house tickets|paid services|net assets|yearly costs|form 990|costs?|core contributors|what|which|that|among|both|all|everyone|he|she|they|used|under|by law|in|for|at|on|of|from|entry|exhibition credits|general tickets|tours?|two (?:projects|owners|heirs)|(?:two|three|four|five|six|eleven|sixteen|twenty-four)(?: (?-i:[a-z][\w-]*))*)\b(?!-)"
  r"(?!\s+(?:(?-i:[A-Z])|of the (?-i:[A-Z])|for (?:the )?(?-i:[A-Z])))"
  r"|(?:one|part|branch|property|volunteers?|sales|members?) of\b|(?:the )?(?:(?:state|national|private|public|civic|corporate|municipal|university|provincial|city|government|regional|self-managed|free)\s+)+(?:\w+\s+)?(?-i:museums?|gallery|theatre|opera|library|studio|festival|art (?:centre|collection)|collection|centre|admission|street|firm|institution|facility|property|art gallery|exhibition|film body|bodies)\b"
  r"|(?:commissioned|conserved|staged|run|runs|chaired|endowed|kept|managed|produced|organised|named|publishes|set up|made possible|carried|houses|fitted|belongs|rebuilt|undated|joint venture|(?:set|principal|main|studio|core|innovation|figures|per|court|declared|original|average|almost|first|paid|based|access|energy|start-up|sons|collection|parliamentary|patronage|wikipedia|kcna|protesters|japanese title|museum of art|museum|more than of government|creative|each|artistic|north koreans?|kim jong un|spokesperson|reports?|mostly|statutory|structural|private|corporate|charity|ivanov|korean|governments|parliament)$|exhibition house|art centre|association of artists|artist-(?:run|initiated)|non-?profit|not-for-profit|in the|in debt|if)\b)",re.I)
# The payer named after such an opening is kept: 'Foundations such as Crespo Foundation', 'Donors to the building include the Ampersand Foundation'.
SUCH_RE=re.compile(r"^.*?\b(?:such as|belongs to|credits name|page shows|private (?:museum|foundation|firm|centre) of(?: the)?(?: (?-i:[a-z][\w-]*))*|(?:museums?|museum group|institution|gallery|theatre|library|property|house) (?:of|in|within|under|subordinate to)(?= (?:the )?(?:Comune|City|Ministry|Ministerio|State of|Free State|\w+['\u2019]s Ministry))|among them|includ(?:e|es|ing)|(?:set up|made possible|endowed|managed|produced|commissioned|chaired|carried|held|run|kept|governed|presented|staged|organised|owned|conserved|fitted out|paid mainly) by)\s+(?:the\s+)?(?=(?-i:[A-Z]))",re.I)
def cut_tail(nm):
    nm=LEAD_RE.sub('',SUCH_RE.sub('',nm))
    nm=re.sub(r"^(?:First|Principal|Main|General|Title|Property)?\s*(?:sponsor|partner|patron|developer|Sponsor|Property developer)\s+(?=[A-Z])","",nm)
    # "Turkey's aid agency TIKA", "Quebec's arts council CALQ", "Germany's KfW": the body's own name is what stands last.
    m=re.match(r"^(?:[A-Z][\w.-]+(?: [A-Z][\w.-]+)*['\u2019]s?|State|French|Dutch|Italian|Spanish|UK|German|Swedish|Paper|Property|Fuel distributor|Power)\s+(?:[a-z][\w-]*\s+)*(?:agency|agencies|institute|fund|council|company|bank|body|directorate|department|railway|group|developer|distributor|utilities)\s+((?!Culture\b|Arts\b)[A-Z].*)$",nm) or re.match(r"^[A-Z]\w+['\u2019]s\s+([A-Z][A-Za-z]*[A-Z][A-Za-z]*|Sida|Fondart)$",nm)
    if m: nm=m.group(1)
    if not KEEP_WHOLE.search(nm):
        # From the second word on, so a name is never cut to nothing.
        m=re.match(r"^\S+",nm)
        if m: nm=nm[:m.end()]+TAIL_RE.sub('',nm[m.end():])
    nm=re.sub(r"\s+(?:core|public|annual|operating|project|regular|municipal|culture public|official|main|cultural|in|of|for|to|on|and|the|a|an|from|with)$","",nm.strip(' .,;-'))
    if EU_RE.match(nm): nm='European Union'
    nm=re.sub(r"['\u2019]s$","",nm); nm=re.sub(r"^Non-profit\s+(?=[A-Z])","",nm)
    nm={'State':'State government','City':'City government','Federal':'Federal government','County':'County government'}.get(nm,nm)
    return '' if NOT_FUNDER.match(nm) or not re.match(r"[^a-zà-ÿ]",nm) else nm
# One word left over from a list or a couple's first name; none of them names a body.
LONE_LABEL=set("""activities agglomeration aisha alan alice allan allies alumni ann anne anton aquarium archivist banks before ben bookstore bought
british canton chinese christine city-run colin communication company conference craft cultural david department design development dick donald dutch
education evelyn exhibitions fans federation fees finnish first flemish folklore friends funding gallery gastronomy governor heritage historical history
humanities index insurance jan jane jenny jonathan josef julia karen land leisure liz lizzie lodging major marc maurice mayor mediterranean ministry
monuments nation nicholas operations peter prince prints privately rat recreation rectorate resident restaurant russian science scientific shops shows
soldiers state-funded swedish swiss tea thomas trust trustees who william wissam zoos kyle giorgio advertising parking merchandise""".split())
NOT_A_FUNDER={w.lower() for w in """Aboriginal art|Adolf Heinrich Schletter's of|Affiliate of the Museum of Modern Art|Albania’s culture|Alfa-Bank the strategic|Amir's patronage|Andrzej Wajda’s Kyoto Prize|Annual December festival|Annual Exhibition|Asbestos removal|Attached to the Louvre|Australia's governments|Aviva's title|BMW Welt page|Barbara Hepworth's St Ives studio|Basic Talks series|Berat’s ethnographic museum|Berliner Zeitung|Beside the Central Zoo|Blast repairs|Bon Pastor Neighbourhood Plan|Brand licence|Bridport Prize writing competition|Building companies working on the estate|Bundestag resolution|CEO of the flavour|CFAO's art award winners|Cambodians enter free|Campus Fund supporters in the top Leader tier|Candiani refurbishment|Casa de las Américas Prize|Cerveteri museums|Chile's culture minis|Club der|Costas|Council R166|Craft Strategy|Cuban state property|Cultural Donations Law|Cyrus|DC sites|Dagmar|Dallas committees|Dalí exhibition|De Nittis's widow|De Standaard|Defense Minister|Denys|Diego Rivera loans|Dorit|E.P.E. The roof|EGP 1|EGP 30 for Egyptian adults|Edith Ruß's|Eduardo Chillida estate in|Egypt's foreign|El Mercurio de Valparaíso|Eli|Emily Folger's|Emma Frye's|Empire of the Seed|Empress Farah Pahlavi's cultural|Etruscan pots|Expo park|Eyal|Finance ministers|Finestre sull'Arte|Finger Lakes|First Horizon Foundation name spaces|First Sight members|First donor|Flanders the rest|Flemish heritage decree|For Zètema's service|Form 990 for Springfield Museums Corporation|Founders Can|French archaeological mission|Fringe tickets|Funding found|Funds tied|General Assembly|Getty Foundation planning|Gifted Art|Glass-House Trust he|Goethe-Institut's relief|Govern balear part-funded|Government-funded museum established|Group units|Harrach family picture|Havana film festival|Havreholm Castle|Head of Dagestan|Herberstein family's castle for more than 700 years|Heritage Decree|Hic Terminus Haeret|Hindustan Times|Hires|Home of the Toronto International Film Festival|Housed in the Palace of the Captains General|Human rights groups|Hungarian border|Hwasong-20 ICBM|IFR-EXPO|Il Post|Indian Fair|Individual Leadership Circle|Indonesians Rp|Inquintanelli Yoset|Iran's Supreme Leader|Iraq's tourism|Israel's Nature|Klara|Korea Today for foreign readers|LA Art Book Fair fees|La Tercera|Lafayette Square|Latvian state to renew the building's utilities|Leipziger Kunstverein of|Lerato Bereng included|Lives on competitive|Logo strip|Lota's other heritage sites|MOMAT Passport|MUST's turnover|Malmö venue|Mausoleum of Kim Il Sung|Migishi Kotaro museum next door|Ministry investment|Ministry of Culture sheet|Monuments of Zimbabwe|Muestra Joven|Museum in the Panmunjom building|Myrtle Katzen's|NRW's heritage|Nadia|Namibia's education|Nature + Love capital|Nearly 1|Nearly EUR|Museum of the Workers' Party's foundation on Haebang Hill|North Korean builders|One voyage|PAC Seleções programme for design work|PAOCC scheme|Paateri site|Palazzo dei Priori|Paris townhouse|Party assemblies|Piero|Pays d'art et d'histoire service|Perfil|Poland’s Minister of Agriculture|Polish art|President Prabowo|Private non-profit begun|ProPublica|Provincial permission|Purchases|R1.85 million|RM9.2 million|Rabat villas|Roman museums|Room 34|Rotterdam museums|Russia's Accounts Chamber found|SEMPRE ALWAYS campaign|SIAF2027|Sackler Courtyard|Sackler Gallery|Sackler Room|Sala delle Asse restoration costs|San José Accord|Saxon science|Scottish Charity Register|Sculpture Garden|Sculpture in Kumasi|Second site of Malba|Second-phase building work|Self-financed non-profit fabbriceria for Siena Cathedral|Self-managed artists' commune|Sibylla|Siege of Leningrad|Signe|Simona|Sindh High Court in the 1990s|Sindh's review petition|South Africa's sport|South Sandwich Islands|Stuttgarter Zeitung|Sultan's patronage|Tate St Ives|Taxpayer dollars|Techint Organization they belong|Techint's oil|Teesside University unit|Thessaloniki museum body|Tokyo shrine|Ton|Tunga catalogue raisonné|Turkey's culture|Turkish state property|Turner to Burne-Jones|Twelfth National Development Plan|UCLA operational|UGX|UK sanction|UNESCO logos|UNESCO's Tbilisi World Book Capital|Uruguayan law|Very small First Nations artist-run space|Volotea's 50|Walter Annenberg's|Wildlife Photographer of the Year|Women's Gallery Arts|Zimmerman House|Dividends on Samsung Life|Friends of MON Association rents spaces for private events|Ministry of Culture's consent|Moscow city museum|Polish Ministry of Culture honorary award|Kazan Cathedral to Pochtamtskaya Street|Rodin's moulds|Marsilio Arte in Palazzo della Ragione|Stratégie Patrimoine|Tacos Güero|Quality of Life|Traditional Heritage|Sustainable Development|Regione Siciliana's contemporary art museum|Musée Maillol in Paris|Jeu de Paume in Paris|Visual Arts|Arts Decree|Radio 13c|Neue Pinakothek|Polar STEAM""".split("|")}  # phrases, prizes, places and laws the splitter leaves (read by hand, 26 Dec 2026)
def clean_label(nm):
    nm=cut_tail(VERB_LEAD_RE.sub('',VERB_TAIL_RE.sub('',nm)).strip(' .,;-')).strip(' .,;-')
    nm=TRAIL_SUM_RE.sub('',LEAD_RE.sub('',ROLE_RE.sub('',SUFFIX_RE.sub('',nm)))).strip(' .,;-')
    # A bare figure after a name of two words or more is an amount from a table ('Fondazione CRT 670', 'Regione Toscana 2');
    # after one word it is part of the name ('Fonds 21', 'WDR 3').
    # A year or a sum after a currency stays, so the figure test below drops the phrase ('Year to March 2024', 'EUR 224,500').
    if len(nm.split())>=3 and not re.search(r"\b(?:No|Nr|Channel|Radio|Studio|Room|Gallery)\s+\d+$|\b(?:19|20)\d\d$",nm,re.I):
        nm=re.sub(r"\s+\d[\d.,]*$","",nm)
        # ... and the currency before the sum goes with it ('Egyptian Ministry of Finance of EGP 110').
        nm=re.sub(r"\s+(?:of\s+)?(?:EUR|USD|GBP|CHF|NOK|SEK|DKK|ISK|JPY|CAD|AUD|NZD|BRL|RUB|CNY|RMB|INR|EGP|ZAR|MXN|PLN|CZK|HUF|TRY|KRW|ILS|NIS|CLP|COP|ARS|PEN|UAH|KZT|AED|SAR|QAR)$","",nm)
    # An official name that holds a list (protect_names) may run past 60 letters: "State of Baden-Württemberg Ministry of Science, Research and the Arts".
    nm={'State':'State government','City':'City government','Government':'Government'}.get(nm,nm)
    if nm.lower() in LONE_LABEL or nm.lower() in NOT_A_FUNDER: return None
    if len(nm)<3 or len(nm)>(90 if re.search(r"\b(?:of|for)\b.*\band\b",nm) else 60) or JUNK_RE.search(nm) or norm(nm) in JUNK: return None
    return nm
def merge_key(label,cat,country,rid):
    """One key per funder across the whole atlas. Public bodies are told apart by country, and generic
    ones ('City government') stay with their own record, so they never merge into one false hub."""
    k=norm(label)
    if not k: return ''
    k=ALIAS.get(k,k)
    if label.lower() in GENERIC_GOV: return k+'|'+rid
    if cat=='gov': return k+'|'+country
    return k
# One spelling, two bodies: a line whose name means another body than the one the same key means elsewhere gets its own
# key here, by record (funder profiles fp37 to fp40, 20 Nov 2026: 'Genesis' is Hyundai's car brand at Cheongju and a UK
# charity at the Young Vic). {(record id, key): key}
# A value of None drops the name from that record: it is not a funder there ('La Nación' at the Teatro Colón is the newspaper
# its figures come from).
RECORD_KEY={
 # Read on the 26 Dec 2026 rebuild: same word, another body.
 ('esbjerg-kunstmuseum','koch'):None,                                  # the artist Eva Koch, whose show the fund paid for
 ('gerhard-marcks-haus-bremen','waldemarkoch'):'waldemarkochstiftung',
 ('national-museum-of-qatar','hyundai'):None,                          # won the building contract; paid nothing
 ('museum-of-art-photography-map','art'):None,                         # cut from the museum's own Art & Photography Foundation
 ('museum-kuppersmuhle-fur-moderne-kunst-mkm','nationalbank'):'nationalbankessen',  # NATIONAL-BANK in Essen, not Canada's
 ('godown-arts-centre-nairobi','mastercard'):'mastercardfoundation',   # an independent foundation, not the card company
 ('museum-fluxus-plus-potsdam','allianz'):'allianzfoundation',         # likewise
 ('biblioteca-museu-victor-balaguer','ipac'):'ipacvilanova',           # the town's heritage institute, not Bahia's
 ('slemani-museum-sulaymaniyah','japan'):'governmentofjapan|Japan',    # the state, not the Japan Foundation
 ('the-courtauld-gallery','rothschild'):'rothschildfoundationuk',      # Waddesdon's Rothschild Foundation, not Hanadiv Europe
 ('natural-history-museum-at-tring','rothschild'):'rothschildfoundationuk',
 ('casino-luxembourg','ministredelaculture|Luxembourg'):'luxembourgministryofculture|Luxembourg',   # Luxembourg's, not France's
 ('riwaq-biennale-ramallah','kfw'):'germanykfw',                       # the development bank, not the KfW Stiftung
 ('cheongju-craft-biennale-cheongju','genesis'):'genesismotor',          # Hyundai's Genesis car brand, not the UK Genesis Foundation
 ('sak-p-sabanc-museum','ikea'):'ikearetail',                           # the IKEA shop in Istanbul, not IKEA Stiftung
 ('kunstsammlung-nordrhein-westfalen','linklaters'):'linklatersllp',    # the law firm, not Fondation Linklaters
 ('teatro-regio-di-parma','crditagricole'):'crditagricoleitalia',       # Crédit Agricole Italia
 ('teatro-colon','lanacin'):None,                                       # the newspaper La Nación, cited for figures
 ('american-museum-of-natural-history-new-york','chase'):'jpmorganchase', # JPMorgan Chase, not Jamaica's CHASE Fund
 ('gam-galleria-civica-d-arte-moderna-e-contemporanea-di-torino','cittmetropolitana'):'cittmetropolitanaditorino',  # not Florence's
 ('cantor-arts-center','iris'):'iriscantor',                            # the donor Iris Cantor, not Moscow's IRIS Foundation
 ('burchfield-penney-art-center','cullen'):'cullenbuffalo',             # a Buffalo Cullen foundation, not Houston's
 ('colomboscope-colombo','alliancefranaise'):'alliancefranaisedecolombo',   # the local Alliance, a separate association
 ('african-artists-foundation-lagos','alliancefranaise'):'alliancefranaisedelagos',
 ('villa-cavrois','neuflizeobc'):'neuflizeobcbank',                     # the bank, not its foundation
 # 'Fidelity' at US spaces is Fidelity Investments or Boston's Fidelity Foundation; at UK spaces, the Fidelity UK Foundation
 ('amon-carter-museum','fidelity'):'fidelityinvestments',('dallas-museum-of-art-dallas','fidelity'):'fidelityinvestments',
 ('frank-lloyd-wright-houses-at-the-currier-museum','fidelity'):'fidelityinvestments',('nasher-museum-of-art-at-duke-durham','fidelity'):'fidelityfoundation',
 ('tarrawarra-museum-of-art','victoria'):'victoriandepartmentofeducation',  # 'Victoria' there is the state's education department
 ('kigali-genocide-memorial','sweden'):'sida',                          # "Sweden (Sida)": the aid agency, on the map as Sida
 ('new-holland-island-st-petersburg','romanabramovich'):None,           # named as Millhouse's founder; Millhouse paid
 ('new-holland-island-st-petersburg','iris'):None,                      # a partner that produced a concept, not a payer
}
def record_key(rid,k): return RECORD_KEY.get((rid,k),k)
# Funders the page can highlight as right-wing sponsors. The atlas records carry no political field, so this is a short
# curated list: only funders that appear in the records AND have a published source for their partisan giving.
# Ronald Lauder is left off (user, 17 Nov 2026: "remove Ronald Lauder from the money maps list too").
RIGHT=[  # (id, label, regex on a sponsor name, regex on record text, basis, sources)
 ('koch','Koch',re.compile(r"(?<!Waldemar )(?<!Nikolaus )\bkoch\b",re.I),re.compile(r"(?<!Robert )(?<!Robert-)\b(David |Charles )?Koch\b(?! Institut)"),
  "The Koch family funds a conservative and libertarian political network, including Americans for Prosperity.",
  ["https://www.cnbc.com/2018/05/23/koch-network-targets-republicans-democrats-for-spending-bill-support.html","https://www.factcheck.org/2018/10/americans-for-prosperity-4"]),
 ('griffin','Ken Griffin / Citadel',re.compile(r"\b(ken griffin|citadel)\b",re.I),re.compile(r"\bKen Griffin\b"),
  "Ken Griffin gave $75M to $100M+ to Republican groups in the 2022 cycle, according to InfluenceWatch.",
  ["https://www.influencewatch.org/person/ken-griffin/"]),
 ('cohen','Steven Cohen',re.compile(r"\bsteven (a\. )?cohen\b|\bsteven & alexandra cohen\b",re.I),re.compile(r"\bSteven (A\. )?Cohen\b|\bSteven & Alexandra Cohen\b"),
  "Steven Cohen was the top individual donor to the Senate Leadership Fund and the Congressional Leadership Fund in 2017, per Artnet; Fox Business reported he later cut back.",
  ["https://news.artnet.com/art-world/steve-cohen-republican-donor-1207619","https://foxbusiness.com/politics/steve-cohen-joins-other-billionaires-in-curbing-gop-donations"]),
 ('mercer','Rebekah Mercer',re.compile(r"\brebekah mercer\b",re.I),re.compile(r"\bMercer removed\b|\bRebekah Mercer\b"),
  "Rebekah Mercer leads the Mercer Family Foundation. The family part-owns Breitbart News and has given more than $35M to Republican candidates and super PACs since 2010, per the Washington Post.",
  ["https://hyperallergic.com/544448/rebekah-mercer/","https://www.influencewatch.org/non-profit/mercer-family-foundation/"]),
]
def right_basis(label):
    for rid,lab,rx,tx,basis,urls in RIGHT:
        if rx.search(label): return {'id':rid,'b':basis,'u':urls}
    return None
# Hedge funds and investors (user, 17 Nov 2026: "add private funders not only corporations, like hedge funds etc"): money
# made by managing money, given by the firm or in the name of the person or family it made rich. A sponsor whose name
# matches is its own group, 'priv', instead of a company or a foundation, under one key per funder: the key Influence mode
# uses (assets/influence.json), so the two views name the same funder. Banks stay companies: they lend and take deposits.
# Heirs and industrial fortunes (Koch, Lauder, Sackler, Blavatnik, the Russian billionaires) stay where they were; their
# money was not made in finance.
FINANCE=[  # (key, regex on a sponsor name)
 ('opensociety',re.compile(r"\bopen society\b|\bosiwa\b|\bsoros\b(?! (?:center|centre) for contemporary)",re.I)),
 ('right:griffin',re.compile(r"\b(?:ken(?:neth)? griffin|citadel)\b",re.I)),
 ('right:cohen',re.compile(r"\bsteven (?:a\. )?cohen\b|\bsteven & alexandra cohen\b|\bpoint72\b",re.I)),
 ('right:mercer',re.compile(r"\brebekah mercer\b|\bmercer family foundation\b|\brenaissance technologies\b",re.I)),
 ('leonblack',re.compile(r"\bleon black\b|\bapollo global\b",re.I)),
 ('glenndubin',re.compile(r"\bglenn dubin\b|\bhighbridge capital\b",re.I)),
 ('schwarzman',re.compile(r"\bschwarzman\b|^blackstone\b",re.I)),
 ('paulsonfamily',re.compile(r"\bpaulson family\b|\bjohn paulson\b",re.I)),
 ('kkr',re.compile(r"\bkkr\b|\bkravis\b",re.I)),
 ('kanderses',re.compile(r"\bkanders",re.I)),
 ('wintoncapitalmanagement',re.compile(r"\bwinton capital\b",re.I)),
 ('vycapital',re.compile(r"^vy capital\b",re.I)),
 ('bailliegifford',re.compile(r"\bbaillie gifford\b",re.I)),
 ('blackrock',re.compile(r"\bblackrock\b",re.I)),
 ('fidelityuk',re.compile(r"^fidelity uk foundation$",re.I)),
 ('fidelity',re.compile(r"^fidelity(?: investments| international)?$",re.I)),
 ('schroders',re.compile(r"^schroders?\b",re.I)),
 ('lazardfreresgestion',re.compile(r"\blazard fr[eè]res gestion\b",re.I)),
 ('craigsinvestment',re.compile(r"^craigs investment",re.I)),
]
def finance_key(label):
    for k,rx in FINANCE:
        if rx.search(label): return k
    return None
def as_finance(n):
    """A sponsor node made by hand from FINANCE: its group becomes 'priv' and its key the funder's one key."""
    k=finance_key(n['label']) if n['cat'] in ('corp','found') and not re.search(r"\bno money\b",n['label']) else None
    if k: n['cat']='priv'; n['key']=k; n['fin']=True
    return n
def cat_of(tok):
    if re.search(r'\bFederal Credit Union\b', tok, re.I): return 'corp'
    if FOUND.search(tok) and not re.search(r"\b(state|city|government|ministry)\b",tok,re.I): return 'found'
    if GOV.search(tok): return 'gov'
    if FOUND.search(tok): return 'found'
    return 'corp'
def clean(tok):
    tok=tok.strip(" .\t\n'\"()[]")
    tok=PREFIX.sub('',tok).strip(" .")
    # "of which Arts Council England gave ...", "as do the National Endowment for the Arts", "In the year to March 2025 Leeds City
    # Council gave ...", "Each year the Hauts-de-France region": the payer is what follows.
    tok=re.sub(r"^(?:of which|among (?:them|others)|such as|as (?:do|does|did)|so do|while|where|when|each year|every year|that year|then|later|today|in (?:the year to|fiscal|early|late|mid)?\s*(?:[A-Z][a-z]+ )?(?:19|20)\d\d(?:[-/]\d\d)?|of (?:its|it))\s*,?\s+(?:the\s+)?(?=[A-Z])","",tok,flags=0)
    tok=re.sub(r"^(?:In|Each|Every|That|Since|By|Until)\s+(?:the year to\s+|year\s+)?(?:[A-Z][a-z]+\s+)?(?:(?:19|20)\d\d(?:[-/]\d\d)?\s+)?(?:the\s+)?(?=[A-Z])","",tok) if re.match(r"^(?:In|Each|Every|That|Since|By|Until)\s+(?:the year to|year\b|[A-Z][a-z]+ (?:19|20)\d\d|(?:19|20)\d\d)",tok) else tok
    m=re.match(r"^.*\b(?:members|include|includes|including|sponsors|donors|partners|supporters|(?:such as|among them)(?:\s+the)?)\s+(?=[A-Z])",tok)
    if m and len(tok)>m.end(): tok=tok[m.end():]
    tok=re.sub(r"\s*\(.*?\)\s*"," ",tok).strip(" .")
    # "62% government", "City 51%", "about 85% public": the share is dropped and the body kept.
    tok=re.sub(r"^(?:about|around|roughly|some|over|nearly)?\s*\d[\d.,]*\s?%\s*(?:of\s+(?:it|the budget|its budget|income|revenue)\s+)?(?:from\s+)?","",tok,flags=re.I)
    tok=re.sub(r"\s+\d[\d.,]*\s?%$","",tok)
    # "Hyundai Motor since 2014": the date is not part of the name.
    tok=re.sub(r"\s+(?:since|from|until|in|between)\s+(?:19|20)\d\d\b.*$","",tok,flags=re.I)
    # "Municipal kunsthalle run by the City of Malmö": the funder is what follows "by".
    # "The museum depends on the Banco de la República": the funder is what follows "depends on".
    m1=re.search(r"\b(?:depends|relies|depending|relying)\s+(?:\w+\s+)?on\s+(?:the\s+)?(?=[A-Z])",tok)
    if m1: tok=tok[m1.end():].strip(" .")
    m2=re.search(r"\b(?:funded|financed|supported|run|owned|operated|backed|seeded|subsidi[sz]ed|paid for|co-funded|founded)\s+(?:\w+\s+)?by\s+",tok,re.I)
    if m2: tok=tok[m2.end():].strip(" .")
    # "Donate page lists the Horace W. Goldsmith Foundation": the funder is what is listed.
    m2b=re.search(r"\b(?:lists|names|credits|thanks)\s+(?:the\s+)?(?=[A-Z])",tok)
    if m2b: tok=tok[m2b.end():].strip(" .")
    # "In October 2024 the Aso O. Tavitian Foundation gave ...": the date opening the phrase is not part of the name.
    tok=re.sub(r"^(?:in|since|by)\s+(?:(?:early|late|mid)\s+)?(?:[A-Z][a-z]+\s+)?(?:19|20)\d\d,?\s+","",tok,flags=re.I)
    # "the Glass-House Trust": the article would fail the capital-letter test below, so it goes; keys never held it.
    tok=re.sub(r"^the\s+","",tok,flags=re.I).strip(" .")
    # "Statutory body under the Ministry of Cultural Affairs": the funder is what follows "under".
    m3=re.search(r"\bunder (?:the\s+|a\s+|an\s+)?(?=[A-Z])",tok)
    if m3: tok=tok[m3.end():].strip(" .")
    # "Astana Motors pays running costs", "Pinault bought Palazzo Grassi": a lowercase verb ends the name. Case matters:
    # "Pays de Montbéliard" is a name.
    m4=re.search(r"\s(?:owns|owned|bought|pays|paid|supervised|cites|co-funds|funds|funded|financed|runs|ran|run|set up|took over|gave|donated|holds|cost|covers|provides|provided|manages|operates|operated|backs|backed|sponsors|sponsored|supports|supported|produces|lists|contributing|contributed|is|are|was|were|comes|traces|relying|returns|oversees|publishes|owns|drew|pledged|overseeing|sits|co-financed|co-finances|finances|approves|approved|granted|grants|partly|has|have|had|committed|added|add|adds|organises|organizes|organised|organized|appoints|appointed|refused|budgeted|refunded|raises|raised|voted|received|receives|listed|appear|appears|form|forms|among|asks|lost|sells|sold|makes|moved|earns|keeps|hosts|hosted|signed|who|which|whose|that)\b",tok)
    if m4:
        head=tok[:m4.start()].strip(" .,")
        tok=head if re.search(r"[A-Z]",head) else ''
    tok=re.sub(r"'s$","",tok).strip(" .")
    # A description beginning with an article or a size word is not a name.
    # The space describing itself ("State museum on ...", "Private nonprofit", "Commonwealth statutory body", "City-owned"): a
    # status word followed by lowercase words, or a sentence opening with a pronoun, names no funder.
    if re.match(r"^(?:state|private|public|municipal|city|commonwealth|federal|national|registered|non-?profit|not-for-profit|artist-run|artist-owned|artists'|administrative|public-law|university|government|state-run|state-owned|city-owned|university-funded|self-financed|self-funded)(?:\s+[a-z][\w'-]*)*$",tok,re.I) and not re.search(r"\s[A-Z]",tok) and (len(tok.split())==1 and '-' in tok or re.search(r"\b(?:museum|nonprofit|non-profit|company|body|authority|enterprise|association|corporation|establishment|institution|charity|gallery|library|foundation|circus|science|research|theatre|theater|agency|organi[sz]ation|venue|centre|center|cooperative)$",tok,re.I)):
        return ''
    if re.match(r"^(?:it|there|these|this|they|most|recent|later|past|ongoing|operating|current)\b",tok,re.I) and not re.match(r"^(?:it|there|these|this|they)\b[A-Z]",tok): return ''
    if re.match(r"^(?:an?(?=\s)|its|his|her|their|no|tiny|small|large|independent|about|us arm|mostly|mainly|public funders|site logos|partners listed|institutional funding|family money|joint shows|board leadership|self-funding)\b",tok,re.I): return ''
    return tok
GOVGEN={'the city':'City government','city':'City government','the state':'State government','state':'State government','the region':'Regional government','the government':'Government','government':'Government','the ministry':'Ministry of Culture','the county':'County government','local authority':'Local authority','the federal government':'Federal government'}
GOVGEN.update({'canton':'Canton','the canton':'Canton','federal':'Federal government','the federal government':'Federal government','county':'County government','the county':'County government',
  'province':'Provincial government','the province':'Provincial government','provincial government':'Provincial government','municipality':'Municipal government','the municipality':'Municipal government',
  'commune':'Municipal government','the commune':'Municipal government','regional government':'Regional government','the regional government':'Regional government','crown':'Crown','the crown':'Crown','eu':'European Union','the eu':'European Union',
  # 'the Land' (a German state), 'the Comune', 'the Département': the line names no body, so they stay with their record
  'land':'State government','the land':'State government','comune':'Municipal government','the comune':'Municipal government','region':'Regional government',
  'département':'Departmental government','the département':'Departmental government','departement':'Departmental government'})
VISITOR_RE=re.compile(r"^\s*(?:\w+\s+){0,4}(?:tickets?|admission|entry|entrance)\s+(?:costs?|is|are|was|fees?|prices?)\b|^\s*(?:\w+\s+){0,2}(?:is|are)\s+free\b",re.I)
# ...unless the phrase says who pays for it ("free general admission is paid for by the Rosenthal Family Foundation").
PAYER_RE=re.compile(r"\b(?:paid for|funded|sponsored|supported|underwritten|made possible|covered)\s+by\b|\bthanks to\b|\bcourtesy of\b",re.I)
# Days and months are never funders; a sentence the filter above misses must still not turn one into a sponsor.
# Money words and outlets the reader took for funders (sorting pass, 20 Nov 2026).
JUNK|={'grantinaid','boxoffice','individualdonations','individuals','publicgrantsof','corefunding','subsidy','subsidies','donor','gifts','renovation','restoration',
       'restored','reopened','closed','listed','philanthropy','charity','transfers','programmes','acquisitions','contributions','tuition','tours','turnover','entry',
       'ticketing','dividends','endowments','structural','thirdparty','founder','formed','known','backed','managed','works','space','gala','project','lotteries',
       'adultticket','yearto','operationsearned','residentrentbroughtin','ofeur','dailymaverick','newarab','le360','nkinsider','jewishchronicle','theartnewspaper','sostenitori','frderkreise','genossenschafter','verein'}
JUNK|={'monday','tuesday','wednesday','thursday','friday','saturday','sunday','mondays','tuesdays','wednesdays','thursdays','fridays','saturdays','sundays','weekends',
       'january','february','march','april','may','june','july','august','september','october','november','december'}
# Official names that hold a list ("Department for Culture, Media and Sport", "Ministry of Education, Culture and Science",
# "Institute of Museum and Library Services", "Swiss Agency for Development and Cooperation") were split at their commas and
# "and" into 'Media', 'Sport', 'Science', 'Library Services' as funders of their own (about 60 fragment keys in Nov 2026). After
# a body word and "of"/"for", the items that follow are kept with the name while each is a portfolio word.
BODY_HEAD=re.compile(r"\b(?:Ministry|Ministries|Department|Dept|Secretariat|Agency|Office|Commissioner|Directorate(?:-General)?|Institute|Authority|Corporation|Commission|Council)\s+(?:of|for)\s+(?:the\s+)?",re.I)
PORTFOLIO={w.lower() for w in """Culture|Cultures|Cultural Affairs|Arts|Art|Media|Sport|Sports|Science|Sciences|Education|Higher Education|Research|
Innovation|Equality|Youth|Tourism|Heritage|National Heritage|Gaeltacht|Monuments|Antiquities|Museums|Community|Communities|Communications|Social Cohesion|
Cooperation|Development|Library Services|Libraries|Archives|Digital|Information|Merit|Economy|Environment|Family|Families|Integration|Women|
Recreation|Leisure|Languages|Diversity|Technology|Religious Affairs|Islamic Affairs|Labour|Employment|Health|Welfare|Creative Industries|
Cultural Resources|Natural Resources|Broadcasting|Sport and Youth|Science and Technology|Information Technology|Heritage and Culture|Tradition|
Historic Preservation|Multiculturalism|Local Government|Rural Affairs|Foreign Affairs|Trade|Sustainability|Climate|Interior|Housing|Universities|
University|Training|Skills|Visual Arts|Performing Arts|Fine Arts|Crafts|Fisheries|Agriculture|Ethnic Affairs|Minorities|Regional Development|
Palaces|Handicrafts|Letters|Humanities|History|Industry|Industries|Regions|Jobs|Civil Service|Public Credit|National Development|Science and Arts|Collections""".replace('\n','').split('|')}
ITEM=re.compile(r"(?:the\s+)?([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)")
SEP=re.compile(r"(,\s+|\s+and\s+|\s+&\s+)")
WHOLE=re.compile(r"\b(?:Dumfries and Galloway|Perth and Kinross|Westmorland and Furness|Brighton and Hove|Brighton & Hove|Armagh City, Banbridge and Craigavon|Barking and Dagenham|Bath and North East Somerset|Bath & North East Somerset|Cheshire West and Chester|Redcar and Cleveland|Argyll and Bute|Fermanagh and Omagh|Derry City and Strabane|King's Lynn and West Norfolk|Hammersmith and Fulham|Kensington and Chelsea|Windsor and Maidenhead|Limerick City and County|Waterford City and County|Newark and Sherwood|Telford and Wrekin|Antrim and Newtownabbey|Mid and East Antrim|Ards and North Down|Lisburn and Castlereagh|Newry, Mourne and Down|Causeway Coast and Glens|Basingstoke and Deane|Leisure and Cultural Services Department|National Development and Reform Commission|Arts and Humanities Research Council|Education and Training Board|State Foundation on Culture and the Arts|Monuments and Relics Commission|Propaganda and Agitation Department|Khadi and Village Industries Commission|Museums and Monuments Board|Economic and Social Research Council|Van Cleef & Arpels|Van Cleef and Arpels|Dolce & Gabbana|Dolce and Gabbana|Newfoundland and Labrador|South Georgia and the South Sandwich Islands|V&A|New Brunswick|Water and Fire|Ruth and Leonard Perfido|Philippine Amusement and Gaming Corporation|Recovery and Resilience Facility|Recovery and Resilience Plan|Science and Technology Agency|Art & Photography Foundation|Jordan Tourism|Health and Social Care|Antiquities and Heritage|Culture and Tourism Bureau|City of San Antonio Arts and Culture|Central Bank of Trinidad and Tobago|Trinidad and Tobago|Bosnia and Herzegovina|Antigua and Barbuda|São Tomé and Príncipe)\b")
def protect_names(text):
    """Mark the commas and "and"s inside official names so the splitter keeps each name whole (see BODY_HEAD); also
    "Republic and Canton of Geneva" and the "CHARLES & KEITH Foundation"."""
    out=[];pos=0
    for h in BODY_HEAD.finditer(text):
        if h.start()<pos: continue
        m=ITEM.match(text,h.end())
        if not m: continue
        end=m.end();items=[]
        while True:
            sp=SEP.match(text,end)
            if not sp: break
            m2=ITEM.match(text,sp.end())
            if not m2 or m2.group(1).lower() not in PORTFOLIO: break
            # "Culture, Media and Sport, the city ...": an item is the name's last only if a separator or the end follows it.
            items.append((sp.start(),sp.end()));end=m2.end()
        if not items: continue
        out.append(text[pos:h.end()])
        seg=text[h.end():end]
        seg=seg.replace(',','\u0001').replace(' and ',' \u0002 ').replace(' & ',' \u0003 ')
        out.append(seg);pos=end
    out.append(text[pos:]);text=''.join(out)
    text=re.sub(r"\bRepublic and Canton of\b","Republic \u0002 Canton of",text)
    text=re.sub(r"\bCHARLES & KEITH\b","CHARLES \u0003 KEITH",text)
    text=re.sub(r"\bJen-Hsun & Lori Huang\b","Jen-Hsun \u0003 Lori Huang",text)
    text=re.sub(r"\bSteel & Tube\b","Steel \u0003 Tube",text)
    # Joint councils and other bodies whose own name holds an "and" (read from the records, 26 Dec 2026).
    text=WHOLE.sub(lambda m:m.group(0).replace(',','\u0001').replace(' and ',' \u0002 ').replace(' & ',' \u0003 '),text)
    text=re.sub(r"\bPatriots and Veterans Affairs\b","Patriots \u0002 Veterans Affairs",text)
    return text
def unprotect(s): return s.replace('\u0001',',').replace('\u0002','and').replace('\u0003','&')
# A list heading ("Partners:", "Named supporters:", "Main sponsors:", "Gold sponsors include") is not a funder; only the
# names after it are. Single words that open a sentence about how a space is run ("Owned and run by", "Privately funded")
# were split off at "and" and read as funders too.
HEADING_RE=re.compile(r"^(?:(?:main|principal|major|top|gold|silver|platinum|diamond|bronze|corporate|private|public|institutional|named|other|prize|project|founding|strategic|annual|structural|core|key|lead|individual|international|local|regional|current|programme|program|exhibition|season|official|premium|associate|supporting)\s+){0,3}(?:partners?|sponsors?|supporters?|patrons?|funders?|benefactors?|donors?|named|trusts?|foundations|subsidies|friends|logos|circles?|members?|grants?|lenders?|contributors?|backers?)(?:\s+(?:listed|named|circles?|include|includes))?$",re.I)
LONE_WORD={'owned','run','privately','established','managed','funded','paid','financed','supported','backed','operated','endowed','founded','built',
  'created','named','main','principal','structural','annual','core','contributions','subsidies','restoration','project','box','governed','jointly','largely',
  # a first name left over from a couple ('Jane and Aatos Erkko Foundation', 'Michael and Janet Buxton')
  'jane','michael','charles','william','walter','liz','nancy','janet','emma','john','mary','anne','ann','batia','bjrn','björn','christine','colin','donald','doug',
  'erivan','evelyn','eyal','hans','jack','josef','julia','karen','marc','nadia','peter','sibylla','sidney','spyros','thomas','trammell','yenn','wilhelmina','renate','frank','agnes'}
def parse_funding(text):
    out=[];seen=set()
    if not text: return out
    text=re.sub(r"\d{1,3}(?:,\d{3})+\s*(?:visits|visitors)","",text)
    text=re.sub(r"\s*\([^)]*\)","",text)
    text=re.sub(r"\s+\.",".",text)
    text=protect_names(text)
    # A sentence ends at a full stop, but not after an initial ("Andrew W. Mellon", "Arthur M. Sackler", "J. Paul Getty") or a
    # title: 'Andrew W' and 'Arthur M' were funders of their own until 20 Nov 2026.
    for sent in re.split(r"(?<=[A-Za-z0-9\)])(?<!\b[A-Z])(?<!\b15)(?<!\bDr)(?<!\bSt)(?<!\bMr)(?<!\bMrs)(?<!\bMs)(?<!\bJr)\.\s+(?=[A-Z$£€0-9])",text):
        s0=PREFIX.sub('',sent.strip())
        # "Partners: LMD, Suez Canal Bank": what comes before a colon is a heading when it reads as one.
        hm=re.match(r"^([^:]{1,48}):\s+",s0)
        if hm and HEADING_RE.search(hm.group(1).strip()): s0=s0[hm.end():]
        for raw in SPLIT.split(s0):
            raw=unprotect(raw)
            if raw.strip(" .").lower() in LONE_WORD or HEADING_RE.match(raw.strip(" .")): continue
            # A phrase about what a visitor pays or when entry is free ("Sundays are free", "Entry costs 20 dinars")
            # names no funder: "Sundays" came out as a corporate sponsor of Museo del Oro. Only the phrase is skipped,
            # since the same sentence often names the funder too ("admission is free thanks to Walmart").
            if VISITOR_RE.search(raw) and not PAYER_RE.search(raw): continue
            m=MONEY.search(raw); tok=clean(raw)
            # "Arts Council England supplies about a third of its income": the verb goes before the test for words like "income".
            if re.search(r"\s(?:supplies|supplied|makes|made|gives|gave|pays|paid|meets|met|covers|contributes|contributed|brings|provides)\s",tok): tok=cut_tail(tok)
            if tok.lower() in GOVGEN: tok=GOVGEN[tok.lower()]
            # An official name kept whole (protect_names) may run longer: "Senate Department for Culture and Community of the State of Berlin".
            if not tok or len(tok)<3 or len(tok.split())>(12 if re.search(r"\b(?:of|for)\b.*\band\b",tok) else 9): continue
            if not (tok[0].isupper() or tok[0].isdigit()): continue
            if tok.lower() in GENERIC: continue
            if re.search(r"\b(museum|gallery|galleries|centre|center|house|building|institution|school|library|archive|collection|theatre|theater)$",tok,re.I) and not FOUND.search(tok): continue
            if re.fullmatch(r"[\d$£€.,\sMBKkmb%]+",tok) or re.search(r"\b(visitors?|visits|sq\s?m|employees|staff|opened|founded|since|built|per cent|percent|revenue|budget|income)\b",tok,re.I) : 
                continue
            nm=MONEY.sub('',tok).strip(" .,;-–—")
            nm=re.sub(r"\s{2,}"," ",nm)
            if len(nm)<3 or nm.lower() in GENERIC: continue
            nm=clean_label(re.sub(r" for (?:one|two|three|four|five|six|ten) years$","",nm))
            if not nm: continue
            k=norm(nm)
            if not k or k in seen: continue
            seen.add(k); out.append({'label':nm,'cat':cat_of(nm),'money':m.group(0).strip() if m else '', 'key':k})
    return out[:14]
id2={x['id']:x for x in d}
nodes_by_inst={}
for x in d:
    ns=[]; keys=set()
    for f in parse_funding(x.get('funding','')):
        ns.append(as_finance(dict(label=f['label'],cat=f['cat'],tier=3 if f['money'] else 2,note=('Stated amount '+f['money']) if f['money'] else '',key=f['key'],src='funding'))); keys.add(ns[-1]['key'])
    for fl in x.get('funder_links',[]):
        k=finance_key(fl['funder']) or norm(fl['funder'])
        if k in keys:
            for n in ns:
                if n['key']==k and len(fl['funder'])>len(n['label']): n['label']=fl['funder']  # 'Paul Hamlyn' reads as the Paul Hamlyn Foundation
                if n['key']==k: n['tier']=3; n['note']=(n['note']+'; ' if n['note'] else '')+f"Also named on {fl['institutions']} atlas records"
            continue
        fc=cat_of(fl['funder'])
        if fc=='corp' and re.fullmatch(r"[A-Z][a-z]+(?: [A-Z]\.)?(?: [A-Z][a-z]+){1,2}",fl['funder']) and not re.search(r"\b(card|motor|motors|bank|air|airlines|cars|group|capital|energy|oil|gas|bros|brothers|company|systems|labs?|media|studios?|partners|holdings|international|global|industries|petroleum|brewery|wines?)\b",fl['funder'],re.I): fc='found'
        ns.append(as_finance(dict(label=fl['funder'],cat=fc,tier=3,note=f"Named on {fl['institutions']} atlas records",key=k,src='links'))); keys.add(ns[-1]['key'])
    flags=x.get('flags') or []
    why=(x.get('why_flagged') or '').strip()
    for i,fg in enumerate(flags):
        ns.append(dict(label=fg,cat='flag',tier=2,note=why if i==0 and why else 'Flag recorded on this record',key='',src='flag'))
    for e in epstein_of(x):
        ns.append(dict(label=e.get('person','Epstein record'),cat='flag',tier=3,note=(e.get('link','')+': ' if e.get('link') else '')+epstein_text(e),key='',src='epstein'))
    for w in (x.get('wikileaks_records') or [])[:3]:
        ns.append(dict(label='WikiLeaks '+str(w.get('doc_id','cable')),cat='flag',tier=1,note=(w.get('what_shows','') or '')[:300],key='',src='wikileaks'))
    nodes_by_inst[x['id']]=ns
# shared funder index
idx=collections.defaultdict(set)
for iid,ns in nodes_by_inst.items():
    for n in ns:
        if n['key'] and n['cat']!='gov' or (n['key'] and n['src']=='links'): idx[n['key']].add(iid)
tr={'A':3,'B':2,'U':1}
out=[]
for x in d:
    ns=[dict(n) for n in nodes_by_inst[x['id']]]
    ns=[n for n in ns if not (n['cat'] in ('gov','corp','found','priv') and not n.get('fin') and ((x['id'],merge_key(n['label'],n['cat'],x['country'],x['id'])) in RECORD_KEY) and RECORD_KEY[(x['id'],merge_key(n['label'],n['cat'],x['country'],x['id']))] is None)]
    # dedupe by label
    seen=set(); u=[]
    for n in ns:
        k=(n['label'].lower(),n['cat'])
        if k in seen: continue
        seen.add(k); u.append(n)
    ns=u[:22]
    nodes=[];edges=[]
    for i,n in enumerate(ns):
        nodes.append([n['label'],n['cat'],n['tier'],n['note'],0,(record_key(x['id'],n['key']) if n.get('fin') else ('right:'+right_basis(n['label'])['id']) if right_basis(n['label']) else record_key(x['id'],merge_key(n['label'],n['cat'],x['country'],x['id']))) if n['cat'] in ('gov','corp','found','priv') else ''] + ([right_basis(n['label'])] if n['cat'] in ('gov','corp','found','priv') and right_basis(n['label']) else [])); edges.append([0,i+1,{'flag':'flag recorded','epstein':'documented tie','wikileaks':'cable'}.get(n['src'],'funding')])
    taken={x['id']}; added=0
    for i,n in enumerate(ns):
        if not n['key']: continue
        others=[o for o in idx.get(n['key'],()) if o!=x['id'] and o not in taken]
        if not others: continue
        others.sort(key=lambda o:(id2[o]['country']!=x['country'],-tr.get(id2[o]['tier'],0),o))
        for o in others[:3]:
            if added>=12: break
            taken.add(o); added+=1
            oi=id2[o]; nodes.append([oi['name'],'link',2,oi['location'],o]); edges.append([i+1,len(nodes),'also funds'])
    rec=dict(id=x['id'],n=x['name'],c=x['location'],co=x['country'],t=x['tier'],s=x.get('size') or '',lat=x['lat'],lon=x['lon'],
        f=x.get('funding') or '',w=x.get('watch') or '',fl=x.get('flags') or [],why=(x.get('why_flagged') or '')[:300],tn=(x.get('tier_note') or '')[:200],
        u=(x.get('sources') or [])[:6],ep=[{'p':e.get('person',''),'l':e.get('link',''),'s':e.get('status',''),'t':epstein_text(e)} for e in epstein_of(x)],web=x.get('website') or '',nodes=nodes,edges=edges)
    out.append(rec)
# Records where the name is someone else's: the artist Steven Cohen, whose retrospective Iziko showed in 2025 (the same
# reading Influence mode's review made).
NAMESAKES={('cohen','iziko-south-african-national-gallery-cape-town')}
# A donor named only in a record's own text (not parsed as a sponsor) still becomes a node on that record.
src_by_id={x['id']:x for x in d}
for rec in out:
    x=src_by_id[rec['id']]; text=' '.join(str(x.get(k) or '') for k in ('funding','watch','why_flagged','highlight'))
    for rid,lab,rx,tx,basis,urls in RIGHT:
        if any(len(n)>6 and n[6].get('id')==rid for n in rec['nodes']): continue
        if (rid,rec['id']) in NAMESAKES: continue
        m=tx.search(text)
        if not m: continue
        note='Named in the record: \u201c'+text[max(0,m.start()-60):m.end()+60].strip().replace('\n',' ')+'\u201d'
        rec['nodes'].append([lab,'priv' if finance_key(lab) else 'found',3,note,0,'right:'+rid,{'id':rid,'b':basis,'u':urls}]); rec['edges'].append([0,len(rec['nodes']),'named in record'])
# A hedge fund or investor tie read by hand in Influence mode (data/influence_review.json, through assets/influence.json)
# becomes a node on that space when the sponsor parsing did not find it: Schwarzman at the Frick, Glenn Dubin at MoMA PS1.
# Its note is the reviewed one-line summary; nothing is read from free text here.
IPATH=os.path.join(ROOT,'assets','influence.json')
FIN_KEYS={k for k,_ in FINANCE}
if os.path.exists(IPATH):
    by_id={r['id']:r for r in out}
    for f in json.load(open(IPATH,encoding='utf-8'))['funders']:
        if f['key'] not in FIN_KEYS: continue
        for t in f['ties']:
            rec=by_id.get(t['space'])
            if not rec or not t.get('kinds') or any(len(n)>5 and n[5]==f['key'] for n in rec['nodes']): continue
            rb=next(({'id':rid,'b':basis,'u':urls} for rid,lab,rx,tx,basis,urls in RIGHT if 'right:'+rid==f['key']),None)
            rec['nodes'].append([f['name'],'priv',3,'Named in the record: '+t['summary'],0,f['key']]+([rb] if rb else [])); rec['edges'].append([0,len(rec['nodes']),'named in record'])
# A funder the record names only in its longer funding notes, read by hand (26 Dec 2026): data/funder_links_by_hand.json holds
# {space: {funder key: the words of the record that name it}}. The words must still be in the record, so a link goes when the
# record stops saying it; those are printed below and need a new reading.
def record_strings(v):
    if isinstance(v,str): yield v
    elif isinstance(v,list):
        for y in v: yield from record_strings(y)
    elif isinstance(v,dict):
        for k,y in v.items():
            if k not in ('sources','source','url','id','src'): yield from record_strings(y)
HAND=json.load(open(os.path.join(ROOT,'data','funder_links_by_hand.json'),encoding='utf-8'))
by_id={r['id']:r for r in out}; unread=[]
for sid,links in HAND['links'].items():
    rec=by_id.get(sid); texts=list(record_strings(src_by_id[sid])) if rec else []
    for key,words in links.items():
        if not any(words in t for t in texts): unread.append(sid+': '+key); continue
        if any(len(n)>5 and n[5]==key for n in rec['nodes']): continue
        # 'same': the funding line already gave this funder a node under a short name ('Vale'); that node takes the key.
        twin=next((n for n in rec['nodes'] if n[1]!='link' and n[0]==HAND['same'].get(sid,{}).get(key)),None)
        if twin: twin[0]=HAND['labels'][key]; twin[5]=key; continue
        said=words if len(words)<=200 else words[:200].rsplit(' ',1)[0]+'\u2026'
        rec['nodes'].append([HAND['labels'][key],HAND['kinds'][key] if HAND['kinds'][key] in ('gov','corp','found','priv') else 'found',3,'Named in the record: \u201c'+said+'\u201d',0,key])
        rec['edges'].append([0,len(rec['nodes']),'named in record'])
if unread: print('links by hand whose words the record no longer holds:',*unread,sep='\n  ')
with open(OUT,'w',encoding='utf-8') as fh:
    json.dump(out,fh,ensure_ascii=False,separators=(',',':'))
print(len(out),'records written to',os.path.relpath(OUT,ROOT),str(os.path.getsize(OUT)//1024)+' KB')
print('records with no node:',sum(1 for r in out if len(r['nodes'])==0))
