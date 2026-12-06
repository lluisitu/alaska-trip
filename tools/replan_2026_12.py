#!/usr/bin/env python3
"""
One-off: the December 2026 re-plan. Departure moves from 22 Mar 2027 to 1 Jun 2027.

    cd tools && python3 replan_2026_12.py      # then run the normal build twice

Why, in one paragraph: LLuis cannot leave before early June 2027. The back end of
the Alaska season does not move (Dempster tundra and the 15 Sep Top of the World
border pin Dawson City to 30 Aug; larch pins Winthrop to 3 Oct), so every day of
the late start comes out of the spring Rockies run, not out of Alaska. The
reasoning is in the claude.ai Project doc "June 2027 start: high-level re-plan".

What this does:
  * Main loop rebuilt from 1 Jun 2027 up to Osoyoos (arrive 1 Oct, Winthrop still
    3 Oct). Drive north via Caprock, four transit nights, Glacier, Waterton and
    Edmonton; the Alaska Highway as before; Alaska as ONE clockwise loop with a
    single 4-night Fairbanks stay that includes the Dalton/Coldfoot night;
    Jasper and Banff moved to the return in late September.
  * Pacing rule (LLuis, 6 Dec 2026): no one-night stops except travel overnights;
    real stays are 2-3 nights minimum. Liard and Palmer go to 2.
  * The spring-2027 Colorado/Wyoming/Idaho/Yellowstone stops are moved, with all
    their research, into the start of the East Extension (May-June 2028), where
    they get a better season. Plains/Great Lakes stops each give up a night so the
    Ontario leg (Stratford 27 Aug 2028) and everything after it stays put.
  * Every stop that no longer fits is written to tools/parked_db.json with its full
    research and the dates it used to have - nothing is deleted.
  * Stops whose dates moved carry a note saying their seasonal text was written for
    the old dates; tempF (a monthly normal) is cleared where the month changed
    rather than left showing the wrong month.

Idempotent guard: refuses to run if STOPS no longer starts on 2027-03-22.
Standard library only.
"""
import json, pathlib, sys, datetime as dt

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'desktop' / 'index.html'
PARKED_DB = ROOT / 'tools' / 'parked_db.json'
sys.path.insert(0, str(ROOT / 'tools'))
from apply_overrides import ex  # noqa: E402

D = dt.date.fromisoformat
RE_DATED = 'Dec 2026 re-plan'

# --------------------------------------------------------------------------
# New main loop up to Osoyoos. (id, nights, leg). New transit stops are built
# below; every other id already exists with its research.
MAIN_NEW = [
 ('austin-depart', 0, 'leg1'), ('caprock-canyons', 2, 'leg1'),
 ('transit-pueblo', 1, 'leg1'), ('transit-casper', 1, 'leg1'),
 ('transit-billings', 1, 'leg1'), ('transit-great-falls', 1, 'leg1'),
 ('glacier', 3, 'leg2'), ('waterton', 3, 'leg2'), ('transit-edmonton', 1, 'leg2'),
 ('dawson-creek', 1, 'leg3'), ('fort-nelson', 2, 'leg3'), ('muncho-lake', 3, 'leg3'),
 ('liard', 2, 'leg3'), ('watson-lake-1', 1, 'leg3'), ('whitehorse-1', 4, 'leg3'),
 ('kluane-1', 3, 'leg3'), ('tok-1', 1, 'leg3'),
 ('chitina', 2, 'leg3'), ('mccarthy', 6, 'leg3'), ('valdez', 5, 'leg3'),
 ('palmer', 2, 'leg3'), ('anchorage', 3, 'leg3'), ('cooper-landing', 4, 'leg3'),
 ('seward', 6, 'leg3'), ('ninilchik', 3, 'leg3'), ('homer', 6, 'leg3'),
 ('talkeetna', 4, 'leg3'), ('trapper-creek', 4, 'leg3'), ('denali', 8, 'leg3'),
 ('fairbanks-1', 4, 'leg3'),
 ('tok-2', 1, 'leg4'), ('kluane-2', 1, 'leg4'), ('whitehorse-2', 1, 'leg4'),
 ('dawson-city', 9, 'leg4'), ('whitehorse-3', 4, 'leg4'), ('watson-lake-2', 2, 'leg4'),
 ('boya-lake', 3, 'leg4'), ('dease-lake', 2, 'leg4'), ('stewart-hyder', 3, 'leg4'),
 ('smithers', 2, 'leg4'), ('prince-george', 1, 'leg4'), ('jasper', 3, 'leg4'),
 ('banff', 3, 'leg4'), ('osoyoos', 2, 'leg5'),
]
MAIN_START = '2027-06-01'
MAIN_MUST = {'dawson-city': '2027-08-30', 'osoyoos': '2027-10-01', 'tok-2': '2027-08-27'}

# Transit overnights: city-centre coordinates, no campground chosen. They are
# driving nights, so there is deliberately no research attached.
TRANSIT = {
 'transit-pueblo': ('Pueblo, CO (travel night)', 38.2544, -104.6091, 'America/Denver',
                    'About 390 mi from Caprock via Amarillo and Raton Pass.'),
 'transit-casper': ('Casper, WY (travel night)', 42.8666, -106.3131, 'America/Denver',
                    'About 390 mi up I-25 from Pueblo, around Denver.'),
 'transit-billings': ('Billings, MT (travel night)', 45.7833, -108.5007, 'America/Denver',
                      'About 290 mi via I-25/I-90 through Sheridan.'),
 'transit-great-falls': ('Great Falls, MT (travel night)', 47.5002, -111.3008, 'America/Denver',
                         'About 220 mi; Glacier is a further ~210 mi via Browning and US-2.'),
 'transit-edmonton': ('Edmonton, AB (travel night)', 53.5461, -113.4938, 'America/Edmonton',
                      'About 350 mi from Waterton via Calgary; Dawson Creek is ~370 mi on.'),
}

# --------------------------------------------------------------------------
# East Extension, 30 Apr 2028 up to Stratford (arrive 27 Aug 2028, unchanged).
EXT_NEW = [
 ('santafe', 5, 'colorado'), ('great-sand-dunes', 3, 'colorado'),
 ('salida-co', 4, 'colorado'), ('buena-vista-co', 4, 'colorado'),
 ('estes-rmnp', 4, 'colorado'), ('saratoga', 2, 'colorado'),
 ('flaming-gorge', 3, 'colorado'), ('wind-river-ext', 4, 'colorado'),
 ('twin-falls', 2, 'colorado'), ('sawtooth-nra', 3, 'colorado'),
 ('craters-of-the-moon', 2, 'colorado'), ('grand-teton', 4, 'colorado'),
 ('yellowstone', 5, 'colorado'),
 ('custer-sd', 5, 'plains'), ('badlands-sd', 4, 'plains'), ('medora-nd', 5, 'plains'),
 ('bismarck-nd', 4, 'plains'), ('itasca-mn', 4, 'greatlakes'), ('duluth-mn', 5, 'greatlakes'),
 ('grand-marais-mn', 5, 'greatlakes'), ('bayfield-wi', 5, 'greatlakes'),
 ('porcupine-mountains-mi', 5, 'greatlakes'), ('marquette-mi', 3, 'greatlakes'),
 ('munising-mi', 5, 'greatlakes'), ('tahquamenon-falls-mi', 3, 'greatlakes'),
 ('st-ignace-mi', 5, 'greatlakes'), ('traverse-city-mi', 6, 'greatlakes'),
 ('door-county-wi', 5, 'greatlakes'), ('indiana-dunes-in', 5, 'greatlakes'),
]
EXT_START = '2028-04-30'
EXT_MUST_NEXT = ('stratford-on', '2028-08-27')

# --------------------------------------------------------------------------
# Parked: no longer on either route. Reason + where it could go.
PARK = {
 'salida-buenavista': ('Duplicate of the East Extension Salida / Buena Vista stays (May 2028), which now carry the visit.',
                       'Already covered by salida-co and buena-vista-co in May 2028.'),
 'wind-river': ('Duplicate of the Pinedale / Wind River stay in late May 2028, which gets a far better season.',
                'Already covered by wind-river-ext in May 2028.'),
 'west-yellowstone': ('It was only ever a buffer while Fishing Bridge opened in mid-May. In early June 2028 Yellowstone is fully open, so it is not needed.',
                      'Re-add as 2-3 nights before Yellowstone if Fishing Bridge cannot be booked.'),
 'bozeman': ('As a one-night stop it broke the 2-3 night minimum, and it is not worth a full stay on a June drive north.',
             'Could return as a 2-3 night stay if the drive north gains days.'),
 'clearwater': ('Wells Gray gave way to Jasper and Banff on the late-September return; both cannot fit before Winthrop on 3 Oct.',
                'Only fits by dropping Banff or by giving up Winthrop\'s larch week.'),
 'fairbanks-2': ('Merged into the single Fairbanks stay (4 nights incl. the Dalton/Coldfoot night). The second visit cost a ~300-mile backtrack from McCarthy.',
                 'Its Dalton Highway research is folded into fairbanks-1.'),
 'leadville-co': ('Merged: Leadville is a day trip from the Buena Vista stay, and Salida/Buena Vista went from 21 nights to 8 to make room for the re-homed stops.',
                  'Leadville day trip from buena-vista-co.'),
 'scottsbluff-ne': ('Off the new route: the extension now reaches the Black Hills from Yellowstone via Cody rather than from Colorado.',
                    'Could return if the Plains leg is re-routed through Nebraska.'),
}

MOVED_TO_EXT = ['santafe', 'great-sand-dunes', 'estes-rmnp', 'saratoga', 'flaming-gorge',
                'twin-falls', 'sawtooth-nra', 'craters-of-the-moon', 'grand-teton', 'yellowstone']

# Weather/season lines for stops whose new dates we have actually checked.
# Sources: NPS Glacier 2026 operations; Parks Canada Banff 2026 operating dates;
# Jasper 2026 season (CTV); NPS Denali hours/shoulder-season and Summer 2027 conditions.
WEATHER = {
 'glacier': ('orange', 'Arrives Jun 7 — NPS says Logan Pass typically opens between mid-June and early July (22 Jun in 2026), so Going-to-the-Sun will probably be shut above Lake McDonald; the car-free road is open to bikes as far as crews have cleared. Coach never drives it (21 ft limit).'),
 'banff': ('green', 'Arrives Sep 28 — inside the season: Tunnel Mountain Trailer Court ran 7 May – 5 Oct in 2026. Expect cold nights.'),
 'jasper': ('green', 'Arrives Sep 25 — inside the season: Jasper\'s 2026 summer season ran to 12 Oct. Cold nights.'),
 'denali': ('green', 'Arrives Aug 15 — NPS: full bus service on the Park Road resumes in 2027 with the Pretty Rocks bridge done; mosquitoes are gone from most of the park by early August and fall colour starts at elevation in early-to-mid August.'),
}


def shift_note(s, was):
    line = (f"Re-dated in the {RE_DATED} (was {was['arrive']} – {was['depart']}, {was['nights']} nights). "
            "Campground and seasonal text on this card was researched for the old dates — re-check before booking.")
    s['note'] = line + ('\n\n' + s['note'] if s.get('note') else '')


def lay_out(order, start, pool, trip):
    out, cur = [], D(start)
    for sid, n, leg in order:
        s = pool[sid]
        was = {'arrive': s['arrive'], 'depart': s['depart'], 'nights': s['nights'], 'leg': s['leg']}
        s['arrive'] = cur.isoformat()
        cur = cur + dt.timedelta(days=n)
        s['depart'] = cur.isoformat()
        s['nights'] = n
        s['leg'] = leg
        moved = bool(was['arrive']) and abs((D(s['arrive']) - D(was['arrive'])).days) >= 7
        if moved and sid not in TRANSIT and sid != 'austin-depart':
            shift_note(s, was)
            if D(s['arrive']).month != D(was['arrive']).month:
                s['tempF'] = None
            if sid in WEATHER:
                s['weather'] = {'flag': WEATHER[sid][0], 'reason': WEATHER[sid][1]}
            else:
                s['weather'] = {'flag': 'orange', 'reason': f"Re-dated to {s['arrive']} in the {RE_DATED}; the seasonal notes for this stop were written for {was['arrive']} and have not been re-checked yet."}
        out.append(s)
    return out


def main():
    h = SRC.read_text()
    raw = {k: ex(h, d, o, c) for k, d, o, c in [
        ('STOPS', 'const STOPS =', '[', ']'), ('EXT', 'const EXT_DATA =', '{', '}'),
        ('ISSUES', 'const ISSUES =', '[', ']'), ('EXTISS', 'const EXT_ISSUES =', '[', ']'),
        ('HL', 'const HIGHLIGHTS_BY_LEG =', '{', '}'), ('EXTHL', 'const EXT_HIGHLIGHTS_BY_LEG =', '{', '}'),
        ('NP', 'const NATIONAL_PARKS =', '[', ']'), ('BK', 'const BOOKINGS =', '[', ']'),
        ('LA', 'const LEG_ALERTS =', '{', '}'), ('WR', 'const WEATHER_ROLLUP =', '{', '}'),
        ('EWR', 'const EXT_WEATHER_ROLLUP =', '{', '}')]}
    stops = json.loads(raw['STOPS']); ext = json.loads(raw['EXT'])
    if stops[0]['arrive'] != '2027-03-22':
        sys.exit('!! STOPS does not start on 2027-03-22 — this re-plan has already been applied.')
    issues = json.loads(raw['ISSUES']); extiss = json.loads(raw['EXTISS'])
    hl = json.loads(raw['HL']); exthl = json.loads(raw['EXTHL'])
    nps = json.loads(raw['NP']); bookings = json.loads(raw['BK'])

    pool = {s['id']: s for s in stops}
    epool = {s['id']: s for s in ext['STOPS']}
    old_dates = {s['id']: (s['arrive'], s['depart'], s['nights'], s['leg'], 'main') for s in stops}
    old_dates.update({s['id']: (s['arrive'], s['depart'], s['nights'], s['leg'], 'east') for s in ext['STOPS']})

    # ---- transit stops
    tmpl_keys = list(stops[1].keys())
    for sid, (name, lat, lng, tz, how) in TRANSIT.items():
        t = {k: ([] if isinstance(stops[1][k], list) else None) for k in tmpl_keys}
        t.update({'id': sid, 'name': name, 'lat': lat, 'lng': lng, 'tz': tz, 'nights': 1,
                  'blurb': 'Travel night on the drive north — not a stay.',
                  'note': f"{how} City-centre coordinates; no campground chosen. Added in the {RE_DATED}.",
                  'camp': None, 'forum': None, 'tempF': None, 'transit': True,
                  'weather': {'flag': 'green', 'reason': 'Travel night — no seasonal access question.'}})
        for k in ('campResearch', 'scenicDrives', 'campNotes'):
            t.pop(k, None) if k not in tmpl_keys else None
        pool[sid] = t

    # ---- Fairbanks: one stay carrying the Dalton research
    f1, f2 = pool['fairbanks-1'], pool['fairbanks-2']
    for k in ('offroad', 'scenicDrives', 'activities', 'alltrails', 'poi'):
        seen = {(x.get('name') if isinstance(x, dict) else x) for x in (f1.get(k) or [])}
        for x in (f2.get(k) or []):
            key = x.get('name') if isinstance(x, dict) else x
            if key not in seen:
                f1.setdefault(k, []).append(x); seen.add(key)
    f1['blurb'] = (f1.get('blurb') or '') + ' Also the base for the Dalton Highway / Arctic Circle run in the truck, with one night at Coldfoot.'
    f1['note'] = ('One Fairbanks stay since the Dec 2026 re-plan: 3 nights in town + 1 at Coldfoot. '
                  'Blanca and Gail stay at the Fairbanks site that night — plan a check-in.\n\nDalton Highway: '
                  + (f2.get('blurb') or '')) + ('\n\n' + f1['note'] if f1.get('note') else '')

    # ---- move the spring-2027 stops into the extension pool
    for sid in MOVED_TO_EXT:
        epool[sid] = pool[sid]

    new_main = lay_out(MAIN_NEW, MAIN_START, pool, 'main')
    for sid, want in MAIN_MUST.items():
        got = next(s for s in new_main if s['id'] == sid)['arrive']
        assert got == want, f'{sid} arrives {got}, must be {want}'
    rest = stops[[s['id'] for s in stops].index('winthrop'):]
    assert rest[0]['arrive'] == '2027-10-03'
    assert new_main[-1]['depart'] == rest[0]['arrive']
    main_out = new_main + rest
    for s in main_out:
        s.pop('optional', None)

    new_ext = lay_out(EXT_NEW, EXT_START, epool, 'east')
    erest_i = [s['id'] for s in ext['STOPS']].index(EXT_MUST_NEXT[0])
    erest = ext['STOPS'][erest_i:]
    assert new_ext[-1]['depart'] == EXT_MUST_NEXT[1] == erest[0]['arrive'], new_ext[-1]['depart']
    ext['STOPS'] = new_ext + erest

    kept = {s['id'] for s in main_out} | {s['id'] for s in ext['STOPS']}
    every = set(pool) | set(epool)
    parked_ids = sorted(every - kept)
    assert set(parked_ids) == set(PARK), (set(parked_ids) ^ set(PARK))

    # ---- highlights follow their stop
    def pull(hmap, sid):
        got = []
        for leg in list(hmap):
            keep = []
            for x in hmap[leg]:
                (got if x.get('stop_id') == sid else keep).append(x)
            hmap[leg] = keep
        return got
    by_main = {s['id']: s for s in main_out}; by_ext = {s['id']: s for s in ext['STOPS']}
    parked_hl = {}
    for sid in list(pool) + list(epool):
        if sid in TRANSIT:
            continue
        if sid in parked_ids:
            parked_hl[sid] = pull(hl, sid) + pull(exthl, sid)
        elif sid in by_ext and sid in MOVED_TO_EXT:
            exthl.setdefault(by_ext[sid]['leg'], []).extend(pull(hl, sid))
        elif sid in by_main:
            items = pull(hl, sid)
            hl.setdefault(by_main[sid]['leg'], []).extend(items)

    # ---- issues follow their stop
    RETIRE = {'teton-yellowstone-too-early', 'denali-road-2027'}
    parked_iss = {}
    keep_main, keep_ext = [], list(extiss)
    for x in issues:
        sid = x.get('stop_id')
        if x['id'] in RETIRE:
            continue
        if sid == 'fairbanks-2':
            x['stop_id'], x['stop_name'] = 'fairbanks-1', pool['fairbanks-1']['name']
            x['issue'] = 'The Dalton Highway side trip means leaving the pets at the Fairbanks site for one night'
            x['analysis'] = ('The coach must not attempt the Dalton Highway — it stays at the Fairbanks base. The Arctic Circle '
                             'and Coldfoot run is two long gravel days with one night at Coldfoot, so Blanca and Gail stay at the '
                             'Fairbanks RV site for that night.')
        if sid in parked_ids:
            parked_iss.setdefault(sid, []).append(x); continue
        if sid in MOVED_TO_EXT:
            keep_ext.append(x); continue
        keep_main.append(x)
    for x in keep_ext:
        if x.get('stop_id') in parked_ids:
            parked_iss.setdefault(x['stop_id'], []).append(x)
    keep_ext = [x for x in keep_ext if x.get('stop_id') not in parked_ids]
    # Issues pinned to a parked East stop but about the whole stage: re-point them.
    for x in list(parked_iss.get('leadville-co', [])):
        if x['id'] in ('front-stage-compression', 'water-winterization-strategy', 'leadville-elevation-may'):
            x['stop_id'], x['stop_name'] = 'buena-vista-co', by_ext['buena-vista-co']['name']
            keep_ext.append(x); parked_iss['leadville-co'].remove(x)
    for x in list(parked_iss.get('scottsbluff-ne', [])):
        if x['id'] == 'next-mi-is-straight-line':
            x['stop_id'], x['stop_name'] = 'custer-sd', by_ext['custer-sd']['name']
            keep_ext.append(x); parked_iss['scottsbluff-ne'].remove(x)

    # Rewrite the issues whose text was about the old dates.
    def upd(lst, iid, **kw):
        for x in lst:
            if x['id'] == iid:
                x.update(kw); return True
        return False
    upd(keep_main, 'gtsr-may-and-length',
        issue='Going-to-the-Sun Road will probably still be shut on 7 June — and the coach can never drive it',
        analysis='NPS: snow removal typically runs until Logan Pass opens between mid-June and early July (22 June in 2026). '
                 'Vehicles over 21 ft are banned between Avalanche Creek and Rising Sun in every month.',
        solution='Plan the west side (Lake McDonald, Trail of the Cedars, Avalanche Lake) and bike the car-free road as far as '
                 'crews have cleared it. East side (Two Medicine, Many Glacier, St. Mary) in the truck on the way to Waterton.')
    upd(keep_main, 'liard-window',
        analysis='Liard River Hot Springs sells out within minutes of its window opening. The stay is now 20–22 June 2027 '
                 '(2 nights since the Dec 2026 re-plan), so the window moves with it — re-derive the exact morning from BC Parks\' '
                 'rolling window before March 2027.')
    upd(keep_main, 'denali-booking',
        analysis='Denali campgrounds and buses are booked through the park concessioner, not recreation.gov. NPS: bus and '
                 'campground reservations for summer 2027 opened on 1 December 2026, and full bus service along the whole '
                 'Park Road resumes in 2027. The stay is now 15–23 August.',
        solution='Book Riley Creek and the bus days now — the window is already open.')
    for iid in ('parks-canada-three-alarms', 'parks-canada-release'):
        upd(keep_main, iid, analysis=(
            'Since the Dec 2026 re-plan Waterton is 10–13 June and Jasper (25–28 Sep) and Banff (28 Sep – 1 Oct) are on the '
            'return. All three are still booked on the January/February launch mornings, which run park by park at 8 am MT. '
            'Book Tunnel Mountain Trailer Court (50 ft) at Banff; its 2026 season ran to 5 October.'))

    # ---- national parks: moved stops' parks belong to the extension now
    ext_np_names = {p['name'] for p in ext['NATIONAL_PARKS']}
    for p in nps:
        if p.get('stopId') in MOVED_TO_EXT:
            q = dict(p)
            p['visited'], p['stopId'] = False, None
            if q['name'] in ext_np_names:
                for e in ext['NATIONAL_PARKS']:
                    if e['name'] == q['name']:
                        e['visited'], e['stopId'] = True, q['stopId']
            else:
                ext['NATIONAL_PARKS'].append(q)

    # ---- bookings follow their stop
    by_all = {**{s['id']: (s, 'main') for s in main_out}, **{s['id']: (s, 'east') for s in ext['STOPS']}}
    parked_bk = {}
    nb = []
    for b in bookings:
        if b['id'] in parked_ids:
            parked_bk.setdefault(b['id'], []).append(b); continue
        if b['id'] in by_all:
            s, trip = by_all[b['id']]
            b['arrive'], b['depart'], b['nights'] = s['arrive'], s['depart'], s['nights']
            if b.get('trip') in ('main', 'east', 'ext'):
                b['trip'] = 'main' if trip == 'main' else ('ext' if b.get('trip') == 'ext' else 'east')
        nb.append(b)

    # ---- the parked record
    parked = []
    for sid in parked_ids:
        s = pool.get(sid) or epool.get(sid)
        a, d_, n, leg, trip = old_dates[sid]
        reason, where = PARK[sid]
        parked.append({'stop': s, 'parked': {
            'when': '2026-12-06', 'why': reason, 'whereNext': where,
            'wasArrive': a, 'wasDepart': d_, 'wasNights': n, 'wasLeg': leg, 'wasTrip': trip},
            'highlights': parked_hl.get(sid, []), 'issues': parked_iss.get(sid, []),
            'bookings': parked_bk.get(sid, [])})
    PARKED_DB.write_text(json.dumps({
        '_what': 'Stops taken off both routes, kept whole so no research is lost. build_parked.py renders them '
                 'in the "Not on the route" section of All Stops. To bring one back, move its "stop" object '
                 'into STOPS or EXT_DATA.STOPS and re-date.',
        'stops': parked}, ensure_ascii=False, indent=1) + '\n')

    # ---- weather rollups
    def rollup(lst):
        c = {'green': 0, 'orange': 0, 'red': 0}; push = []
        for s in lst:
            w = s.get('weather') or {}
            f = w.get('flag')
            if f in c:
                c[f] += 1
            if f in ('orange', 'red'):
                push.append({'stop_id': s['id'], 'stop_name': s['name'], 'arrive': s['arrive'], 'flag': f, 'reason': w.get('reason')})
        return {'counts': c, 'push_list': push}

    # ---- leg alerts
    la = json.loads(raw['LA'])
    la['leg1'] = [{'kind': 'plan', 'icon': '⚑', 'text': '<b>A driving leg, by design.</b> Since the Dec 2026 re-plan the trip leaves around 1 June and goes fairly directly north: Caprock Canyons for two nights, then four travel nights to Montana. The spring Colorado, Wyoming, Idaho and Yellowstone stops moved to May–June 2028.'}]
    la['leg2'] = [
        {'kind': 'rig', 'icon': '⚠', 'text': '<b>Going-to-the-Sun Road is truck-only and probably still shut.</b> RVs are banned on the alpine section (21 ft limit), and Logan Pass typically opens between mid-June and early July — after the 7–10 June stay. Bike the car-free road instead.'},
        {'kind': 'book', 'icon': '◉', 'text': '<b>Waterton is a Parks Canada booking</b> — same fixed winter launch morning as Jasper and Banff, which are now on the late-September return.'}]
    la['leg3'] = [x for x in la.get('leg3', []) if 'Pretty Rocks' not in x.get('text', '')]
    la['leg3'].insert(0, {'kind': 'book', 'icon': '◉', 'text': '<b>Denali bookings are already open.</b> NPS opened 2027 bus and campground reservations on 1 December 2026, and full bus service on the Park Road resumes in 2027. The stay is 15–23 August.'})
    la['leg4'] = la.get('leg4', []) + [{'kind': 'book', 'icon': '◉', 'text': '<b>Jasper and Banff are Parks Canada bookings</b> made on the January/February launch mornings, months before this leg. Book Tunnel Mountain Trailer Court (50 ft) at Banff — its 2026 season ran to 5 October.'}]

    # ---- write
    h = h.replace(raw['STOPS'], json.dumps(main_out, ensure_ascii=False), 1)
    h = h.replace(raw['EXT'], json.dumps(ext, ensure_ascii=False, indent=1), 1)
    h = h.replace(raw['ISSUES'], json.dumps(keep_main, ensure_ascii=False), 1)
    h = h.replace(raw['EXTISS'], json.dumps(keep_ext, ensure_ascii=False), 1)
    h = h.replace(raw['HL'], json.dumps(hl, ensure_ascii=False), 1)
    h = h.replace(raw['EXTHL'], json.dumps(exthl, ensure_ascii=False), 1)
    h = h.replace(raw['NP'], json.dumps(nps, ensure_ascii=False), 1)
    h = h.replace(raw['BK'], json.dumps(nb, ensure_ascii=False), 1)
    h = h.replace(raw['LA'], json.dumps(la, ensure_ascii=False, indent=1), 1)
    h = h.replace(raw['WR'], json.dumps(rollup(main_out), ensure_ascii=False), 1)
    h = h.replace(raw['EWR'], json.dumps(rollup(ext['STOPS']), ensure_ascii=False), 1)
    for old, new in [("leg1:'Southwest & Rockies (outbound)'", "leg1:'Drive north (Texas → Montana)'"),
                     ("leg2:'Rockies → Canadian Rockies'", "leg2:'Glacier, Waterton & Alberta'"),
                     ("leg4:'Klondike / Cassiar Return'", "leg4:'Klondike, Cassiar & Canadian Rockies return'"),
                     ("leg1:'SW & Rockies'", "leg1:'Drive north'"),
                     ("leg2:'Canadian Rockies'", "leg2:'Glacier & Alberta'"),
                     ("leg4:'Klondike'", "leg4:'Klondike & Rockies'"),
                     ("colorado: 'Colorado high country'", "colorado: 'Southern Rockies, Idaho & Yellowstone'"),
                     ("colorado: 'Colorado',", "colorado: 'Rockies & Yellowstone',")]:
        assert old in h, old
        h = h.replace(old, new, 1)
    SRC.write_text(h)

    tot = sum(s['nights'] for s in main_out)
    print(f"  main: {len(main_out)} stops, {tot} nights, {main_out[0]['arrive']} -> {main_out[-1]['depart']}")
    print(f"  east: {len(ext['STOPS'])} stops, {ext['STOPS'][0]['arrive']} -> {ext['STOPS'][-1]['depart']}")
    print(f"  parked: {len(parked)} -> {', '.join(parked_ids)}")
    for s in main_out[:45]:
        print(f"    {s['arrive']} {s['nights']:>2} {s['leg']:5} {s['id']}")
    for s in ext['STOPS'][:30]:
        print(f"    {s['arrive']} {s['nights']:>2} {s['leg']:10} {s['id']}")


if __name__ == '__main__':
    main()
