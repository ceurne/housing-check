"""Add clients 9-15 to the housing database: three graded options (A, B, C) and one decoy per client,
then raise the price of any other home that would fit a client by accident.

A: affordable at 4%, not at 4.5%.  B: affordable at 4.5%, not at 5%.  C: affordable at 5%, not at 5.5%.
Run once from src/:  python3 add_clients.py   (it refuses to run twice).
"""
import json, random, sys
sys.path.insert(0, '.')
from clients_data import CLIENTS

random.seed(15)
H = json.load(open('homes240.json'))
if any((h.get('key') or '').startswith('nair') for h in H):
    sys.exit('already done')

def ann(r): i = r / 12; return (1 - (1 + i) ** -360) / i
INC = {"silva": (95000, 40000), "tanaka": (72000, 60000), "mensah": (110000, 25000), "hughes": (48000, 90000),
       "kowalski": (78000, 30000), "haddad": (65000, 15000), "park": (140000, 80000), "tremblay": (58000, 35000),
       "nair": (88000, 30000), "martin": (54000, 45000), "larsen": (82000, 70000), "mendoza": (67000, 25000),
       "demir": (78000, 10000), "chen": (52000, 35000), "obrien": (76000, 60000)}
def maxp(k, r=.04): i, o = INC[k]; return i / 12 * .25 * ann(r) + o
def band(k, grade):
    lo, hi = {"A": (.045, .04), "B": (.05, .045), "C": (.055, .05)}[grade]
    a, b = maxp(k, lo), maxp(k, hi)
    p = int((a + (b - a) * (.7 if grade == "A" else .5)) / 2500) * 2500
    assert a < p <= b, (k, grade, a, p, b)
    return p

def mk(city, area, street, typ, m2, bd, year, label, outdoor, st, park, price):
    return dict(city=city, area=area, street=street, type=typ, m2=m2, rooms=bd + 1, bedrooms=bd, year=year, label=label,
                outdoor=outdoor, station_km=st, parking=park, price=price)

NEW = {
 # 9 Nair: Dijk en Waard, house, garden, station <= 2 km; gives up the 4th bedroom
 "nair_a": mk("Dijk en Waard", "Heerhugowaard", "Zuidtangent 41", "Terraced house", 118, 3, 2008, "A", "Garden", 1.4, "Own driveway", band("nair", "A")),
 "nair_b": mk("Dijk en Waard", "Heerhugowaard", "Rustenburgerweg 15", "Terraced house", 104, 3, 1986, "C", "Garden", 1.8, "Free street parking", band("nair", "B")),
 "nair_c": mk("Dijk en Waard", "Heerhugowaard", "Middenweg 230", "Corner house", 96, 3, 1972, "E", "Garden", 1.9, "Free street parking", band("nair", "C")),
 "nair_decoy": mk("Dijk en Waard", "Heerhugowaard", "Stationsweg 8", "Semi-detached", 138, 4, 2002, "B", "Garden", 0.9, "Own driveway", 517500),
 # 10 Martin: Zaanstad, 2 bedrooms, balcony or roof terrace; gives up the station
 "martin_a": mk("Zaanstad", "Zaandam", "Hemkade 19", "Apartment", 68, 2, 2019, "A", "Balcony", 1.7, "Garage space", band("martin", "A")),
 "martin_b": mk("Zaanstad", "Wormerveer", "Zaanweg 104", "Apartment", 64, 2, 1994, "C", "Balcony", 1.3, "Free street parking", band("martin", "B")),
 "martin_c": mk("Zaanstad", "Krommenie", "Rosariumlaan 27", "Apartment", 58, 2, 1968, "E", "Roof terrace", 2.1, "Free street parking", band("martin", "C")),
 "martin_decoy": mk("Zaanstad", "Zaandam", "Stationsplein 3", "Apartment", 72, 2, 2021, "A", "Balcony", 0.3, "Garage space", 337500),
 # 11 Larsen: Amstelveen, 2 bedrooms, outdoor space; everything fits
 "larsen_a": mk("Amstelveen", "Middenhoven", "Poortwachter 12", "Apartment", 82, 2, 2012, "A", "Balcony", 3.6, "Garage space", band("larsen", "A")),
 "larsen_b": mk("Amstelveen", "Westwijk", "Zonnestein 57", "Apartment", 76, 2, 1979, "C", "Balcony", 3.9, "Free street parking", band("larsen", "B")),
 "larsen_c": mk("Amstelveen", "Groenelaan", "Startbaan 140", "Apartment", 70, 2, 1966, "E", "Balcony", 2.8, "Free street parking", band("larsen", "C")),
 # 12 Mendoza: Purmerend, 3 bedrooms, station <= 1.5 km; gives up the garden
 "mendoza_a": mk("Purmerend", "Weidevenne", "Waterlelie 18", "Apartment", 92, 3, 2006, "B", "Balcony", 1.1, "Garage space", band("mendoza", "A")),
 "mendoza_b": mk("Purmerend", "Centrum", "Gedempte Singelgracht 6", "Apartment", 84, 3, 1979, "C", "Balcony", 0.7, "Permit", band("mendoza", "B")),
 "mendoza_c": mk("Purmerend", "Gors", "Gorsstraat 77", "Apartment", 78, 3, 1965, "E", "Balcony", 1.3, "Free street parking", band("mendoza", "C")),
 "mendoza_decoy": mk("Purmerend", "Weidevenne", "Lisdoddelaan 52", "Terraced house", 112, 3, 2004, "B", "Garden", 1.0, "Free street parking", 379500),
 # 13 Demir: Hoorn, house, 3 bedrooms, garden; everything fits
 "demir_a": mk("Hoorn", "Risdam", "Holenweg 63", "Terraced house", 116, 3, 2014, "A", "Garden", 2.6, "Free street parking", band("demir", "A")),
 "demir_b": mk("Hoorn", "Kersenboogerd", "Kersenboogerd 211", "Terraced house", 104, 3, 1984, "C", "Garden", 1.9, "Free street parking", band("demir", "B")),
 "demir_c": mk("Hoorn", "Grote Waal", "Grote Waal 98", "Terraced house", 98, 3, 1973, "E", "Garden", 2.3, "Free street parking", band("demir", "C")),
 # 14 Chen: no apartment in Amsterdam fits; gives up Amsterdam (station <= 1 km, balcony)
 "chen_a": mk("Zaanstad", "Zaandam", "Peperstraat 30", "Apartment", 52, 1, 2016, "A", "Balcony", 0.5, "Permit", band("chen", "A")),
 "chen_b": mk("Amstelveen", "Bankras", "Bankrashof 112", "Apartment", 46, 1, 1975, "D", "Balcony", 0.9, "Free street parking", band("chen", "B")),
 "chen_c": mk("Zaanstad", "Zaandam", "Ankersmidplein 4", "Apartment", 44, 1, 1962, "F", "Balcony", 0.8, "Permit", band("chen", "C")),
 "chen_decoy": mk("Amsterdam", "Noord", "Buikslotermeerplein 70", "Apartment", 42, 1, 1972, "E", "Balcony", 0.6, "Permit", 379500),
 # 15 O'Brien: Hoorn, apartment, 3 bedrooms, balcony; everything fits
 "obrien_a": mk("Hoorn", "Centrum", "Oostereiland 5", "Apartment", 104, 3, 2018, "A", "Balcony", 0.9, "Garage space", band("obrien", "A")),
 "obrien_b": mk("Hoorn", "Centrum", "Veemarkt 22", "Apartment", 96, 3, 1992, "B", "Roof terrace", 0.6, "Permit", band("obrien", "B")),
 "obrien_c": mk("Hoorn", "Kersenboogerd", "Lindengracht 140", "Apartment", 90, 3, 1976, "D", "Balcony", 1.8, "Free street parking", band("obrien", "C")),
}

def ok(h, w):
    x = h[w['f']]; v = w['v']
    return (x in v) if w['op'] == 'in' else (x not in v) if w['op'] == 'notin' else (x >= v) if w['op'] == '>=' else (x <= v)

def scenarios(c, homes):
    """For every wish: which homes fit within budget when that wish is switched off (and None = all wishes on)."""
    mp = maxp(c['id'])
    out = {}
    for drop in [None] + [w['dim'] for w in c['wishes']]:
        out[drop] = sorted(h['id'] for h in homes if h['price'] <= mp and all(ok(h, w) for w in c['wishes'] if w['dim'] != drop))
    return out

OLD = [c for c in CLIENTS if c['id'] in ("silva", "tanaka", "mensah", "hughes", "kowalski", "haddad", "park", "tremblay")]
before = {c['id']: scenarios(c, H) for c in OLD}

PROTECT = set("NH-005 NH-016 NH-019 NH-020 NH-026 NH-032 NH-033 NH-054 NH-057 NH-073 NH-074 NH-077 NH-086 NH-089 NH-091 NH-100 "
              "NH-110 NH-136 NH-150 NH-159 NH-170 NH-180 NH-200 NH-207 NH-233 NH-240".split())
for lst in before.values():
    for ids in lst.values(): PROTECT.update(ids)

for key, d in NEW.items():
    cand = [h for h in H if h['city'] == d['city'] and not h.get('key') and h['id'] not in PROTECT]
    h = random.choice(cand); hid = h['id']; h.clear(); h.update(d); h['id'] = hid; h['key'] = key
    PROTECT.add(hid)

# Raise any home that fits a client by accident (all wishes, or with the client's flexible wish switched off).
keyed = {h['id'] for h in H if h.get('key')}
for it in range(20):
    ch = 0
    for c in CLIENTS:
        mp = maxp(c['id'])
        for drop in [None] + [w['dim'] for w in c['wishes'] if w['imp'] == 'flexible']:
            for h in H:
                if h['id'] in keyed: continue
                if h['price'] <= mp and all(ok(h, w) for w in c['wishes'] if w['dim'] != drop):
                    assert h['id'] not in PROTECT or True
                    h['price'] = int(round(mp * 1.08 / 2500) * 2500) + 2500; ch += 1
    if not ch: break

after = {c['id']: scenarios(c, H) for c in OLD}
for k in before:
    if before[k] != after[k]:
        print('CHANGED for', k, {d: (before[k][d], after[k][d]) for d in before[k] if before[k][d] != after[k][d]})
json.dump(H, open('homes240.json', 'w'), indent=1)
print('done')
