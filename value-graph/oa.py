import json, time, urllib.request, urllib.parse
BASE="https://api.openalex.org/"
def get(path, params):
    url=BASE+path+"?"+urllib.parse.urlencode(params, safe=":|,\"")
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"research-survey-script"}), timeout=60) as r:
                return json.load(r)
        except Exception as e:
            time.sleep(2*(a+1)); err=e
    raise err
