#!/usr/bin/env python3
"""
Render the stops that are no longer on either route.

    cd tools && python3 build_parked.py

When the itinerary changes, a stop that no longer fits is not deleted: its full
research - campground work, trails, drives, highlights, issues, the dates it used
to have and why it came off - goes into tools/parked_db.json, and this script
shows it at the bottom of the All Stops tab as "Not on the route". Bringing one
back is a data move, not a re-research.

Idempotent: everything it writes sits between explicit start/end markers.
Standard library only.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'desktop' / 'index.html'
DB = ROOT / 'tools' / 'parked_db.json'

M_HTML = ('<!-- parked stops start — build_parked.py -->', '<!-- parked stops end — build_parked.py -->')
M_JS = ('/* parked stops start — build_parked.py */', '/* parked stops end — build_parked.py */')

HTML = '<div class="parked-wrap"></div>'

JS = r"""
const PARKED = __PARKED__;
(function(){
  function e(s){ return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
  function d(x){ try{ return new Date(x+'T00:00:00').toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'}); }catch(_){ return x; } }
  function list(title, arr, f){
    if(!arr || !arr.length) return '';
    return '<div class="pk-sub">'+e(title)+'</div><ul class="pk-ul">'+arr.map(f).join('')+'</ul>';
  }
  function link(name, url){ return url ? '<a href="'+e(url)+'" target="_blank" rel="noopener">'+e(name)+'</a>' : e(name); }
  function card(p){
    const s = p.stop, k = p.parked;
    return '<details class="pk-card"><summary><span class="pk-name">'+e(s.name)+'</span>'+
      '<span class="pk-was">was '+d(k.wasArrive)+' · '+k.wasNights+' nt'+(k.wasNights===1?'':'s')+' · '+(k.wasTrip==='main'?'Alaska loop':'East Extension')+'</span></summary>'+
      '<div class="pk-body">'+
      '<div class="pk-why"><b>Why it came off:</b> '+e(k.why)+'</div>'+
      '<div class="pk-why"><b>Where it could go:</b> '+e(k.whereNext)+'</div>'+
      (s.blurb?'<p class="pk-p">'+e(s.blurb)+'</p>':'')+
      (s.camp?'<div class="pk-why"><b>Campground researched:</b> '+e(s.camp)+'</div>':'')+
      (s.campResearch && s.campResearch.verdict?'<p class="pk-p">'+e(s.campResearch.verdict)+'</p>':'')+
      list('Trails', s.alltrails, t=>'<li>'+link(t.name, t.url)+(t.difficulty?' · '+e(t.difficulty):'')+(t.distance?' · '+e(t.distance):'')+'</li>')+
      list('4x4 / forest roads', s.offroad, t=>'<li>'+link(t.name, t.url)+(t.tag?' — '+e(t.tag):'')+'</li>')+
      list('Scenic drives', s.scenicDrives, t=>'<li>'+link(t.name, t.url)+(t.tag?' — '+e(t.tag):'')+'</li>')+
      list('Things to do', s.activities, t=>'<li>'+e(t.name||t)+(t.detail?' — '+e(t.detail):'')+'</li>')+
      list('Highlights', p.highlights, t=>'<li>'+link(t.name, t.link)+(t.summary?' — '+e(t.summary):'')+'</li>')+
      list('Issues that were open', p.issues, t=>'<li><b>'+e(t.issue)+'</b> '+e(t.solution||'')+'</li>')+
      (s.note?'<p class="pk-p pk-note">'+e(s.note)+'</p>':'')+
      '</div></details>';
  }
  function render(){
    if(!PARKED.length) return;
    const html = '<div class="pk-head">Not on the route — kept for reference ('+PARKED.length+')</div>'+
      '<div class="pk-intro">Stops taken off both trips. Nothing was deleted: each keeps its full research, the dates it used to have and why it came off.</div>'+
      PARKED.map(card).join('');
    document.querySelectorAll('.parked-wrap').forEach(function(w){ w.innerHTML = html; });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded', render); else render();
})();
"""

CSS = r"""
.parked-wrap{margin:28px 0 12px;padding-top:14px;border-top:1px dashed rgba(255,255,255,.18)}
.pk-head{font-weight:700;font-size:15px;margin-bottom:4px}
.pk-intro{opacity:.7;font-size:13px;margin-bottom:10px}
.pk-card{border:1px solid rgba(255,255,255,.12);border-radius:8px;margin:6px 0;padding:8px 12px;background:rgba(255,255,255,.03)}
.pk-card summary{cursor:pointer;display:flex;gap:10px;flex-wrap:wrap;align-items:baseline}
.pk-name{font-weight:600}.pk-was{opacity:.6;font-size:12px}
.pk-body{margin-top:8px;font-size:13px;line-height:1.45}
.pk-why{margin:4px 0}.pk-p{margin:6px 0;opacity:.85}.pk-note{white-space:pre-wrap;opacity:.7}
.pk-sub{margin-top:8px;font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em;opacity:.75}
.pk-ul{margin:4px 0 0 18px;padding:0}
"""


def put(h, marks, block, anchor, before=True):
    a, b = marks
    if a in h:
        return re.sub(re.escape(a) + r'.*?' + re.escape(b), lambda m: a + block + b, h, count=1, flags=re.S)
    i = h.index(anchor)
    ins = a + block + b
    return h[:i] + ins + h[i:] if before else h[:i + len(anchor)] + ins + h[i + len(anchor):]


def main():
    db = json.loads(DB.read_text()) if DB.exists() else {'stops': []}
    parked = db.get('stops', [])
    h = SRC.read_text()
    h = put(h, M_HTML, HTML, '<div class="cards" id="cardsWrap"></div>', before=False)
    h = put(h, ('<!-- parked stops ext start — build_parked.py -->', '<!-- parked stops ext end — build_parked.py -->'),
            HTML, '<div class="cards" id="extCardsWrap"></div>', before=False)
    h = put(h, ('/* parked css start — build_parked.py */', '/* parked css end — build_parked.py */'),
            CSS, '</style>')
    js = JS.replace('__PARKED__', json.dumps(parked, ensure_ascii=False).replace('</', '<\\/'))
    h = put(h, M_JS, js, '</body>')
    # the JS block must sit inside its own <script> tag
    h = h.replace('/* parked stops start — build_parked.py */', '<script>/* parked stops start — build_parked.py */', 1) \
        if '<script>/* parked stops start' not in h else h
    h = h.replace('/* parked stops end — build_parked.py */</body>', '/* parked stops end — build_parked.py */</script></body>', 1)
    SRC.write_text(h)
    print(f'  {len(parked)} parked stop(s) rendered under All Stops')


if __name__ == '__main__':
    main()
