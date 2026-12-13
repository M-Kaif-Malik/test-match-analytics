"""Check existing chart files in headless Chromium with HTTP(S) blocked.

Uses choreographer already installed with Kaleido; no downloads or analytics.
"""
import asyncio
from datetime import datetime, timezone
import json
from pathlib import Path
import re

from choreographer import Browser
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent


async def main():
    results = {'checked_utc': datetime.now(timezone.utc).isoformat(), 'external_http_blocked': True,
               'charts': [], 'pngs_verified': 0}
    for path in (ROOT / 'figures').rglob('*.png'):
        with Image.open(path) as im:
            im.verify()
        results['pngs_verified'] += 1
    async with Browser(headless=True) as browser:
        for path in sorted((ROOT / 'figures').rglob('*.html')):
            row = {'file': path.relative_to(ROOT).as_posix()}
            results['charts'].append(row)
            source = path.read_text(encoding='utf-8')
            scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)', source)
            row['script_sources'] = scripts
            row['local_assets_present'] = all(not s.startswith(('http:', 'https:', '//')) and
                                              (path.parent / s).is_file() for s in scripts)
            tab = await browser.create_tab()
            try:
                await tab.send_command('Network.enable')
                await tab.send_command('Network.setBlockedURLs', {'urls': ['http://*', 'https://*']})
                await tab.send_command('Page.navigate', {'url': path.resolve().as_uri()})
                response = await tab.send_command('Runtime.evaluate', {
                    'expression': '''(async () => {
                        for (let n=0; n<200; n++) {
                            const gd = document.querySelector('.js-plotly-plot');
                            if (gd && gd._fullLayout && gd._fullData && !gd._promises?.length)
                                return {traces: gd.data.length, svg: !!gd.querySelector('svg.main-svg')};
                            await new Promise(r => setTimeout(r, 100));
                        }
                        throw new Error('Plotly did not render within 20 seconds');
                    })()''', 'awaitPromise': True, 'returnByValue': True})
                if 'exceptionDetails' in response.get('result', {}):
                    raise RuntimeError(str(response['result']['exceptionDetails']))
                row['render'] = response['result']['result'].get('value')
                response = await tab.send_command('Runtime.evaluate', {
                    'expression': '''(async () => {
                        const gd = document.querySelector('.js-plotly-plot');
                        let buttons = 0;
                        const menus = gd.layout.updatemenus || [];
                        for (const menu of menus) for (const button of menu.buttons || []) {
                            if (button.method === 'skip' || button.execute === false) continue;
                            await Plotly[button.method || 'restyle'](gd, ...(button.args || []));
                            if (!gd._fullData.some(t => t.visible !== false && t.visible !== 'legendonly'))
                                throw new Error('Selector hides every trace');
                            buttons++;
                        }
                        const curve = gd._fullData.findIndex(t => t.visible !== false && t.visible !== 'legendonly');
                        if (curve >= 0) Plotly.Fx.hover(gd, [{curveNumber: curve, pointNumber: 0}]);
                        return {buttons_exercised: buttons, hover_call_completed: true};
                    })()''', 'awaitPromise': True, 'returnByValue': True})
                if 'exceptionDetails' in response.get('result', {}):
                    raise RuntimeError(str(response['result']['exceptionDetails']))
                row['interaction'] = response['result']['result'].get('value')
                row['status'] = 'passed' if row['local_assets_present'] and row['render']['svg'] else 'failed'
            except Exception as exc:
                row['status'] = 'failed'
                row['error'] = str(exc)
            finally:
                await browser.close_tab(tab.target_id)
            print(row['file'], row['status'], flush=True)
    results['status'] = 'passed' if all(r['status'] == 'passed' for r in results['charts']) else 'failed'
    (ROOT / 'html_validation.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(f"{len(results['charts'])} HTML charts; {results['pngs_verified']} PNGs; {results['status']}", flush=True)
    return 0 if results['status'] == 'passed' else 1


if __name__ == '__main__':
    raise SystemExit(asyncio.run(main()))
