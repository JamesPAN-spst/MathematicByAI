"""DeepSeek Chat Completions 客户端（只用标准库）。

接口按官方文档 https://api-docs.deepseek.com/ （2026-12 核对）：
  POST https://api.deepseek.com/chat/completions，Authorization: Bearer <key>
  thinking = {"type": "enabled"|"disabled"}，reasoning_effort = none|low|high|max，user_id 为顶层字段。
  带 tools 的请求，之前每一轮 assistant 消息的 reasoning_content 都要原样传回，否则 400。
"""
import json, time, random, socket, http.client, urllib.request, urllib.error

API = 'https://api.deepseek.com/chat/completions'

# 美元 / 百万 tokens：(缓存命中, 缓存未命中, 输出)，高峰价；非高峰为一半。
# 高峰：周一至周五 UTC 01:00–04:00 与 06:00–10:00（不含中国法定节假日，这里不判断节假日）。
PRICE_PEAK = {
    'deepseek-flash': (0.006, 0.30, 1.20),
    'deepseek-v4-pro': (0.044, 1.32, 3.96),
}
VISION = {'deepseek-flash'}


def is_peak(t=None):
    t = time.gmtime(t)
    return t.tm_wday < 5 and (1 <= t.tm_hour < 4 or 6 <= t.tm_hour < 10)


def cost(model, usage, t=None):
    p = PRICE_PEAK.get(model)
    if not p or not usage:
        return 0.0
    f = 1.0 if is_peak(t) else 0.5
    hit = usage.get('prompt_cache_hit_tokens', 0) or 0
    miss = usage.get('prompt_cache_miss_tokens', (usage.get('prompt_tokens', 0) or 0) - hit) or 0
    out = usage.get('completion_tokens', 0) or 0
    return f * (hit * p[0] + miss * p[1] + out * p[2]) / 1e6


class APIError(Exception):
    pass


def chat(key, body, timeout=1500):
    data = json.dumps(body, ensure_ascii=False).encode('utf-8')
    last = None
    for attempt in range(6):
        req = urllib.request.Request(API, data=data, method='POST', headers={
            'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json', 'Accept': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read().decode('utf-8')
            return json.loads(raw)
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:1500]
            last = f'HTTP {e.code}: {msg}'
            if e.code in (429, 500, 502, 503, 504) and attempt < 5:
                time.sleep(min(60, 2 ** attempt * 3) + random.random() * 2)
                continue
            raise APIError(last)
        except (urllib.error.URLError, socket.timeout, ConnectionError, http.client.HTTPException, json.JSONDecodeError) as e:
            # HTTPException 包括 IncompleteRead：回复读到一半连接断了
            last = f'{type(e).__name__}: {e}'
            if attempt < 5:
                time.sleep(min(60, 2 ** attempt * 3) + random.random() * 2)
                continue
            raise APIError(last)
    raise APIError(last or '未知错误')
