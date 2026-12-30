"""SheetLoop by vbqu. Check real browser downloads with an independent GIF decoder."""
import os
import tempfile
from pathlib import Path
from PIL import Image, ImageSequence
from playwright.sync_api import sync_playwright


def export(page, path):
    with page.expect_download() as download:
        page.click('#save')
    download.value.save_as(path)
    with Image.open(path) as gif:
        assert gif.info['loop'] == 0
        return [(frame.convert('RGBA'), frame.info['duration'])
                for frame in ImageSequence.Iterator(gif)]


def run(tmp):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        page = browser.new_page(viewport={'width':1340,'height':845})
        page.set_default_timeout(5000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
        page.context.set_offline(True)
        page.click('#toggle')
        page.get_by_role('button', name='Frame 4', exact=True).click()
        page.screenshot(path='preview.png',full_page=True)
        demo = export(page, 'Ember.gif')
        assert len(demo) == 8
        assert all(frame.size == (192,192) and delay == 100 for frame,delay in demo)
        assert all(frame.getpixel((0,0))[3] == 0 for frame,_ in demo)
        assert len({frame.tobytes() for frame,_ in demo}) == 8
        image = Image.new('RGBA',(40,40))
        colors = ['red','green','blue','yellow']
        for i,col in enumerate(colors):
            image.paste(Image.new('RGBA',(15,15),col),(i%2*20,i//2*20))
        image.save(tmp/'grid.png')
        page.set_input_files('#file',tmp/'grid.png')
        page.get_by_text('grid.png',exact=True).wait_for()
        page.fill('#cols','3')
        assert page.is_disabled('#save')
        page.fill('#cols','2')
        page.fill('#rows','2')
        page.fill('#first','2')
        page.select_option('#order','bounce')
        page.select_option('#scale','2')
        frames = export(page,tmp/'grid.gif')
        assert len(frames)==4
        for (frame,_),i in zip(frames,[1,2,3,2]):
            assert frame.size == (40,40)
            assert frame.getpixel((0,0)) == image.getpixel((i%2*20,i//2*20))
            assert frame.getpixel((39,39))[3] == 0
        page.select_option('#order','back')
        assert len(export(page,tmp/'reverse.gif')) == 3
        Image.effect_noise((320,160),70).convert('RGB').save(tmp/'noise.png')
        page.set_input_files('#file',tmp/'noise.png')
        page.get_by_text('noise.png',exact=True).wait_for()
        assert len(export(page,tmp/'noise.gif')) == 2
        page.set_viewport_size({'width':375,'height':812})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as folder:
        run(Path(folder))
    print('SheetLoop tests passed.')
