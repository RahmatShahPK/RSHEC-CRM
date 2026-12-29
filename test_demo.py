import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as api:
    browser = api.chromium.launch(executable_path=os.getenv('CHROME_BIN'))
    p = browser.new_page()
    p.set_default_timeout(3000)
    p.on('pageerror',lambda e:print(e))
    p.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    assert p.locator('tbody tr').count()==18
    assert p.locator("#chart g circle").count()==8
    p.click("#bars button")
    assert p.locator("tbody tr").count()==4
    p.click("#clearBtn")
    p.click("#stages button:nth-child(2)")
    assert p.locator("tbody tr").count()==3
    p.click("#clearBtn")
    def add():
        p.click('#add')
        for k in ['name','country','course','school','advisor','intake']:
            p.locator(f'[name={k}]').evaluate("el => el.value = 'Example'")
        p.click('text=Save application')
    add()
    p.reload()
    assert p.locator('tbody tr').count()==19
    messages=[]
    def accept(dialog):
        messages.append(dialog.message)
        dialog.accept()
    p.on('dialog',accept)
    add()
    assert 'already exists' in messages[-1]
    p.click('#closeBtn')
    p.select_option('#country',label='Example')
    assert p.locator('tbody tr').count()==1
    with p.expect_download() as export:
        p.click('#exportBtn')
    assert len(export.value.path().read_text().splitlines())==2
    p.click('tbody button')
    p.select_option('[name=stage]','Offer')
    p.check('[name=doc] >> nth=0')
    p.click('text=Save application')
    p.select_option('#country',label='Example')
    assert 'Offer' in p.inner_text('tbody')
    p.click('tbody button')
    p.click('#removeBtn')
    assert p.locator('tbody tr').count()==18
    p.set_viewport_size({'width':390,'height':820})
    assert p.evaluate('document.body.scrollWidth<=390')
    p.click('#reset')
    print('Passed')
