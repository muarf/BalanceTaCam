import urllib.request, json

def geocode(q):
    url = f"https://nominatim.openstreetmap.org/search?q={urllib.parse.quote(q)}&format=json&limit=1"
    req = urllib.request.Request(url, headers={'User-Agent': 'BalanceTaCam-Diag/1.0'})
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode())
        if data:
            return float(data[0]['lat']), float(data[0]['lon']), data[0]['display_name']
    return None, None, "Not found"

print("Paul Doumer:", geocode("Rue Paul Doumer Montreuil"))
print("Quatre Ruelles:", geocode("Rue des Quatre Ruelles Montreuil"))
