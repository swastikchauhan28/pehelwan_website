"""Optional Windows Edge visual/chapter check; uses installed websocket-client, no site dependency."""
from __future__ import annotations
import base64, json, shutil, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
import websocket

ROOT=Path.cwd()
ENGINEERING='--engineering' in sys.argv
SYSTEM='--system' in sys.argv
APPLICATIONS='--applications' in sys.argv
FLEET='--fleet' in sys.argv
FIELD_VISUALS='--field-visuals' in sys.argv
SITE_INFO='--site-info' in sys.argv
REVIEW_PREFIX='review-site-info' if SITE_INFO else 'review-fleet-tree-browser' if FLEET else 'review-field-visuals' if FIELD_VISUALS else 'review-applications-media' if APPLICATIONS else 'review-system-story' if SYSTEM else 'review-engineering-single' if ENGINEERING else 'review-rover-type'
WIDTH=390 if '--small' in sys.argv else 920 if '--tablet' in sys.argv else 500 if '--mobile' in sys.argv else 1600
HEIGHT=600 if '--short' in sys.argv else 1000
HEIGHT_SUFFIX='-short' if '--short' in sys.argv else ''
REDUCED='--reduced' in sys.argv
EDGE=Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
profile=Path(tempfile.mkdtemp(prefix='pehelwan-story-cdp-'))
assert profile.resolve().is_relative_to(Path(tempfile.gettempdir()).resolve())
process=None
ws=None
try:
    process=subprocess.Popen([str(EDGE),'--headless=new','--disable-gpu','--no-first-run','--hide-scrollbars','--remote-debugging-port=0','--remote-allow-origins=*',*(['--force-prefers-reduced-motion'] if REDUCED else []),f'--user-data-dir={profile}','about:blank'],creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    port_file=profile/'DevToolsActivePort'
    for _ in range(100):
        if port_file.exists(): break
        time.sleep(.1)
    port=int(port_file.read_text().splitlines()[0])
    pages=json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json',timeout=5))
    page=next(p for p in pages if p['type']=='page')
    ws=websocket.create_connection(page['webSocketDebuggerUrl'],timeout=15,origin='http://localhost')
    counter=0
    def send(method,params=None):
        global counter
        counter+=1
        mine=counter
        ws.send(json.dumps({'id':mine,'method':method,'params':params or {}}))
        while True:
            msg=json.loads(ws.recv())
            if msg.get('id')==mine:
                if 'error' in msg: raise RuntimeError(msg['error'])
                return msg.get('result',{})
    def evaluate(expression):
        result=send('Runtime.evaluate',{'expression':expression,'returnByValue':True})
        if 'exceptionDetails' in result: raise RuntimeError(result['exceptionDetails'])
        return result['result'].get('value')
    send('Page.enable')
    send('Runtime.enable')
    send('Emulation.setDeviceMetricsOverride',{'width':WIDTH,'height':HEIGHT,'deviceScaleFactor':1,'mobile':False})
    send('Page.navigate',{'url':(ROOT/'index.html').as_uri()})
    for _ in range(100):
        if evaluate('document.readyState')=='complete': break
        time.sleep(.1)
    time.sleep(1)
    results=[]
    def snap(label):
        png=base64.b64decode(send('Page.captureScreenshot',{'format':'png','captureBeyondViewport':False})['data'])
        (ROOT/'docs'/(f'{REVIEW_PREFIX}-{label}-{WIDTH}'+HEIGHT_SUFFIX+('-reduced' if REDUCED else '')+'.png')).write_bytes(png)
    move="""((id)=>{document.documentElement.style.scrollBehavior='auto';const el=document.getElementById(id);const h=document.querySelector('.site-header').getBoundingClientRect().height;window.scrollTo(0,window.scrollY+el.getBoundingClientRect().top-h-12);})"""
    for target,expected in [('vision','01'),('mission-bridge','01'),('current-build','02'),('engineering','02'),('system','03'),('technology','04'),('fleet-autonomy','04'),('field-work','05'),('applications','05'),('domain-film','05'),('status','06'),('current-build','02')]:
        assert evaluate("!document.querySelector('.header-brand .brand-credit') && document.querySelector('.header-brand').getAttribute('aria-label')==='Pehelwan, back to top'"), 'header company credit remains'
        evaluate(f'{move}({json.dumps(target)})')
        time.sleep(.7)
        state=evaluate("({chapter:document.querySelector('[data-chapter-link][aria-current]').dataset.chapterLink,currentCount:document.querySelectorAll('[data-chapter-link][aria-current]').length,overflow:document.documentElement.scrollWidth>innerWidth,header:Math.round(document.querySelector('.site-header').getBoundingClientRect().height),progress:document.querySelector('.page-story-progress>span').style.transform})")
        assert state['chapter']==expected,(target,state)
        assert state['currentCount']==1 and not state['overflow'],state
        assert evaluate("!/[0-9]/.test(document.querySelector('.site-header').innerText)"), 'visible header number'
        if target=='current-build':
            layout=evaluate("({video:document.querySelector('.demo-video').getBoundingClientRect().toJSON(),copy:document.querySelector('.demo-copy').getBoundingClientRect().toJSON()})")
            if WIDTH>900:
                assert abs(layout['video']['width']-layout['copy']['width'])<2,layout
                assert layout['video']['right']<=layout['copy']['left'],layout
            else: assert layout['video']['bottom']<=layout['copy']['top'],layout
        if target=='engineering':
            assert evaluate("document.querySelectorAll('img[src=\"assets/pehelwan-farm-utility-vehicle.png\"]').length") == 1
            assert evaluate("document.querySelector('.engineering-image img').naturalWidth") == 1672
            assert evaluate("!document.querySelector('img[src*=\"pehelwan-road-view\"], img[src*=\"pehelwan-prototype\"]')")
            assert evaluate("new Set([...document.querySelectorAll('#build-title,#engineering-title,#system-title,#technology-title,#status-title')].map(e=>getComputedStyle(e).fontSize)).size") == 1, 'inconsistent section heading scale'
        results.append({'target':target,'expected':expected,**state})
        if target in ['vision','mission-bridge','current-build','engineering','system','technology','field-work','applications','domain-film','status']:snap(target)
    if WIDTH<=1150:
        evaluate("document.querySelector('.menu-toggle').click()")
        time.sleep(.2)
        assert evaluate("document.querySelector('.menu-toggle').getAttribute('aria-expanded')")=='true'
        snap('menu')
        evaluate("document.querySelector('[data-chapter-link=\"04\"]').click()")
        time.sleep(.7)
        assert evaluate("document.querySelector('.menu-toggle').getAttribute('aria-expanded')")=='false'
        assert evaluate("document.querySelector('[data-chapter-link][aria-current]').dataset.chapterLink")=='04'
    if REDUCED:
        assert evaluate("[...document.querySelectorAll('video')].every(v=>v.paused)")
    if APPLICATIONS:
        application_names=['Industrial sites','Municipal services','Infrastructure inspection','Defence logistics']
        application_sources=['assets/application-industrial.png','assets/application-municipal.png','assets/application-infrastructure.png','assets/defence-logistics-cinematic-concept-poster.webp']
        assert evaluate("[...document.querySelectorAll('#applications .application-card h3')].map(e=>e.textContent.trim())")==application_names,'unexpected application cards'
        assert evaluate("!/agricultur/i.test(document.querySelector('#applications').innerText)"),'Agriculture retained in Applications'
        assert evaluate("document.querySelectorAll('#applications .application-card').length")==4
        assert evaluate("document.querySelectorAll('#applications .application-background').length")==4
        evaluate(f'{move}("applications")')
        time.sleep(1.5)
        snap('applications')
        application_media=[]
        for index,name in enumerate(application_names):
            evaluate(f"(()=>{{const card=document.querySelectorAll('#applications .application-card')[{index}];const header=document.querySelector('.site-header').getBoundingClientRect().height;window.scrollTo({{top:scrollY+card.getBoundingClientRect().top-header-12,behavior:'instant'}})}})()")
            time.sleep(1.5)
            for _ in range(40):
                loaded=evaluate(f"(()=>{{const image=document.querySelectorAll('#applications .application-background')[{index}];return image.complete&&image.naturalWidth>0&&image.naturalHeight>0}})()")
                if loaded: break
                time.sleep(.1)
            assert loaded,('application background failed to load',name)
            state=evaluate(f"(()=>{{const card=document.querySelectorAll('#applications .application-card')[{index}];const image=card.querySelector('.application-background');const bounds=card.getBoundingClientRect();const text=[...card.querySelectorAll('.application-tag,h3,p')];return {{name:card.querySelector('h3').textContent.trim(),src:image.getAttribute('src'),alt:image.getAttribute('alt'),hidden:image.getAttribute('aria-hidden'),loading:image.loading,naturalWidth:image.naturalWidth,naturalHeight:image.naturalHeight,backgroundPosition:getComputedStyle(image).position,cardOverflow:(card.scrollWidth>card.clientWidth+1||card.scrollHeight>card.clientHeight+1)&&!['hidden','clip'].includes(getComputedStyle(card).overflow),textCount:text.length,textFits:text.every(e=>{{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.left>=bounds.left-1&&r.right<=bounds.right+1&&r.top>=bounds.top-1&&r.bottom<=bounds.bottom+1&&e.scrollWidth<=e.clientWidth+1&&s.visibility==='visible'&&s.display!=='none'&&Number(s.opacity)>.99}})}}}})()")
            assert state['alt']=='' and state['hidden']=='true' and state['loading']=='lazy',state
            assert state['src']==application_sources[index],state
            assert state['backgroundPosition']=='absolute' and not state['cardOverflow'] and state['textCount']>=3 and state['textFits'],state
            assert evaluate('document.documentElement.scrollWidth<=innerWidth'),('applications overflow',name)
            application_media.append(state)
            snap('application-'+name.lower().replace(' ','-'))
        cards=evaluate("[...document.querySelectorAll('#applications .application-card')].map(e=>e.getBoundingClientRect().toJSON())")
        assert all(cards[index]['bottom']<=cards[index+1]['top']+1 for index in range(3)),cards
        assert max(card['width'] for card in cards)-min(card['width'] for card in cards)<2,cards
        assert max(card['left'] for card in cards)-min(card['left'] for card in cards)<2,cards
        results.append({'applications':application_names,'layout':'stacked','backgrounds':application_media,'text_bounds':'passed'})
    if FLEET:
        media=evaluate("(()=>{const v=document.querySelector('#fleet-autonomy video');return {source:v.querySelector('source').getAttribute('src'),poster:v.getAttribute('poster'),still:document.querySelector('#fleet-autonomy .technology-still').getAttribute('href'),auto:v.classList.contains('auto-video'),muted:v.muted,loop:v.loop,inline:v.playsInline,controls:v.controls}})()")
        assert media['source']=='assets/pehelwan-fleet-tree-utility-refined-concept.webm',media
        assert media['poster']==media['still']=='assets/pehelwan-fleet-tree-utility-refined-concept-poster.webp',media
        assert media['auto'] and media['muted'] and media['loop'] and media['inline'] and not media['controls'],media
        evaluate("(()=>{const v=document.querySelector('#fleet-autonomy video');const h=document.querySelector('.site-header').getBoundingClientRect().height;window.scrollTo({top:scrollY+v.getBoundingClientRect().top-h-12,behavior:'instant'})})()")
        state=None
        for _ in range(40):
            time.sleep(.25)
            state=evaluate("(()=>{const v=document.querySelector('#fleet-autonomy video');return {paused:v.paused,time:v.currentTime,readyState:v.readyState,width:v.videoWidth,height:v.videoHeight,bounds:v.getBoundingClientRect().toJSON(),overflow:document.documentElement.scrollWidth>innerWidth}})()")
            if (REDUCED and state['paused']) or (state['readyState']>=2 and not state['paused'] and state['time']>.03):
                break
        assert not state['overflow'] and state['bounds']['left']>=-1 and state['bounds']['right']<=WIDTH+1,state
        if REDUCED:
            assert state['paused'] and state['time']==0,state
        else:
            assert state['readyState']>=2 and (state['width'],state['height'])==(1280,720),state
            assert not state['paused'] and state['time']>.03,state
            time.sleep(.6)
            assert evaluate("document.querySelector('#fleet-autonomy video').currentTime")>state['time'],'fleet video stalled'
        snap('fleet')
        results.append({'fleet_video':media,'playback':'paused poster' if REDUCED else 'playing','viewport':WIDTH})
    if SYSTEM:
        architecture_source='source[src="assets/pehelwan-system-concept.webm"]'
        vision_source='source[src="assets/pehelwan-vision-concept.webm"]'
        assert evaluate(f'document.querySelectorAll({json.dumps(architecture_source)}).length')==1,'architecture video duplicated'
        assert evaluate(f'document.querySelectorAll({json.dumps("#system "+architecture_source)}).length')==1,'architecture video not in System'
        assert evaluate(f'document.querySelectorAll({json.dumps("#technology "+architecture_source)}).length')==0,'old architecture slide retained'
        assert evaluate("!document.querySelector('.system-map,.system-layers')"),'replaced System diagram or accordion retained'
        assert evaluate("![...document.querySelectorAll('.technology-copy h3')].some(e=>e.textContent.trim()==='Intelligence connected to action.')"),'standalone architecture heading retained'
        assert evaluate("![...document.querySelectorAll('.technology-tag')].some(e=>e.textContent.trim()==='AI & AUTONOMY ARCHITECTURE')"),'standalone architecture tag retained'
        assert evaluate(f'document.querySelectorAll({json.dumps("#field-work "+vision_source)}).length')==1,'crop-row slide not in agriculture'
        media=evaluate("(()=>{const v=document.querySelector('.system-architecture video');return {auto:v.classList.contains('auto-video'),concept:v.classList.contains('concept-video'),muted:v.muted,loop:v.loop,inline:v.playsInline,controls:v.controls,preload:v.preload,poster:v.getAttribute('poster'),caption:document.querySelector('.system-architecture figcaption').textContent,still:document.querySelector('.system-architecture .technology-still').getAttribute('href')}})()")
        assert all(media[key] for key in ['auto','concept','muted','loop','inline']) and not media['controls'],media
        assert media['preload']=='none' and media['poster']=='assets/pehelwan-system-concept-poster.webp',media
        assert media['still']==media['poster'] and 'ANIMATED AUTONOMY ARCHITECTURE' in media['caption'] and '/ CONCEPT ONLY' not in media['caption'],media
        scroll_figure="""((selector)=>{const e=document.querySelector(selector);const h=document.querySelector('.site-header').getBoundingClientRect().height;window.scrollTo({top:scrollY+e.getBoundingClientRect().top-h-12,behavior:'instant'})})"""
        expected_system=['Perceive','Navigation','Operator control','Task hardware']
        assert evaluate("[...document.querySelectorAll('.system-story [data-feature-step]')].map(e=>e.dataset.featureLabel)")==expected_system
        def system_state():
            return evaluate("(()=>{const story=document.querySelector('.system-story');const rows=[...story.querySelectorAll('[data-feature-step]')];const stage=story.querySelector('[data-feature-stage]').getBoundingClientRect();return {enhanced:story.classList.contains('is-feature-story'),visible:rows.filter(e=>getComputedStyle(e).visibility==='visible'&&getComputedStyle(e).display!=='none').map(e=>e.dataset.featureLabel),aria:rows.map(e=>e.getAttribute('aria-hidden')),top:stage.top,bottom:stage.bottom,header:document.querySelector('.site-header').getBoundingClientRect().bottom,height:innerHeight,previous:story.querySelector('[data-feature-previous]').disabled,next:story.querySelector('[data-feature-next]').disabled,position:story.querySelector('[data-feature-position]').textContent}})()")
        def system_plain():
            return evaluate("(()=>{const story=document.querySelector('.system-story');const rows=[...story.querySelectorAll('[data-feature-step]')];return !story.classList.contains('is-feature-story')&&rows.length===4&&rows.every(e=>{const s=getComputedStyle(e);return s.visibility==='visible'&&s.display!=='none'&&e.getAttribute('aria-hidden')!=='true'&&[...e.children].every(c=>{const cs=getComputedStyle(c);return cs.visibility==='visible'&&cs.opacity==='1'&&cs.animationName==='none'})})})()")
        def check_system_step(label):
            state=system_state()
            assert state['enhanced'] and state['visible']==[label],state
            assert state['aria']==['false' if name==label else 'true' for name in expected_system],state
            assert state['top']>=state['header']+7 and state['bottom']<=state['height']-7,state
            assert label in state['position'],state
            assert evaluate("document.querySelector('[data-chapter-link][aria-current]').dataset.chapterLink")=='03','System story changed chapter early'
            assert evaluate('document.documentElement.scrollWidth<=innerWidth'),'System story overflow'
        def system_bounds():
            return evaluate("(()=>{const story=document.querySelector('.system-story');const stage=story.querySelector('[data-feature-stage]');return {start:scrollY+story.getBoundingClientRect().top-parseFloat(getComputedStyle(story).getPropertyValue('--feature-pin-top')),distance:(story.getBoundingClientRect().height-stage.getBoundingClientRect().height)/4}})()")
        def system_scroll(y):
            evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})")
            time.sleep(.15)
        def traverse_system(capture=False):
            bounds=system_bounds()
            assert 219<=bounds['distance']<=361,bounds
            for indices in [range(4),range(3,-1,-1)]:
                for index in indices:
                    for fraction in [.05,.5,.95]:
                        system_scroll(bounds['start']+bounds['distance']*(index+fraction))
                        check_system_step(expected_system[index])
                    if capture:
                        time.sleep(.5)
                        snap('system-'+str(index+1))
                if capture: capture=False
            return bounds
        enhanced=system_state()['enhanced']
        if REDUCED or not enhanced:
            assert system_plain(),'static System story concealed a description'
            assert REDUCED or HEIGHT==600,'System story unexpectedly failed to enhance'
        else:
            bounds=traverse_system(capture=True)
            assert system_state()['previous'] and not system_state()['next']
            for selector,label in [('[data-feature-next]','Navigation'),('[data-feature-previous]','Perceive')]:
                evaluate(f'document.querySelector({json.dumps(".system-story "+selector)}).click()')
                for _ in range(60):
                    if system_state()['visible']==[label]: break
                    time.sleep(.05)
                time.sleep(.5)
                check_system_step(label)
            # Ordinary scrolling must escape the sticky sequence into Technology.
            evaluate(f'{move}("technology")')
            time.sleep(.2)
            assert system_state()['bottom']<system_state()['header'],'System panel remained visible below the header after scrolling away'
            assert evaluate("document.querySelector('[data-chapter-link][aria-current]').dataset.chapterLink")=='04'
        for label,selector in [('architecture','.system-architecture'),('crop-row','#field-work .technology-story')]:
            evaluate(f'{scroll_figure}({json.dumps(selector)})')
            time.sleep(1.2)
            assert evaluate('document.documentElement.scrollWidth<=innerWidth'),('system diagram overflow',label)
            layout=evaluate("({story:document.querySelector('.system-story').getBoundingClientRect().toJSON(),animation:document.querySelector('.system-architecture').getBoundingClientRect().toJSON()})")
            if WIDTH>900:
                assert layout['story']['right']<=layout['animation']['left'],layout
            else:
                assert layout['animation']['bottom']<=layout['story']['top'],layout
            if label=='architecture':
                if REDUCED:
                    assert evaluate("document.querySelector('.system-architecture video').paused"),'reduced-motion architecture video playing'
                    playback={'mode':'reduced-motion poster','paused':True}
                else:
                    for _ in range(30):
                        playback=evaluate("(()=>{const v=document.querySelector('.system-architecture video');return {time:v.currentTime,paused:v.paused,readyState:v.readyState}})()")
                        if not playback['paused'] and playback['time']>0.03: break
                        time.sleep(.1)
                    assert not playback['paused'] and playback['time']>0.03,('architecture video did not start',playback)
                    time.sleep(.25)
                    assert evaluate("document.querySelector('.system-architecture video').currentTime")!=playback['time'],'architecture video time stalled'
            snap(label)
        # Preference changes and a script-disabled reload must keep every description readable.
        send('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-reduced-motion','value':'reduce'}]})
        time.sleep(.2)
        assert system_plain(),'reduced-motion System fallback concealed text'
        evaluate(f'{scroll_figure}(".system-story")')
        snap('system-static')
        send('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-reduced-motion','value':'no-preference'}]})
        time.sleep(.2)
        restored_enhancement=system_state()['enhanced']
        assert restored_enhancement or (system_plain() and HEIGHT==600),'System story did not restore after preference change'
        # At a short height, pinning is acceptable only if the shorter content still fits.
        send('Emulation.setDeviceMetricsOverride',{'width':390,'height':360,'deviceScaleFactor':1,'mobile':False})
        time.sleep(.3)
        if system_state()['enhanced']: traverse_system()
        else: assert system_plain(),'short-viewport resize concealed a System description'
        assert evaluate('document.documentElement.scrollWidth<=innerWidth'),'short-viewport resize overflow'
        send('Emulation.setDeviceMetricsOverride',{'width':WIDTH,'height':HEIGHT,'deviceScaleFactor':1,'mobile':False})
        time.sleep(.3)
        assert system_state()['enhanced']==restored_enhancement,'System enhancement did not recover after resizing'
        if restored_enhancement: traverse_system()
        else: assert system_plain(),'restored static System layout concealed text'
        send('Emulation.setScriptExecutionDisabled',{'value':True})
        send('Page.reload')
        for _ in range(100):
            if evaluate("document.readyState==='complete'&&!document.documentElement.classList.contains('js')"): break
            time.sleep(.1)
        assert system_plain(),'JavaScript-off System fallback concealed text'
        # Restore the initial environment so optional Engineering/field checks remain independent.
        send('Emulation.setScriptExecutionDisabled',{'value':False})
        send('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-reduced-motion','value':'reduce' if REDUCED else 'no-preference'}]})
        send('Page.reload')
        for _ in range(100):
            if evaluate("document.readyState==='complete'&&document.documentElement.classList.contains('js')"): break
            time.sleep(.1)
        time.sleep(.5)
        results.append({'system_story':'single reversible panels' if enhanced else 'readable static list','system_layout':'side-by-side' if WIDTH>900 else 'animation above text','architecture_video':'one in System','crop_row':'retained','architecture_playback':playback,'preference_change':'passed','short_resize_fallback':'390x360 readable; original viewport restored','javascript_off':'four descriptions readable'})
    if ENGINEERING:
        expected=['GEOMETRY','DRIVETRAIN','INTERFACE','POWER']
        assert evaluate("[...document.querySelectorAll('.engineering-list>div>span')].map(e=>e.textContent)")==expected
        assert evaluate("!document.querySelector('.engineering-copy').classList.contains('in-view')"), 'parent still animates all rows'
        def read_all_steps():
            return evaluate("(()=>{const rows=[...document.querySelectorAll('.engineering-list>div')];const text=rows.flatMap(e=>[...e.children]);return rows.length===4&&text.length===12&&!document.querySelector('.engineering-story').classList.contains('is-feature-story')&&rows.every(e=>getComputedStyle(e).visibility==='visible'&&getComputedStyle(e).display!=='none'&&e.getAttribute('aria-hidden')!=='true')&&text.every(e=>{const s=getComputedStyle(e);return s.visibility==='visible'&&s.opacity==='1'&&s.transform==='none'&&s.animationName==='none'})})()")
        def feature_state():
            return evaluate("(()=>{const story=document.querySelector('.engineering-story');const rows=[...story.querySelectorAll('.engineering-list>div')];const visible=rows.filter(e=>{const s=getComputedStyle(e);return s.visibility==='visible'&&s.display!=='none'&&Number(s.opacity)>0});const stage=story.querySelector('.engineering-story-stage').getBoundingClientRect();return {enhanced:story.classList.contains('is-feature-story'),visible:visible.map(e=>e.querySelector('span').textContent),aria:rows.map(e=>e.getAttribute('aria-hidden')),top:stage.top,bottom:stage.bottom,header:document.querySelector('.site-header').getBoundingClientRect().bottom,height:innerHeight,overflow:document.documentElement.scrollWidth>innerWidth,previous:story.querySelector('[data-feature-previous]').disabled,next:story.querySelector('[data-feature-next]').disabled}})()")
        def check_single(label=None,fit=True):
            state=feature_state()
            assert state['enhanced'] and len(state['visible'])==1,state
            current=state['visible'][0]
            if label is not None: assert current==label,(label,state)
            assert state['aria']==['false' if name==current else 'true' for name in expected],state
            assert not state['overflow'],state
            if fit:
                assert state['top']>=state['header']+7 and state['bottom']<=state['height']-7,state
            return current
        def story_bounds():
            return evaluate("(()=>{const story=document.querySelector('.engineering-story');const stage=story.querySelector('.engineering-story-stage');return {start:scrollY+story.getBoundingClientRect().top-parseFloat(getComputedStyle(story).getPropertyValue('--engineering-pin-top')),distance:(story.getBoundingClientRect().height-stage.getBoundingClientRect().height)/4}})()")
        def go_to(y):
            evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})")
            time.sleep(.12)
        def traverse_story(capture=False):
            bounds=story_bounds()
            assert 219<=bounds['distance']<=361,bounds
            forward=[]
            reverse=[]
            # Sample early/middle/late positions in each segment, not just selected endpoints.
            for index,label in enumerate(expected):
                for fraction in [.02,.25,.5,.85,.98]:
                    go_to(bounds['start']+bounds['distance']*(index+fraction))
                    check_single(label)
                forward.append(label)
                if capture: snap(label.lower())
            assert feature_state()['next'] and not feature_state()['previous']
            for index in range(3,-1,-1):
                for fraction in [.98,.5,.02]:
                    go_to(bounds['start']+bounds['distance']*(index+fraction))
                    check_single(expected[index])
                reverse.append(expected[index])
            assert feature_state()['previous'] and not feature_state()['next']
            return bounds,forward,reverse
        forward=[]
        reverse=[]
        if REDUCED:
            assert read_all_steps(),'initial reduced-motion fallback hid a feature'
            evaluate(f'{move}("engineering")')
            time.sleep(.2)
            snap('plain-list')
        else:
            bounds,forward,reverse=traverse_story(capture=True)
            assert forward==expected and reverse==expected[::-1]
            # Controls must navigate the same story and keep exactly one visible throughout.
            for selector,label in [('[data-feature-next]','DRIVETRAIN'),('[data-feature-previous]','GEOMETRY')]:
                evaluate(f'document.querySelector({json.dumps(selector)}).click()')
                for _ in range(60):
                    current=check_single()
                    if current==label: break
                    time.sleep(.05)
                assert current==label,('feature control',selector,current)
                time.sleep(.5)
                check_single(label)
            # The sticky panel must release and allow ordinary scrolling to the next section.
            go_to(bounds['start']+bounds['distance']*4+HEIGHT)
            check_single('POWER',fit=False)
            assert feature_state()['bottom']<0,'feature panel trapped the scroll'
            evaluate(f'{move}("system")')
            time.sleep(.2)
            assert evaluate("document.querySelector('[data-chapter-link][aria-current]').dataset.chapterLink")=='03'
        # Live preference changes must restore all text and then the reversible single-card story.
        send('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-reduced-motion','value':'reduce'}]})
        time.sleep(.2)
        assert read_all_steps(),'reduced-motion text not fully visible'
        send('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-reduced-motion','value':'no-preference'}]})
        time.sleep(.2)
        _,resumed_forward,resumed_reverse=traverse_story()
        assert resumed_forward==expected and resumed_reverse==expected[::-1]
        # With scripting disabled, source content must remain visible in the same flow.
        send('Emulation.setScriptExecutionDisabled',{'value':True})
        send('Page.reload')
        for _ in range(100):
            if evaluate("document.readyState==='complete'&&!document.documentElement.classList.contains('js')"): break
            time.sleep(.1)
        assert evaluate("document.readyState==='complete'&&!document.documentElement.classList.contains('js')"),'JavaScript-off reload did not finish'
        assert read_all_steps(),'JavaScript-off fallback concealed engineering content'
        results.append({'engineering_forward':forward,'engineering_reverse':reverse,'single_feature_samples':'passed','preference_change':'passed','javascript_off':'12 text elements readable'})
    if FIELD_VISUALS:
        field_titles=['Sow along the line.','Know every plant.','Treat only what needs it.']
        field_descriptions=[
            'GPS-guided sowing between rows.',
            'Vision AI to detect plants and read their health.',
            'Weed detection linked to targeted micro-spray.',
        ]
        assert evaluate("[...document.querySelectorAll('#field-work .work-card h3')].map(e=>e.textContent.trim())")==field_titles,'field-work titles changed'
        assert evaluate("[...document.querySelectorAll('#field-work .work-card-copy p')].map(e=>e.textContent.trim())")==field_descriptions,'field-work descriptions changed'
        assert evaluate("document.querySelectorAll('#field-work .work-card').length")==3
        assert evaluate("!document.querySelector('#field-work .work-icon')"),'obsolete field-work icons retained'
        assert evaluate("!document.querySelector('#field-work .section-disclaimer')"),'removed field-work disclaimer retained'
        def field_graphic_state(index):
            return evaluate(f"""(()=>{{
                const card=document.querySelectorAll('#field-work .work-card')[{index}];
                const graphic=card.querySelector('.field-graphic');
                const svg=graphic.querySelector('svg');
                const bounds=card.getBoundingClientRect();
                const image=svg.getBoundingClientRect();
                const frame=graphic.getBoundingClientRect();
                const copy=card.querySelector('.work-card-copy').getBoundingClientRect();
                const motion=[...graphic.querySelectorAll('.field-motion')];
                const animations=motion.flatMap(e=>e.getAnimations());
                return {{
                    title:card.querySelector('h3').textContent.trim(),
                    role:svg.getAttribute('role'),label:svg.getAttribute('aria-label'),
                    viewBox:svg.getAttribute('viewBox'),
                    shapes:svg.querySelectorAll('path,line,rect,circle,ellipse,polygon,use').length,
                    card:bounds.toJSON(),frame:frame.toJSON(),image:image.toJSON(),copy:copy.toJSON(),
                    contentFits:[...card.querySelectorAll('.work-tag,h3,p')].every(e=>{{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.left>=bounds.left-1&&r.right<=bounds.right+1&&r.top>=bounds.top-1&&r.bottom<=bounds.bottom+1&&e.scrollWidth<=e.clientWidth+1&&s.visibility==='visible'&&s.display!=='none'}}),
                    motionElements:motion.length,
                    animationNames:motion.map(e=>getComputedStyle(e).animationName),
                    animations:animations.map(a=>({{state:a.playState,time:a.currentTime}})),
                    overflow:document.documentElement.scrollWidth>innerWidth
                }};
            }})()""")
        evaluate(f'{move}("field-work")')
        time.sleep(1.3)
        snap('overview')
        field_states=[]
        for index,label in enumerate(['sowing','observation','micro-spray']):
            evaluate(f"(()=>{{const card=document.querySelectorAll('#field-work .work-card')[{index}];const h=document.querySelector('.site-header').getBoundingClientRect().height;window.scrollTo({{top:scrollY+card.getBoundingClientRect().top-h-12,behavior:'instant'}})}})()")
            time.sleep(1.4)
            state=field_graphic_state(index)
            assert state['role']=='img' and 'concept' in (state['label'] or '').lower(),state
            assert state['viewBox'] and state['shapes']>5,state
            assert state['contentFits'] and not state['overflow'],state
            frame,image,copy,card=(state[k] for k in ['frame','image','copy','card'])
            assert frame['width']>200 and frame['height']>100,state
            assert frame['left']>=card['left']-1 and frame['right']<=card['right']+1 and frame['top']>=card['top']-1 and frame['bottom']<=card['bottom']+1,state
            assert image['left']>=frame['left']-1 and image['right']<=frame['right']+1 and image['top']>=frame['top']-1 and image['bottom']<=frame['bottom']+1,state
            if 600<WIDTH<=1150:
                assert frame['right']<=copy['left']+1 and frame['top']<copy['bottom'] and copy['top']<frame['bottom'],('tablet illustration/copy layout',state)
            else:
                assert frame['bottom']<=copy['top']+1,('stacked illustration/copy layout',state)
            assert state['motionElements']>0,state
            if REDUCED:
                assert all(name=='none' for name in state['animationNames']) and not state['animations'],('reduced-motion illustration animated',state)
            else:
                assert state['animations'] and all(a['state']=='running' for a in state['animations']),('visible illustration not running',state)
                time.sleep(.2)
                advanced=field_graphic_state(index)['animations']
                assert len(advanced)==len(state['animations']) and all(a['time']>b['time']+50 for a,b in zip(advanced,state['animations'])),('illustration timeline did not advance',state,advanced)
            snap(label)
            field_states.append(state)
        cards=evaluate("[...document.querySelectorAll('#field-work .work-card')].map(e=>e.getBoundingClientRect().toJSON())")
        if WIDTH>1150:
            assert max(c['top'] for c in cards)-min(c['top'] for c in cards)<2,cards
            assert all(cards[i]['right']<=cards[i+1]['left']+1 for i in range(2)),cards
        else:
            assert all(cards[i]['bottom']<=cards[i+1]['top']+1 for i in range(2)),cards
        evaluate("window.scrollTo({top:0,behavior:'instant'})")
        time.sleep(.4)
        paused=[field_graphic_state(i)['animations'] for i in range(3)]
        assert all(a['state']=='paused' for group in paused for a in group),('offscreen animations still running',paused)
        time.sleep(.2)
        still=[field_graphic_state(i)['animations'] for i in range(3)]
        assert all(abs(a['time']-b['time'])<1 for before,after in zip(paused,still) for a,b in zip(before,after)),('offscreen timeline advanced',paused,still)
        # Disable JavaScript and reload: original diagrams and text must remain usable without observers.
        send('Emulation.setScriptExecutionDisabled',{'value':True})
        send('Page.reload')
        for _ in range(100):
            if evaluate("document.readyState==='complete'&&!document.documentElement.classList.contains('js')"): break
            time.sleep(.1)
        assert evaluate("document.readyState==='complete'&&!document.documentElement.classList.contains('js')"),'JavaScript-off reload did not finish'
        for index in range(3):
            state=field_graphic_state(index)
            assert state['contentFits'] and state['shapes']>5 and not state['overflow'],('JavaScript-off scene missing',state)
            assert all(a['state']=='paused' for a in state['animations']),('JavaScript-off animation running',state)
        evaluate(f'{move}("field-work")')
        snap('javascript-off')
        results.append({'field_visuals':'three distinct SVG task scenes','layout':'three columns' if WIDTH>1150 else 'scene beside copy' if WIDTH>600 else 'stacked','scenes':field_states,'offscreen_motion':'paused','javascript_off':'static illustrations and text readable'})
    if SITE_INFO:
        logo=evaluate("(()=>{const header=document.querySelector('.header-brand img');const footer=document.querySelector('.footer-product-logo img');return {header:header.getAttribute('src'),footer:footer.getAttribute('src'),icon:document.querySelector('link[rel=icon]').getAttribute('href'),natural:[header.naturalWidth,footer.naturalWidth],headerBox:header.getBoundingClientRect().toJSON(),footerBox:footer.getBoundingClientRect().toJSON()}})()")
        assert logo['header']==logo['footer']==logo['icon']=='assets/pehelwan-dark-badge-2026.png' and logo['natural']==[1254,1254],logo
        evaluate("document.querySelector('.site-footer').scrollIntoView({block:'start',behavior:'instant'})")
        time.sleep(.3)
        snap('footer-logo')
        expected_links={'.nav-cta':'#discuss','.status-copy .button':'#discuss','.footer-links a[href="#about"]':'#about','.footer-links a[href="#discuss"]':'#discuss'}
        for selector,href in expected_links.items():
            assert evaluate(f'document.querySelector({json.dumps(selector)}).getAttribute("href")')==href,(selector,href)
        evaluate('document.querySelector(\'.footer-links a[href="#about"]\').click()')
        time.sleep(.4)
        assert evaluate('location.hash')=='#about'
        about=evaluate("(()=>{const e=document.querySelector('#about');const r=e.getBoundingClientRect();return {top:r.top,bottom:r.bottom,header:document.querySelector('.site-header').getBoundingClientRect().height,overflow:document.documentElement.scrollWidth>innerWidth,text:e.innerText}})()")
        assert about['top']>=about['header']-2 and about['top']<about['header']+50 and not about['overflow'],about
        snap('about')
        if WIDTH<=1150: evaluate("document.querySelector('.menu-toggle').click()")
        evaluate("document.querySelector('.nav-cta').click()")
        time.sleep(.4)
        assert evaluate('location.hash')=='#discuss'
        discuss=evaluate("(()=>{const e=document.querySelector('#discuss');const r=e.getBoundingClientRect();return {top:r.top,bottom:r.bottom,header:document.querySelector('.site-header').getBoundingClientRect().height,overflow:document.documentElement.scrollWidth>innerWidth,text:e.innerText,calls:[...e.querySelectorAll('a[href^=\"tel:\"]')].map(a=>a.getAttribute('href'))}})()")
        assert discuss['top']>=discuss['header']-2 and discuss['top']<discuss['header']+50 and not discuss['overflow'],discuss
        assert discuss['calls']==['tel:+919322418319','tel:+919834512803'],discuss
        if WIDTH<=1150: assert evaluate("document.querySelector('.menu-toggle').getAttribute('aria-expanded')")=='false'
        snap('discuss')
        form=evaluate("(()=>{const e=document.querySelector('#interest-form');const button=e.querySelector('button[type=submit]');return {action:e.action,method:e.method,enabled:!button.disabled,required:[...e.querySelectorAll('[required]')].map(input=>input.name),inline_disclosure:!!document.querySelector('#interest-privacy'),overflow:document.documentElement.scrollWidth>innerWidth}})()")
        assert form=={'action':'https://formsubmit.co/ajax/updates@mamaapp.live','method':'post','enabled':True,'required':['name','email','use_case'],'inline_disclosure':False,'overflow':False},form
        assert not evaluate("document.querySelector('#interest-form').checkValidity()"),'empty form unexpectedly valid'
        evaluate(f'{move}("interest-form")')
        snap('interest-form')
        evaluate("document.querySelector('#interest-form button[type=submit]').scrollIntoView({block:'center',behavior:'instant'})")
        snap('interest-submit')
        # Mock fetch inside the page: never send the controlled fixture to the real provider.
        evaluate("""(()=>{window.__interestCalls=[];window.fetch=async(url,options)=>{window.__interestCalls.push({url,body:JSON.parse(options.body),method:options.method,accept:options.headers.Accept});return {ok:true,json:async()=>({success:'true'})}};const e=document.querySelector('#interest-form');e.querySelector('[name=name]').value='Test Visitor';e.querySelector('[name=email]').value='visitor@example.test';e.querySelector('[name=organization]').value='Test Organization';e.querySelector('[name=use_case]').value='A controlled site-check use case.';e.requestSubmit()})()""")
        time.sleep(.3)
        success=evaluate("({state:document.querySelector('#interest-feedback').dataset.state,text:document.querySelector('#interest-feedback').textContent,enabled:!document.querySelector('#interest-form button[type=submit]').disabled,cleared:document.querySelector('#interest-name').value==='',calls:window.__interestCalls})")
        assert success['state']=='success' and success['enabled'] and success['cleared'] and len(success['calls'])==1,success
        assert success['calls'][0]=={'url':'https://formsubmit.co/ajax/updates@mamaapp.live','body':{'_subject':'Pehelwan system interest','_honey':'','name':'Test Visitor','email':'visitor@example.test','organization':'Test Organization','use_case':'A controlled site-check use case.'},'method':'POST','accept':'application/json'},success
        evaluate("""(()=>{window.fetch=async()=>({ok:true,json:async()=>({success:'false'})});const e=document.querySelector('#interest-form');e.querySelector('[name=name]').value='Test Visitor';e.querySelector('[name=email]').value='visitor@example.test';e.querySelector('[name=use_case]').value='A controlled site-check use case.';e.requestSubmit()})()""")
        time.sleep(.3)
        failed=evaluate("({state:document.querySelector('#interest-feedback').dataset.state,enabled:!document.querySelector('#interest-form button[type=submit]').disabled,preserved:document.querySelector('#interest-name').value==='Test Visitor',phone:!!document.querySelector('#discuss a[href^=\"tel:\"]')})")
        assert failed=={'state':'error','enabled':True,'preserved':True,'phone':True},failed
        evaluate("""(()=>{window.fetch=async()=>({ok:true,json:async()=>({success:'false',message:'This form needs Activation. An email with an Activate Form link was sent.'})});document.querySelector('#interest-form').requestSubmit()})()""")
        time.sleep(.3)
        activation=evaluate("({state:document.querySelector('#interest-feedback').dataset.state,text:document.querySelector('#interest-feedback').textContent,enabled:!document.querySelector('#interest-form button[type=submit]').disabled,preserved:document.querySelector('#interest-name').value==='Test Visitor'})")
        assert activation['state']=='activation' and 'activated' in activation['text'] and activation['enabled'] and activation['preserved'],activation
        snap('activation')
        evaluate("""(()=>{window.fetch=async()=>{throw new Error('controlled network failure')};document.querySelector('#interest-form').requestSubmit()})()""")
        time.sleep(.3)
        offline=evaluate("({state:document.querySelector('#interest-feedback').dataset.state,enabled:!document.querySelector('#interest-form button[type=submit]').disabled,preserved:document.querySelector('#interest-name').value==='Test Visitor',phone:!!document.querySelector('#discuss a[href^=\"tel:\"]')})")
        assert offline=={'state':'error','enabled':True,'preserved':True,'phone':True},offline
        send('Emulation.setScriptExecutionDisabled',{'value':True})
        send('Page.reload')
        for _ in range(100):
            if evaluate("document.readyState==='complete'&&!document.documentElement.classList.contains('js')"): break
            time.sleep(.1)
        assert evaluate("document.querySelector('#interest-form button[type=submit]').disabled && document.querySelectorAll('#discuss a[href^=\"tel:\"]').length===2"),'No-JavaScript contact fallback missing'
        results.append({'internal_info':{'about':about,'discuss':discuss}})
    dest=ROOT/'docs'/(f'{REVIEW_PREFIX}-checks-{WIDTH}'+HEIGHT_SUFFIX+('-reduced' if REDUCED else '')+'.json')
    dest.write_text(json.dumps(results,indent=2),encoding='utf-8')
    print('PASS',WIDTH,'height',HEIGHT,'reduced',REDUCED,'chapters',[r['chapter'] for r in results if 'chapter' in r],'overflow false','engineering',ENGINEERING,'system',SYSTEM,'applications',APPLICATIONS,'field_visuals',FIELD_VISUALS,'site_info',SITE_INFO,flush=True)

finally:
    if ws: ws.close()
    if process:
        process.terminate()
        try: process.wait(timeout=5)
        except subprocess.TimeoutExpired: process.kill(); process.wait(timeout=5)
    if profile.exists() and profile.resolve().is_relative_to(Path(tempfile.gettempdir()).resolve()): shutil.rmtree(profile,ignore_errors=True)
