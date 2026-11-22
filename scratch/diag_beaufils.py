import urllib.request
import json

def geocode(q):
    url = f"https://nominatim.openstreetmap.org/search?q={urllib.parse.quote(q)}&format=json&limit=1"
    req = urllib.request.Request(url, headers={'User-Agent': 'BalanceTaCam-Diag/1.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode())
            if data:
                return float(data[0]['lat']), float(data[0]['lon']), data[0]['display_name']
    except Exception as e:
        return None, None, str(e)
    return None, None, "Not found"

lat1, lon1, name1 = geocode("6 rue Emile Beaufils Montreuil")
lat2, lon2, name2 = geocode("rue Paul Doumer rue des quatre ruelles Montreuil")

print(f"Point 1 (6 rue Emile Beaufils): {lat1}, {lon1} -> {name1}")
print(f"Point 2 (Paul Doumer / 4 ruelles): {lat2}, {lon2} -> {name2}")
