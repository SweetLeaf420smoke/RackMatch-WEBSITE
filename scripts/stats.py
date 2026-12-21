"""Pull Google Search Console and Yandex Metrica stats into stats/*.json.

Secrets (GitHub repo settings -> Secrets -> Actions):
  GSC_SA_JSON  - Google service account key (JSON), the service account
                 email must be added as a user to sc-domain:rackmatch.net
  YM_TOKEN     - Yandex OAuth token with metrika:read
Either one may be missing; that part is then skipped.
"""
import datetime as dt
import json
import os
import pathlib
import urllib.parse
import urllib.request

OUT = pathlib.Path("stats")
OUT.mkdir(exist_ok=True)
TODAY = dt.date.today()
START = (TODAY - dt.timedelta(days=60)).isoformat()
END = TODAY.isoformat()
SITE = "sc-domain:rackmatch.net"
COUNTER = "112306015"
report = {"generated": dt.datetime.utcnow().isoformat() + "Z", "range": [START, END]}


def gsc():
    raw = os.environ.get("GSC_SA_JSON", "").strip()
    if not raw:
        return {"error": "GSC_SA_JSON not set"}
    from google.oauth2 import service_account
    from google.auth.transport.requests import AuthorizedSession

    creds = service_account.Credentials.from_service_account_info(
        json.loads(raw), scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
    s = AuthorizedSession(creds)
    url = f"https://www.googleapis.com/webmasters/v3/sites/{urllib.parse.quote(SITE, safe='')}/searchAnalytics/query"
    out = {}
    for name, dims in {"by_date": ["date"], "by_page": ["page"], "by_query": ["query"],
                       "by_date_page": ["date", "page"]}.items():
        r = s.post(url, json={"startDate": START, "endDate": END, "dimensions": dims, "rowLimit": 1000})
        out[name] = r.json().get("rows", []) if r.ok else {"error": r.status_code, "body": r.text[:500]}
    return out


def ym():
    tok = os.environ.get("YM_TOKEN", "").strip()
    if not tok:
        return {"error": "YM_TOKEN not set"}
    out = {}
    queries = {
        "by_date": {"metrics": "ym:s:visits,ym:s:users,ym:s:bounceRate,ym:s:avgVisitDurationSeconds",
                    "dimensions": "ym:s:date"},
        "by_source": {"metrics": "ym:s:visits,ym:s:avgVisitDurationSeconds",
                      "dimensions": "ym:s:lastTrafficSource,ym:s:lastSourceEngine"},
        "by_page": {"metrics": "ym:s:visits,ym:s:avgVisitDurationSeconds", "dimensions": "ym:s:startURL"},
        "by_country": {"metrics": "ym:s:visits", "dimensions": "ym:s:regionCountry"},
        "humans_by_date": {"metrics": "ym:s:visits,ym:s:avgVisitDurationSeconds",
                           "dimensions": "ym:s:date", "filters": "ym:s:isRobot=='No'"},
    }
    for name, q in queries.items():
        params = {"ids": COUNTER, "date1": START, "date2": END, "limit": 500, "accuracy": "full", **q}
        req = urllib.request.Request("https://api-metrika.yandex.net/stat/v1/data?" + urllib.parse.urlencode(params),
                                     headers={"Authorization": "OAuth " + tok})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=60))
            out[name] = [{"dims": [x.get("name") for x in row["dimensions"]], "metrics": row["metrics"]}
                         for row in d.get("data", [])]
        except Exception as e:  # keep going
            out[name] = {"error": str(e)[:300]}
    return out


report["gsc"] = gsc()
report["metrika"] = ym()
(OUT / "latest.json").write_text(json.dumps(report, ensure_ascii=False, indent=1))
(OUT / f"{END}.json").write_text(json.dumps(report, ensure_ascii=False))
print("ok", {k: (list(v) if isinstance(v, dict) else v) for k, v in report.items() if k in ("gsc", "metrika")})
