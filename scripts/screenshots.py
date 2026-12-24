"""Runs the steps in shots/steps.json against each live app and writes PNGs to shots-raw/<app>/.

Steps: {"wait": ms} {"semantics": true} {"click": "label"} {"tap": [x, y]} {"type": "text"} {"date": "2026-06-01T09:00:00"}
{"repeat": n, "do": [steps]} {"shot": "name"}
Every shot also writes <name>.txt with the labels on screen and their positions, to plan the next steps.
"""
import datetime
import json
import os

from playwright.sync_api import sync_playwright

NODES = """() => [...document.querySelectorAll('flt-semantics, input, textarea, button')].map((el) => {
  const r = el.getBoundingClientRect();
  const own = el.getAttribute('aria-label') || [...el.childNodes].filter((n) => n.nodeType === 3 || n.nodeName === 'SPAN').map((n) => n.textContent).join(' ').trim();
  return { label: own, role: el.getAttribute('role') || el.tagName.toLowerCase(), x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2), w: Math.round(r.width), h: Math.round(r.height) };
}).filter((n) => n.w > 0 && (n.label || n.role === 'button' || n.role === 'input'))"""


def find(page, label):
    nodes = page.evaluate(NODES)
    want = label.lower()
    exact = [n for n in nodes if n['label'].strip().lower() == want]
    part = [n for n in nodes if want in n['label'].lower()]
    hits = exact or part
    return min(hits, key=lambda n: n['w'] * n['h']) if hits else None


def run(page, steps, out, log):
    for step in steps:
        try:
            if 'repeat' in step:
                for _ in range(step['repeat']):
                    run(page, step['do'], out, log)
            if 'date' in step:
                page.clock.set_system_time(datetime.datetime.fromisoformat(step['date']))
            if 'wait' in step:
                page.wait_for_timeout(step['wait'])
            if 'semantics' in step:
                page.evaluate("() => document.querySelector('flt-semantics-placeholder')?.click()")
                page.wait_for_timeout(2000)
            if 'click' in step:
                node = find(page, step['click'])
                if not node:
                    log.append(f"no element labelled {step['click']}")
                else:
                    page.mouse.click(node['x'], node['y'])
                    page.wait_for_timeout(2000)
            if 'tap' in step:
                page.touchscreen.tap(*step['tap'])
                page.wait_for_timeout(step.get('after', 2000))
            if 'type' in step:
                page.keyboard.type(step['type'], delay=60)
                page.wait_for_timeout(800)
            if 'shot' in step:
                page.screenshot(path=f"{out}/{step['shot']}.png")
                with open(f"{out}/{step['shot']}.txt", 'w') as fh:
                    for n in page.evaluate(NODES):
                        fh.write(f"{n['x']},{n['y']} {n['w']}x{n['h']} {n['role']} | {n['label']!r}\n")
        except Exception as err:  # keep going: a failed step must not lose the other shots
            log.append(f'{step}: {err}')


def main():
    config = json.load(open('shots/steps.json'))
    with sync_playwright() as p:
        browser = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for app, cfg in config.items():
            out = f'shots-raw/{app}'
            os.makedirs(out, exist_ok=True)
            context = browser.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
            page = context.new_page()
            log = []
            if cfg.get('start'):
                page.clock.set_system_time(datetime.datetime.fromisoformat(cfg['start']))
            page.goto(cfg['url'], wait_until='load', timeout=90000)
            page.wait_for_timeout(cfg.get('boot', 15000))
            run(page, cfg['steps'], out, log)
            with open(f'{out}/log.txt', 'w') as fh:
                fh.write('\n'.join(log[-100:]))
            context.close()
        browser.close()


if __name__ == '__main__':
    main()
