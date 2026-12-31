#!/usr/bin/env python3
"""Tell the search engines that take IndexNow (Bing, which also feeds DuckDuckGo and others, Yandex, Seznam, Naver) which
pages a deploy changed. Google does not take it; Google reads sitemap.xml.

tools/build_space_pages.py writes page-hashes.json, a hash per page. The deploy keeps the copy
of that file the search engines last took a notice for; after the push this waits until the new one is live, and sends the
addresses whose hash is new or different, so a notice that was cancelled or refused is made up for by the next.
Only public page addresses are sent. The key is public by design: it is served at /<key>.txt to show the site is ours.

Usage: python3 tools/indexnow.py --key-file <site_dir>          write the key file into the site
       python3 tools/indexnow.py <told_hashes.json> <new_hashes.json>  wait for the new pages, then send what changed
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

HOST = 'leavingitonthetable.com'
KEY = 'b6dfa7382a8866c2506268121339b850'
ENDPOINT = 'https://api.indexnow.org/indexnow'
MOST = 10000        # addresses one request may hold


def read(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return {}   # the first run, or a live site without the file: every page is new


def changed(old, new):
    return [u for u, h in new.items() if old.get(u) != h]


def live(new, tries=40, pause=20):
    """GitHub Pages takes a minute or more to serve a push; an address sent before that would be read in its old state."""
    for _ in range(tries):
        try:
            with urllib.request.urlopen(f'https://{HOST}/page-hashes.json?t={int(time.time())}', timeout=30) as r:
                if json.load(r) == new:
                    return True
        except (OSError, ValueError):
            pass
        time.sleep(pause)
    return False


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    if sys.argv[1] == '--key-file':
        (Path(sys.argv[2]) / f'{KEY}.txt').write_text(KEY)
        return
    new = read(sys.argv[2])
    urls = changed(read(sys.argv[1]), new)
    if not urls:
        return print('No page changed.')
    if not live(new):
        sys.exit('The new pages are not live yet; nothing was sent.')
    for i in range(0, len(urls), MOST):
        body = {'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls[i:i + MOST]}
        req = urllib.request.Request(ENDPOINT, json.dumps(body).encode(), {'Content-Type': 'application/json; charset=utf-8'})
        with urllib.request.urlopen(req, timeout=60) as r:
            print(f'{len(body["urlList"])} addresses sent, answer {r.status}')


if __name__ == '__main__':
    main()
