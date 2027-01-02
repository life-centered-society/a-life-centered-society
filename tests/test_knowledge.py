"""Run with Python Playwright and local Chromium. No external site access."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
URL=(ROOT/'site/knowledge/index.html').as_uri()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.on('request',lambda req: requests.append(req.url))
    page.goto(URL)
    seed=json.loads(page.locator('#seed').text_content())
    ids={x['id'] for x in seed['records']}; src={x['id'] for x in seed['sources']}
    assert len(ids)==len(seed['records'])==15
    assert len(src)==len(seed['sources'])==10
    for r in seed['records']:
        assert set(r['related']) <= ids and set(r['sources']) <= src
        assert all(r[k] for k in ('context','method','endpoint','limits','counter','status'))
    assert page.locator('#count').inner_text()=='15 of 15 records'
    assert 'Dam passage' in page.locator('#detail h2').inner_text()
    page.locator('#search').fill('freight')
    assert 0 < page.locator('#records button').count() < 15
    page.locator('#search').fill('nosuchrecord')
    assert page.locator('#records button').count()==0
    page.locator('#search').fill('')
    page.locator('#type').select_option('Question')
    assert page.locator('#records button').count()==4
    page.locator('#status').select_option('Proposed')
    assert page.locator('#records button').count()==0
    page.locator('#type').select_option('')
    page.locator('#status').select_option('')
    page.locator('#records button').filter(has_text='Fish passage does not').click()
    assert 'Fish passage does not' in page.locator('#detail h2').inner_text()
    assert page.locator('#detail a').count()==2
    page.locator('#detail button').filter(has_text='Which stage-specific').click()
    assert 'bottlenecks' in page.locator('#detail h2').inner_text()
    page.get_by_role('button',name='Project library').click()
    assert page.locator('#archiveCount').inner_text()=='259 of 259 files'
    page.locator('#archiveMore').click()
    assert page.locator('#archiveRecords article').count()==60
    page.locator('#archiveSearch').fill('water')
    assert page.locator('#archiveCount').inner_text()!='259 of 259 files'
    page.get_by_role('button',name='Inquiry & gaps').click()
    assert page.locator('#gaps button').count()==4
    page.get_by_role('button',name='Open proposed inquiry').click()
    assert 'Bounded comparison' in page.locator('#detail h2').inner_text()
    page.get_by_role('button',name='Contribute or challenge this record').click()
    assert page.locator('#target').input_value()=='P01'
    assert page.locator('#export').is_disabled()
    page.locator('#kind').select_option('Counterevidence')
    page.locator('#body').fill('<img src=x onerror=alert(1)> A trial counterpoint.')
    page.locator('#limits').fill('Test data only.')
    page.locator('#permission').check()
    page.get_by_role('button',name='Add local draft').click()
    assert 'Provide a source' in page.locator('#feedback').inner_text()
    page.locator('#source').fill('LCSP')
    page.get_by_role('button',name='Add local draft').click()
    assert page.locator('#drafts article').count()==1
    assert page.locator('#drafts img').count()==0
    assert '<img src=x' in page.locator('#drafts').inner_text()
    assert page.locator('#export').is_enabled()
    page.get_by_role('button',name='Revise draft').click()
    page.locator('#body').fill('Revised test text')
    page.locator('#permission').check()
    page.get_by_role('button',name='Add local draft').click()
    assert page.locator('#drafts article').count()==2
    with page.expect_download() as dl:
        page.locator('#export').click()
    data=json.loads(dl.value.path().read_text())
    assert data['drafts'][1]['supersedes']==data['drafts'][0]['eventId']
    assert data['drafts'][0]['body'].startswith('<img')
    page.once('dialog',lambda dialog: dialog.accept())
    page.locator('#clear').click()
    assert page.locator('#drafts article').count()==0
    assert page.locator('#export').is_disabled()
    page.get_by_role('button',name='Explore knowledge').click()
    page.screenshot(path=str(ROOT/'desktop.png'),full_page=True)
    for width in (390,320):
        page.set_viewport_size({'width':width,'height':844})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(ROOT/'mobile.png'),full_page=True)
    assert not errors, errors
    assert not any(r.startswith(('http:','https:')) for r in requests),requests
    print('PASS: 15 records, 10 sources, valid relationships; search/filter; detail/source links; gaps; contribution guard; text escaping; append-only revisions; JSON export; clear; 320/390px overflow; no network requests; no page errors.')
    browser.close()
