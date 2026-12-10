"""Run axe-core against the built single page: the page, each case study window, the 404 page, and every colour theme.
Fails on serious or critical issues.

Usage: python3 scripts/a11y.py http://localhost:4321
Needs: playwright (pip) and axe-core (npm install --no-save axe-core).
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

base = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:4321').rstrip('/')
sizes = {'phone': (390, 844), 'desktop': (1366, 900)}
themes = ['sky', 'blue', 'marigold', 'mint', 'coral']  # the default (book cloth) is covered by the main loop
axe = Path('node_modules/axe-core/axe.min.js').read_text(encoding='utf-8')
RUN = 'axe.run(document, { runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"] } })'
failed = 0


def audit(page, label):
    """Run axe on the current page state and print any violations. Returns the number of serious ones."""
    page.add_script_tag(content=axe)
    serious = 0
    for v in page.evaluate(RUN)['violations']:
        level = v.get('impact') or 'minor'
        line = f"[{level}] {label}: {v['id']} - {v['help']} ({len(v['nodes'])} element(s))"
        if level in ('serious', 'critical'):
            serious += 1
            print('::error::' + line)
            for n in v['nodes'][:3]:
                print('    ', n['target'], n.get('failureSummary', '').splitlines()[:2])
        else:
            print('::warning::' + line)
    return serious


with sync_playwright() as p:
    browser = p.chromium.launch()
    for size, (w, h) in sizes.items():
        page = browser.new_page(viewport={'width': w, 'height': h})
        page.goto(base + '/', wait_until='load')
        page.wait_for_timeout(400)
        failed += audit(page, f'{size} home')
        ids = page.evaluate("Array.from(document.querySelectorAll('dialog.dlg')).map(d => d.id)")
        for dlg in ids:
            page.evaluate(f"document.getElementById('{dlg}').showModal()")
            page.wait_for_timeout(200)
            failed += audit(page, f'{size} window #{dlg}')
            page.evaluate(f"document.getElementById('{dlg}').close()")
        page.goto(base + '/404.html', wait_until='load')
        page.wait_for_timeout(300)
        failed += audit(page, f'{size} 404')
        page.close()
    # every other colour theme: the home page and one open case study window
    page = browser.new_page(viewport={'width': 1366, 'height': 900})
    for theme in themes:
        page.goto(base + '/', wait_until='load')
        page.evaluate(f"document.documentElement.setAttribute('data-theme', '{theme}')")
        page.wait_for_timeout(300)
        failed += audit(page, f'theme {theme} home')
        page.evaluate("document.querySelector('dialog.dlg').showModal()")
        page.wait_for_timeout(200)
        failed += audit(page, f'theme {theme} window')
    page.close()
    browser.close()

print('accessibility check:', 'FAILED' if failed else 'passed', f'({failed} serious or critical issue(s))')
sys.exit(1 if failed else 0)
