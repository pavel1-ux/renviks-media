"""Диагностика доступа Threads API (только чтение): можно ли получить ID чужих постов."""
import json, os, urllib.request, urllib.parse
API = 'https://graph.threads.net/v1.0'; TOKEN = os.environ['THREADS_TOKEN'].strip()
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def get(path, **p):
    p['access_token'] = TOKEN
    try:
        with urllib.request.urlopen(f'{API}/{path}?' + urllib.parse.urlencode(p), timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e: return {'error': e.read().decode()[:300]}
def short(r): return json.dumps(r, ensure_ascii=False)[:400]
out = {}
out['me'] = get('me', fields='id,username')
own = get('me/threads', fields='id,permalink,shortcode', limit=1).get('data', [{}])[0]
out['own_post'] = own
sc = (own.get('permalink') or '').rstrip('/').split('/')[-1]
pk = 0
for c in sc: pk = pk * 64 + A.index(c)
out['by_pk'] = get(str(pk), fields='id,text,permalink') if sc else 'no shortcode'
out['keyword_search'] = get('keyword_search', q='ремонт квартиры', search_type='RECENT', fields='id,username,permalink')
out['profile_lookup'] = get('profile_lookup', username='kuhnimilana.ru')
out['profile_posts'] = get('profile_posts', username='kuhnimilana.ru', fields='id,text,permalink', limit=2)
out['oembed'] = get('oembed', url='https://www.threads.com/@kuhnimilana.ru/post/DgXfC05EZUm')
for k, v in out.items(): print('##', k, short(v))
