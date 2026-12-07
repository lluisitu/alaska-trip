#!/usr/bin/env python3
"""
One-off: the second December 2026 re-plan — national parks, state-park stays and
the November-Oregon-to-California rebalance.

    cd tools && python3 replan_2026_12b.py     # then run the normal build twice

Why: LLuis asked (6 Dec 2026) for every national park on or near the route plus
the bigger detours (Big Bend, Channel Islands, Glacier Bay, Lassen if reachable),
state parks as new 2-3 night stays where they earn it, and more California at the
expense of a rainy November on the Oregon coast. Reasoning and sources are in the
claude.ai Project doc "Parks re-plan, December 2026".

What it does, without moving a hard anchor (Dawson, Winthrop, Long Beach,
Sequoia, Moab, Stowe, Bar Harbor, Asheville):
  * Oregon/California: Bend 6->4 (Crater Lake day trip), new Silver Falls SP (2),
    Newport/Bandon 6->4, Mt Hood 4->3, new Point Reyes (3), Monterey 3->5 (Big Sur,
    Pinnacles), Yosemite 4->5, Crescent City 7, Fort Bragg 6->5.
  * Desert: new Ventura (Channel Islands, 3) and Bishop (Eastern Sierra, 3) replace
    one night at Lone Pine; new Holbrook (Petrified Forest, 2), Page (3) and Goblin
    Valley SP (2); the winter-desert stays give back the 12 nights.
  * Return from Dawson: Whitehorse 4->1 and new Skagway (3) for Glacier Bay
    flightseeing.
  * East Extension: new Voyageurs (3), Cuyahoga (3), Congaree (3, Boone 6->3),
    Mammoth Cave (3), St Louis / Gateway Arch (2), and Big Bend (5) with two travel
    nights at the very end; Ontario and Ozark stays give back nights so Stowe and
    Asheville hold. The extension now ends 8 Mar 2029 instead of 1 Mar.
  * Day-trip parks become activities on the stop that reaches them (Crater Lake,
    Pinnacles, Wind Cave, Isle Royale, Monument Valley, Avenue of the Giants) and
    every park now reached is marked visited.
  * Lassen is NOT added: its park highway closes in mid-to-late November and the
    route is on the coast then. Recorded, not forced.
  * Lone Pine is parked whole in parked_db.json (Alabama Hills becomes a day trip
    from Bishop).

Campground facts come from the sources cited in each stop's note. Where sources
disagree on a length, the note says so and the weather flag is orange until a
phone call settles it. Refuses to run twice.
"""
import json, pathlib, sys, datetime as dt

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'desktop' / 'index.html'
PARKED_DB = ROOT / 'tools' / 'parked_db.json'
sys.path.insert(0, str(ROOT / 'tools'))
from apply_overrides import ex  # noqa: E402

D = dt.date.fromisoformat
TAG = 'parks re-plan, Dec 2026'


def act(name, when, detail, links=()):
    return {'name': name, 'when': when, 'detail': detail,
            'links': [{'label': l, 'url': u} for l, u in links]}


# ---------------------------------------------------------------- new stops
NEW = {
 'silver-falls-sp': dict(
   name='Silver Falls State Park, OR', leg='leg5', lat=44.8679, lng=-122.6505, tz='America/Los_Angeles',
   blurb="Oregon's largest state park and its waterfall park: the Trail of Ten Falls, at full winter flow in November.",
   camp='Silver Falls State Park campground — electrical sites',
   note=("Electrical sites operate year-round; the recreation brochure gives a maximum site of 60 ft, and Oregon State "
         "Parks lengths include the towed vehicle. Phone 503-873-8681, reservations 800-452-5687. Getting here from Bend "
         "crosses Santiam Pass (about 4,800 ft) in late November — check ODOT TripCheck for chain requirements. "
         "Sources: campflare.com (Silver Falls group brochure); Campendium."),
   activities=[act('Trail of Ten Falls', 'Any dry window; falls are biggest in the wet season',
                   '7.2-mile loop behind and past ten waterfalls, including walking behind South Falls.',
                   [('Oregon State Parks — Silver Falls', 'https://stateparks.oregon.gov/park_211.php')])],
   weather=('green', 'Late November: wet and cool, which is when the falls run hardest. Electrical sites are open all winter.')),
 'point-reyes': dict(
   name='Point Reyes / Olema, CA', leg='leg5', lat=38.0437, lng=-122.7890, tz='America/Los_Angeles',
   blurb='Point Reyes National Seashore — lighthouse, Tomales Point elk, Drakes Beach — with Sonoma and the Bay within reach.',
   camp='Olema Campground (Olema RV Resort)',
   note=("AllStays lists a 50 ft maximum RV length, open all year, with full-hookup and water/electric sites; Point Reyes "
         "Station is two miles away for groceries and coffee. Phone (415) 663-8106. Seashore campgrounds are hike-in or "
         "boat-in only, so this private park is the base. Sources: allstays.com; dogtrekker.com; NPS Point Reyes."),
   activities=[act('Point Reyes Lighthouse and Chimney Rock', 'Clear morning; early December is just ahead of gray-whale season',
                   'Headland drive in the truck through the historic ranches.',
                   [('NPS — Point Reyes National Seashore', 'https://www.nps.gov/pore/')])],
   weather=('green', 'Early December: mild, can be rainy. The campground is open all year.')),
 'ventura-channel-islands': dict(
   name='Ventura, CA (Channel Islands NP)', leg='leg6', lat=34.282, lng=-119.3119, tz='America/Los_Angeles',
   blurb='Base for Channel Islands National Park: Island Packers boats to Anacapa and Santa Cruz run year-round from Ventura Harbor.',
   camp='Ventura Beach RV Resort',
   note=("Visit Ventura lists sites up to 60 ft; Campendium gives 805-643-9137. The islands are reached only by the park "
         "concessioner's boats (Island Packers, 805-642-1393): Anacapa and Santa Cruz trips run year-round on a variable "
         "schedule, and winter gray-whale cruises start in late December. Dogs cannot go on the boats. Sources: "
         "visitventuraca.com; Campendium; NPS Channel Islands island transportation."),
   activities=[act('Island Packers day trip to Santa Cruz Island (Scorpion Anchorage)', 'Book ahead; weather can cancel',
                   'About an hour each way from Ventura Harbor; hike to Cavern Point and Potato Harbor.',
                   [('NPS — Island transportation', 'https://www.nps.gov/chis/planyourvisit/island-transportation.htm')])],
   weather=('green', 'Late December on the coast: mild. Boat trips run year-round, weather permitting.')),
 'bishop-eastern-sierra': dict(
   name='Bishop, CA (Eastern Sierra)', leg='leg6', lat=37.3762, lng=-118.4149, tz='America/Los_Angeles',
   blurb='New Year in the Owens Valley: Mammoth Mountain an hour north for snowboarding, Alabama Hills and Manzanar to the south.',
   camp='Highlands RV Park',
   note=("Open year-round with paved full-hookup sites one mile north of downtown; AllStays gives a 45 ft maximum RV "
         "length (Campendium lists 55 ft). Phone 760-873-7616. Bishop sits at about 4,100 ft, low enough for the coach "
         "in winter; Mammoth Lakes (7,800 ft) is for the truck. Replaces the single night at Lone Pine — the Alabama "
         "Hills are a day trip from here. Sources: goodsam.com; allstays.com; bishopvisitor.com."),
   activities=[act('Mammoth Mountain', 'Any clear day; carry chains in the truck', 'About an hour north on US-395.', []),
               act('Alabama Hills and Mobius Arch (Lone Pine)', 'Sunrise on Mt Whitney', 'Day trip south on US-395; was its own stop.', []),
               act('Manzanar National Historic Site', 'Any day', 'On US-395 between Independence and Lone Pine.',
                   [('NPS — Manzanar', 'https://www.nps.gov/manz/')])],
   weather=('green', 'New Year: cold nights in the Owens Valley, snow at Mammoth. Highlands RV Park is open all year.')),
 'holbrook-petrified-forest': dict(
   name='Holbrook, AZ (Petrified Forest NP)', leg='leg6', lat=34.9188, lng=-110.1545, tz='America/Phoenix',
   blurb='Petrified Forest and the Painted Desert, plus a stretch of Route 66.',
   camp='OK RV Park',
   note=("Full hookups and pull-throughs; a reviewer stayed with a 38 ft motorhome plus toad and had room for both, but no "
         "maximum length is published — call 928-524-3226. Gateway to the Petrified Forest RV Resort lists sites to 45 ft "
         "as a fallback. About 20-30 minutes to the park. From Superior the route is US-60 through the Salt River Canyon. "
         "Sources: Campendium; Good Sam; Outdoorsy."),
   activities=[act('Petrified Forest park road', 'One full day, north to south', '28-mile drive from the Painted Desert Inn to the Rainbow Forest.',
                   [('NPS — Petrified Forest', 'https://www.nps.gov/pefo/')])],
   weather=('orange', 'Early March: fine for the park. Orange only because the campground publishes no maximum length — call first.')),
 'page-lake-powell': dict(
   name='Page / Lake Powell, AZ', leg='leg6', lat=36.998, lng=-111.4963, tz='America/Phoenix',
   blurb='Horseshoe Bend, Antelope Canyon, Lake Powell — and Monument Valley as a truck day trip.',
   camp='Wahweap Campground & RV Park (Glen Canyon NRA)',
   note=("Open year-round with full hookups; Campendium and AAA list 70-75 ft maximum length, but one guide says 40 ft — "
         "confirm on booking (reservations 800-528-6154, store 928-645-1059). Leaving for Zion, go via Fredonia, Hildale and "
         "Hurricane to Virgin rather than through the Zion–Mt Carmel tunnel. Sources: Campendium; AAA; Outdoorsy."),
   activities=[act('Horseshoe Bend', 'Sunrise or late afternoon', 'Short walk from the parking area south of town.', []),
               act('Monument Valley', 'Full day in the truck', 'About two hours each way via US-98 and US-160.', [])],
   weather=('orange', 'Mid-March: pleasant days. Orange only until the maximum length is confirmed — sources disagree (40 vs 70 ft).')),
 'goblin-valley-sp': dict(
   name='Goblin Valley State Park, UT', leg='leg6', lat=38.5725, lng=-110.7119, tz='America/Denver',
   blurb='A valley of sandstone hoodoos you can walk among, Little Wild Horse slot canyon, and very dark skies.',
   camp='Goblin Valley State Park campground (dry camping)',
   note=("Utah State Parks: 24 sites including 14 RV spaces, no electrical hookups; showers and a dump/fill station. "
         "Published maximum lengths vary (42 ft to 50 ft by source) — call 435-275-4584. Reservations open 16 weeks ahead "
         "and spring weekends fill. Sources: stateparks.utah.gov; Goblin Valley brochure 2025; campflare.com."),
   activities=[act('Little Wild Horse Canyon', 'Dry weather only', 'Slot-canyon walk about five miles from the park.', [])],
   weather=('orange', 'Late March: cold nights, no hookups. Orange until a 40 ft site is confirmed.')),
 'skagway': dict(
   name='Skagway, AK (Glacier Bay flightseeing)', leg='leg4', lat=59.462, lng=-135.3058, tz='America/Juneau',
   blurb='Gold-rush town at the head of Lynn Canal and the closest road access to Glacier Bay flightseeing.',
   camp='Garden City RV Park',
   note=("AllStays: 50 ft maximum, full hookups, open May to 30 September (one guide says 15 September — confirm). "
         "Phone 907-983-3884. Glacier Bay flights leave from Skagway and Haines (Mountain Flying Service and others), "
         "season May–September. The South Klondike Highway over White Pass is paved but steep. This is a US border "
         "crossing each way — have the pets' and firearms' paperwork ready. Sources: allstays.com; NPS Glacier Bay "
         "flightseeing; alaska.org."),
   activities=[act('Glacier Bay flightseeing', 'First clear day', 'Small-plane flight over the East and West Arms.',
                   [('NPS — Glacier Bay flightseeing', 'https://www.nps.gov/glba/planyourvisit/flightseeing.htm')])],
   weather=('orange', 'Mid-September: end of season; campground closing dates differ by source (15 vs 30 Sep). Confirm before booking.')),
 'voyageurs-kabetogama': dict(
   name='Kabetogama, MN (Voyageurs NP)', leg='greatlakes', lat=48.4391, lng=-93.0215, tz='America/Chicago',
   blurb='A water-based national park: boat tours to Kettle Falls, island trails and dark skies.',
   camp='The Pines of Kabetogama Resort',
   note=("Full hookups on Lake Kabetogama, open seasonally (May–October); a listing gives a 65 ft maximum site. Phone "
         "218-875-2000. Most of the park is reached by boat — take a ranger boat tour or rent one. Sources: Campendium; "
         "campingroadtrip.com; NPS Voyageurs camping."),
   activities=[act('Kettle Falls boat tour', 'Book ahead in July', 'Ranger-guided tour from the Kabetogama Lake visitor center.',
                   [('NPS — Voyageurs', 'https://www.nps.gov/voya/')])],
   weather=('green', 'Early July: peak season, bugs included.')),
 'cuyahoga-valley': dict(
   name='Cuyahoga Valley NP (Streetsboro), OH', leg='greatlakes', lat=41.2399, lng=-81.3867, tz='America/New_York',
   blurb='Ohio’s national park: the Towpath Trail, Brandywine Falls, Ledges, and the scenic railroad.',
   camp='Streetsboro / Cleveland SE KOA Holiday',
   note=("Open mid-April to early November; The Dyrt lists full hookups for RVs up to 50 ft. Phone 330-650-2552. The park "
         "has no camping of its own. The Towpath Trail is flat crushed limestone — a likely bike-carrier route, to be "
         "confirmed. Sources: koa.com; The Dyrt."),
   activities=[act('Ohio & Erie Canal Towpath Trail', 'Any dry day', 'Flat trail the length of the valley; bike one way, train back.',
                   [('NPS — Cuyahoga Valley', 'https://www.nps.gov/cuva/')])],
   weather=('green', 'Labor Day week: warm, busy weekends.')),
 'congaree': dict(
   name='Columbia, SC (Congaree NP)', leg='appalachian', lat=34.1018, lng=-80.9109, tz='America/New_York',
   blurb='The largest old-growth bottomland hardwood forest in North America, by boardwalk — best in the cool, bug-free months.',
   camp='Sesquicentennial State Park',
   note=("Congaree itself has walk-in tent camping only. Sesquicentennial State Park is the usual RV base, but sources "
         "disagree: Campendium gives a 40 ft maximum, while the park description says 17 sites take up to 35 ft — call "
         "803-788-2706 before booking. Replaces three of Boone's six nights, which also takes the coach off the mountain "
         "the week before Christmas. Sources: Campendium; NPS Congaree."),
   activities=[act('Boardwalk Loop', 'Any day', '2.6-mile boardwalk through the old-growth floodplain.',
                   [('NPS — Congaree', 'https://www.nps.gov/cong/')])],
   weather=('orange', 'Late December: cool and pleasant in the lowcountry. Orange until a 40 ft site is confirmed.')),
 'mammoth-cave': dict(
   name='Mammoth Cave NP (Park City), KY', leg='ozarks', lat=37.115, lng=-86.0654, tz='America/Chicago',
   blurb='The longest known cave system in the world; ranger-led cave tours run in winter.',
   camp='Thousand Trails Diamond Caverns RV & Golf Resort',
   note=("Open year-round with full hookups, about 6 miles from the park; AllStays gives an 80 ft maximum. Phone "
         "270-749-2891. The park's own campground caps RVs at 38 ft and closes in winter, so it is not an option. Book cave "
         "tours on Recreation.gov. Sources: allstays.com; thousandtrails.com; Recreation.gov."),
   activities=[act('Historic or Domes & Dripstones cave tour', 'Book ahead', 'Ranger-led; tours run year-round except Christmas Day.',
                   [('NPS — Mammoth Cave', 'https://www.nps.gov/maca/')])],
   weather=('green', 'Mid-January: the cave is a steady temperature year-round; roads can be icy.')),
 'st-louis-gateway-arch': dict(
   name='St. Louis (Gateway Arch NP)', leg='ozarks', lat=38.629, lng=-90.1749, tz='America/Chicago',
   blurb='The Gateway Arch tram, the museum and the Old Courthouse, across the river from camp.',
   camp='DraftKings at Casino Queen RV Park (East St. Louis)',
   note=("Good Sam lists it as open all year; a paved lot with full hookups and a view of the Arch, longest vehicle reported "
         "45 ft. Phone 618-874-5000. One older forum post says it opens for the season on 31 March — confirm January "
         "availability when booking. Sources: Good Sam; Campendium; Good Sam community."),
   activities=[act('Tram to the top of the Arch', 'Book timed tickets', 'Plus the museum under the Arch and the Old Courthouse.',
                   [('NPS — Gateway Arch', 'https://www.nps.gov/jeff/')])],
   weather=('orange', 'Mid-January: cold. Orange until winter opening is confirmed by phone.')),
 'transit-abilene': dict(
   name='Abilene, TX (travel night)', leg='texas', lat=32.4487, lng=-99.7331, tz='America/Chicago', transit=True,
   blurb='Travel night on the way from the Ouachitas to Big Bend — not a stay.',
   note='City-centre coordinates; no campground chosen. Added in the ' + TAG + '.',
   weather=('green', 'Travel night.')),
 'big-bend': dict(
   name='Big Bend NP (Rio Grande Village), TX', leg='texas', lat=29.1809, lng=-102.9572, tz='America/Chicago',
   blurb='Desert, mountains and the Rio Grande — Santa Elena Canyon, the Chisos, the hot springs — in its best season.',
   camp='Rio Grande Village Campground (NPS, no hookups)',
   note=("The park's only full-hookup park, Rio Grande Village RV Park, caps RVs at 38 ft (NPS), so the coach does not fit "
         "it. The NPS Rio Grande Village Campground next door takes large vehicles (one guide gives 65 ft), no hookups, "
         "Recreation.gov up to 180 days ahead. Chisos Basin is 24 ft and its road is truck-only for us. No cell service at "
         "Rio Grande Village. Leaving before Texas spring break. Sources: NPS Big Bend camping; Outdoorsy; Campendium."),
   activities=[act('Santa Elena Canyon', 'Morning light', 'Ross Maxwell Scenic Drive in the truck, then the canyon trail.',
                   [('NPS — Big Bend', 'https://www.nps.gov/bibe/')])],
   weather=('green', 'Early March: the park’s peak season, warm days and cool nights.')),
 'transit-junction': dict(
   name='Junction, TX (travel night)', leg='texas', lat=30.4893, lng=-99.7720, tz='America/Chicago', transit=True,
   blurb='Travel night on the way home from Big Bend — not a stay.',
   note='City-centre coordinates; no campground chosen. Added in the ' + TAG + '.',
   weather=('green', 'Travel night.')),
}

MAIN_SPANS = [
 ('long-beach', ['cannon-beach', 4, 'white-salmon', 5, 'welches', 3, 'bend', 4, 'silver-falls-sp', 2,
                 'newport', 4, 'bandon', 4, 'crescent-city', 7, 'fort-bragg', 5, 'point-reyes', 3,
                 'marina', 5, 'yosemite', 5], 'sequoia-kings-canyon'),
 ('sequoia-kings-canyon', ['ventura-channel-islands', 3, 'bishop-eastern-sierra', 3, 'death-valley', 4,
                 'vegas-area', 2, 'joshua-tree', 5, 'borrego-springs', 5, 'imperial-dam', 4, 'yuma-az', 3,
                 'kofa-nwr', 4, 'organ-pipe-ajo', 6, 'tucson', 7, 'catalina-state-park', 4,
                 'chiricahua-willcox', 5, 'bisbee-tombstone', 5, 'patagonia-sonoita', 3, 'superior-globe', 2,
                 'holbrook-petrified-forest', 2, 'camp-verde', 6, 'grand-canyon', 3, 'page-lake-powell', 3,
                 'zion', 5, 'great-basin', 2, 'bryce', 4, 'torrey', 4, 'goblin-valley-sp', 2], 'moab'),
 ('dawson-city', ['whitehorse-3', 1, 'skagway', 3], 'watson-lake-2'),
]
EXT_SPANS = [
 ('itasca-mn', ['voyageurs-kabetogama', 3, 'duluth-mn', 5, 'grand-marais-mn', 5, 'bayfield-wi', 5,
                'porcupine-mountains-mi', 5, 'marquette-mi', 3, 'munising-mi', 5, 'tahquamenon-falls-mi', 3,
                'st-ignace-mi', 5, 'traverse-city-mi', 6, 'door-county-wi', 5, 'indiana-dunes-in', 5,
                'cuyahoga-valley', 3, 'stratford-on', 4, 'elora-on', 3, 'algonquin-on', 4, 'pec-on', 4,
                'gananoque-on', 3, 'perth-on', 4, 'lake-placid-ny', 4, 'south-hero-vt', 3], 'stowe-vt'),
 ('floyd-va', ['boone-nc', 3, 'congaree', 3], 'asheville-nc-v3'),
 ('chattanooga-tn', ['mammoth-cave', 3, 'st-louis-gateway-arch', 2, 'hot-springs-ar-v3', 5, 'petit-jean-ar', 5,
                     'mount-magazine-ar', 4, 'jasper-ponca-ar', 6, 'mountain-view-ar', 5, 'eureka-springs-ar-v3', 5,
                     'bentonville-ar', 4, 'devils-den-ar', 5, 'mena-ar', 5, 'transit-abilene', 1, 'big-bend', 5,
                     'transit-junction', 1], 'austin-home-v3'),
]
ANCHORS = {'sequoia-kings-canyon': '2027-12-23', 'moab': '2028-04-01', 'watson-lake-2': '2027-09-12',
           'stowe-vt': '2028-10-01', 'asheville-nc-v3': '2028-12-23', 'austin-home-v3': '2029-03-08'}
PARK_NOW = {'lone-pine': ('One night broke the 2-3 night minimum; the Eastern Sierra stay at Bishop now covers the Alabama Hills as a day trip.',
                          'Alabama Hills day trip from bishop-eastern-sierra.')}

DAY_TRIPS = {
 'bend': act('Crater Lake National Park (south entrance)', 'Clear day; check the Rim Village webcam first',
             'About two hours each way. NPS: Rim Drive and the North Entrance close to cars on 1 November, but Highway 62 '
             'and the road to Rim Village are plowed through the winter (sometimes closed for days after storms).',
             [('NPS — Visiting Crater Lake in winter', 'https://www.nps.gov/crla/planyourvisit/visitingwinter.htm')]),
 'fort-bragg': act('Avenue of the Giants (Humboldt Redwoods SP)', 'On the drive south from Crescent City',
                   'The 31-mile old-growth redwood parkway parallel to US-101. Its campgrounds take only 24 ft, so it is a '
                   'drive-through, not a stay.', [('California State Parks — Humboldt Redwoods', 'https://www.parks.ca.gov/?page_id=425')]),
 'marina': act('Pinnacles National Park and Big Sur', 'Two separate truck days',
               'Pinnacles east entrance is about an hour inland; Big Sur on Highway 1 in the truck only — check Caltrans for '
               'slide closures first.', [('NPS — Pinnacles', 'https://www.nps.gov/pinn/')]),
 'custer-sd': act('Wind Cave National Park', 'Book a cave tour', 'About 20 miles south of Custer; bison on the drive in.',
                  [('NPS — Wind Cave', 'https://www.nps.gov/wica/')]),
 'grand-marais-mn': act('Isle Royale National Park by day ferry from Grand Portage', 'Check the ferry schedule; weather dependent',
                        'Grand Portage is about 35 miles up the shore; day trips land at Windigo.',
                        [('NPS — Isle Royale', 'https://www.nps.gov/isro/')]),
}

PARK_STOP = {  # national park -> stop that reaches it (main list or extension list)
 'Crater Lake National Park': 'bend', 'Pinnacles National Park': 'marina',
 'Channel Islands National Park': 'ventura-channel-islands', 'Petrified Forest National Park': 'holbrook-petrified-forest',
 'Glacier Bay National Park and Preserve': 'skagway', 'Katmai National Park and Preserve': 'homer',
 'Wind Cave National Park': 'custer-sd', 'Isle Royale National Park': 'grand-marais-mn',
 'Voyageurs National Park': 'voyageurs-kabetogama', 'Cuyahoga Valley National Park': 'cuyahoga-valley',
 'Congaree National Park': 'congaree', 'Mammoth Cave National Park': 'mammoth-cave',
 'Gateway Arch National Park': 'st-louis-gateway-arch', 'Big Bend National Park': 'big-bend',
 'New River Gorge National Park and Preserve': 'new-river-gorge-wv',
}


def make(sid, spec, tmpl):
    s = {k: ([] if isinstance(tmpl[k], list) else None) for k in tmpl}
    s.update({'id': sid, 'name': spec['name'], 'leg': spec['leg'], 'lat': spec['lat'], 'lng': spec['lng'],
              'tz': spec['tz'], 'blurb': spec['blurb'], 'note': spec['note'] + ('' if spec.get('transit') else
              f' Added in the {TAG}; research is first-pass — trails, gravel and shots not yet swept.'),
              'camp': spec.get('camp'), 'tempF': None, 'activities': spec.get('activities', []),
              'weather': {'flag': spec['weather'][0], 'reason': spec['weather'][1]}})
    if spec.get('transit'):
        s['transit'] = True
    return s


def relay(seq, start_id, spans, pool, must):
    ids = [s['id'] for s in seq]
    for after, plan, before in spans:
        i, j = ids.index(after), ids.index(before)
        a = seq[i]
        cur = D(a['depart'])
        mid = []
        for sid, n in zip(plan[::2], plan[1::2]):
            s = pool[sid]
            moved = s.get('arrive') and abs((cur - D(s['arrive'])).days) >= 7
            s['arrive'] = cur.isoformat(); cur += dt.timedelta(days=n)
            s['depart'] = cur.isoformat(); s['nights'] = n
            if moved and s.get('weather', {}).get('flag') == 'green' and 'not been re-checked' not in (s['weather'].get('reason') or ''):
                pass
            mid.append(s)
        assert cur.isoformat() == seq[j]['arrive'] or before in must, (before, cur, seq[j]['arrive'])
        seq[i + 1:j] = mid
        ids = [s['id'] for s in seq]
        if before in must:
            assert cur.isoformat() == must[before], (before, cur.isoformat(), must[before])
            # downstream keeps its own dates unless this is the end of the trip
            if seq[ids.index(before)]['arrive'] != must[before]:
                b = seq[ids.index(before)]
                shift = (D(must[before]) - D(b['arrive'])).days
                for s in seq[ids.index(before):]:
                    s['arrive'] = (D(s['arrive']) + dt.timedelta(days=shift)).isoformat()
                    s['depart'] = (D(s['depart']) + dt.timedelta(days=shift)).isoformat()
    return seq


def main():
    h = SRC.read_text()
    raw = {k: ex(h, d, o, c) for k, d, o, c in [
        ('STOPS', 'const STOPS =', '[', ']'), ('EXT', 'const EXT_DATA =', '{', '}'),
        ('NP', 'const NATIONAL_PARKS =', '[', ']')]}
    stops = json.loads(raw['STOPS']); ext = json.loads(raw['EXT']); nps = json.loads(raw['NP'])
    if any(s['id'] == 'point-reyes' for s in stops):
        sys.exit('!! the parks re-plan has already been applied.')
    tmpl = stops[1]
    pool = {s['id']: s for s in stops}; epool = {s['id']: s for s in ext['STOPS']}
    for sid, spec in NEW.items():
        (epool if spec['leg'] in ('greatlakes', 'appalachian', 'ozarks', 'texas') else pool)[sid] = make(sid, spec, tmpl)

    lone = pool['lone-pine']
    was = {'arrive': lone['arrive'], 'depart': lone['depart'], 'nights': lone['nights'], 'leg': lone['leg']}
    stops = relay(stops, None, MAIN_SPANS, pool, ANCHORS)
    ext['STOPS'] = relay(ext['STOPS'], None, EXT_SPANS, epool, ANCHORS)
    for s in stops + ext['STOPS']:
        a = ANCHORS.get(s['id'])
        assert not a or s['arrive'] == a, (s['id'], s['arrive'], a)
    for a, b in zip(stops, stops[1:]):
        assert a['depart'] == b['arrive'], (a['id'], b['id'])
    for a, b in zip(ext['STOPS'], ext['STOPS'][1:]):
        assert a['depart'] == b['arrive'], (a['id'], b['id'])
    assert 'lone-pine' not in {s['id'] for s in stops}

    for sid, a in DAY_TRIPS.items():
        s = pool.get(sid) or epool.get(sid)
        if not any(x.get('name') == a['name'] for x in s.get('activities') or []):
            s.setdefault('activities', []).append(a)

    ext_names = {p['name']: p for p in ext['NATIONAL_PARKS']}
    ext_ids = {s['id'] for s in ext['STOPS']}
    for p in nps:
        sid = PARK_STOP.get(p['name'])
        if not sid:
            continue
        if sid in ext_ids:
            q = ext_names.get(p['name'])
            if not q:
                q = dict(p); ext['NATIONAL_PARKS'].append(q)
            q['visited'], q['stopId'] = True, sid
        else:
            p['visited'], p['stopId'] = True, sid

    db = json.loads(PARKED_DB.read_text())
    for sid, (why, where) in PARK_NOW.items():
        db['stops'].append({'stop': lone, 'parked': {
            'when': '2026-12-06', 'why': why, 'whereNext': where, 'wasArrive': was['arrive'],
            'wasDepart': was['depart'], 'wasNights': was['nights'], 'wasLeg': was['leg'], 'wasTrip': 'main'},
            'highlights': [], 'issues': [], 'bookings': []})
    PARKED_DB.write_text(json.dumps(db, ensure_ascii=False, indent=1) + '\n')

    h = h.replace(raw['STOPS'], json.dumps(stops, ensure_ascii=False), 1)
    h = h.replace(raw['EXT'], json.dumps(ext, ensure_ascii=False, indent=1), 1)
    h = h.replace(raw['NP'], json.dumps(nps, ensure_ascii=False), 1)
    SRC.write_text(h)
    print(f"  main {len(stops)} stops, {sum(s['nights'] for s in stops)} nights; east {len(ext['STOPS'])} stops, ends {ext['STOPS'][-1]['arrive']}")
    for s in stops + ext['STOPS']:
        if s['id'] in NEW or s['id'] in DAY_TRIPS:
            print(f"    {s['arrive']} {s['nights']:>2} {s['id']}")


if __name__ == '__main__':
    main()
