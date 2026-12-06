#!/usr/bin/env python3
"""Download one FamilySearch film image in full resolution, without a browser (read only).

It needs the login cookies of your own FamilySearch session, saved once to a JSON file
(see skill archive-portals, "Cookies instead of a browser"). After that every session can load images
with this script, in parallel, with no browser and no permission prompt.

Usage:
  python3 scripts/portals/familysearch_image.py <FILM> <IMAGE_NO> <out.jpg> [cookies.json]

  FILM      the 9-digit film / DGS number (e.g. 005387364, from the viewer URL)
  IMAGE_NO  the image number shown in the viewer (1 = first image)
  cookies   default: sources/private/familysearch_cookies.json
            either {"name": "value", ...} or the list that Storage.getCookies returns

On HTTP 401 the cookies have expired: log in again in your browser and save them again.
"""
import io, json, math, os, re, sys, tempfile, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

BASE = 'https://sg30p0.familysearch.org/service/records/storage/'
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'


def load_cookies(path):
    c = json.load(open(path))
    if isinstance(c, dict) and 'cookies' in c:
        c = c['cookies']
    if isinstance(c, list):
        c = {x['name']: x['value'] for x in c if 'familysearch.org' in x.get('domain', 'familysearch.org')}
    return '; '.join(f'{k}={v}' for k, v in c.items())


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    film, nr, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    ck = sys.argv[4] if len(sys.argv) > 4 else 'sources/private/familysearch_cookies.json'
    headers = {'Cookie': load_cookies(ck), 'User-Agent': UA}

    def get(url, accept=None):
        h = dict(headers)
        if accept:
            h['Accept'] = accept
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 401:
                sys.exit('401: cookies expired. Log in again in your browser and save the cookies again.')
            raise

    # The image list of a film rarely changes: cache it so a whole book costs one list request
    cache = os.path.join(tempfile.gettempdir(), f'fs_children_{film}.json')
    if os.path.exists(cache):
        children = json.load(open(cache))
    else:
        children = json.loads(get(BASE + f'dascloud/das/v2/dgs:{film}/children', 'application/json'))['children']
        json.dump(children, open(cache, 'w'))
    if not 1 <= nr <= len(children):
        sys.exit(f'Film {film} has {len(children)} images, not {nr}.')
    apid = children[nr - 1]['apid']

    xml = get(BASE + f'deepzoomcloud/dz/v1/apid:{apid}/image.xml').decode()
    w = int(re.search(r'Width="(\d+)"', xml).group(1))
    h = int(re.search(r'Height="(\d+)"', xml).group(1))
    level = math.ceil(math.log2(max(w, h)))
    cols, rows = math.ceil(w / 256), math.ceil(h / 256)

    def tile(cr):
        c, r = cr
        data = get(BASE + f'deepzoomcloud/dz/v1/apid:{apid}/image_files/{level}/{c}_{r}.jpg')
        return c, r, Image.open(io.BytesIO(data))

    img = Image.new('RGB', (w, h))
    with ThreadPoolExecutor(6) as ex:
        for c, r, t in ex.map(tile, [(c, r) for c in range(cols) for r in range(rows)]):
            # Deep Zoom tiles overlap by one pixel except at the left and top edge
            img.paste(t, (c * 256 - (1 if c else 0), r * 256 - (1 if r else 0)))
    img.save(out, quality=88)
    print(out, w, h)


if __name__ == '__main__':
    main()
