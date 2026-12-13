import json
from domain import Err
from processor import extract, get_path, group_sum, set_path, sum_values, update_path

orders = [
    {"comanda": {"client": {"oras": "Oradea"}, "produse": [{"nume": "Caiet", "pret": 12.5}, {"nume": "Pix", "pret": 4.0}]}},
    {"comanda": {"client": {"oras": "Cluj"}, "produse": [{"nume": "Carte", "pret": 45.0}]}},
]
print("CITIRE:", get_path(orders[0], "comanda.produse[0].pret"))
print("EXTRAGERE:", extract(orders[0], ["comanda.client.oras", "comanda.produse[0].nume"]))
changed = set_path(orders[0], "comanda.produse[0].pret", 15.0)
if isinstance(changed, Err): print(changed.error)
else:
    print("DOCUMENT NOU:", json.dumps(changed.value, ensure_ascii=False))
    print("DOCUMENT ORIGINAL:", json.dumps(orders[0], ensure_ascii=False))
print("TRANSFORMARE:", update_path(orders[0], "comanda.produse[0].pret", lambda x: round(x * .9, 2)))
print("SUMĂ:", sum_values(orders, "comanda.produse[0].pret"))
print("SUMĂ PE ORAȘ:", group_sum([{"oras":"Oradea","total":10},{"oras":"Cluj","total":5},{"oras":"Oradea","total":7}], "oras", "total"))
print("EROARE CONTROLATĂ:", get_path(orders[0], "comanda.plati.total"))
