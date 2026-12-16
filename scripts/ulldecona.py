# Llegeix el pantà d'Ulldecona d'embalses.net i desa dades/ulldecona.json
# (ho executa GitHub Actions només quan es prem «Actualitza Ulldecona» a l'app)
import json, re, html, urllib.request, datetime, os
url = "https://www.embalses.net/pantano-668-ulldecona.html"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Canal TE El Temps)"})
raw = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
m = re.search(r"Agua embalsada\s*\((\d{2}-\d{2}-\d{4})\)\s*:?\s*([\d.,]+)\s*hm\s*3?\s*([\d.,]+)\s*%", txt)
c = re.search(r"Capacidad\s*:?\s*([\d.,]+)\s*hm", txt)
if not m:
    i = txt.find("Agua embalsada"); print("Fragment:", txt[i:i+300] if i>=0 else txt[:600])
    raise SystemExit("No s'han trobat les dades a embalses.net")
os.makedirs("dades", exist_ok=True)
out = {"date": m.group(1), "hm3": m.group(2), "pct": m.group(3), "cap": c.group(1) if c else "", "src": "embalses.net",
       "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
json.dump(out, open("dades/ulldecona.json", "w"), ensure_ascii=False)
print(out)
