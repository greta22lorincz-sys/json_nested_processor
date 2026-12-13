# Procesor de documente JSON imbricate

Acest proiect este o bibliotecă Python care permite lucrul cu date din fișiere JSON, chiar și atunci când acestea sunt organizate pe mai multe niveluri. Cu ajutorul ei, putem accesa, modifica și calcula valori folosind căi precum `comanda.produse[0].pret`.

## Instalare și rulare

Pentru acest proiect este nevoie de Python 3.10 sau o versiune mai nouă.

Mai întâi, creează un mediu virtual:

`python -m venv .venv`

Activează-l în funcție de sistemul folosit:

- Windows: `.venv\Scripts\activate`
- macOS/Linux: `source .venv/bin/activate`

Instalează dependențele și pornește aplicația:

`pip install -r requirements.txt`

`python app.py`

## Testare

Pentru a verifica dacă funcțiile funcționează corect, rulează:

`pytest -v`

## Funcțiile principale

- `parse_path(path)` – împarte calea în chei și indexuri.
- `get_path(document, path)` – caută și returnează o valoare din document.
- `set_path(document, path, value)` – modifică o valoare fără să schimbe documentul original.
- `update_path(document, path, function)` – modifică o valoare folosind o funcție.
- `extract(document, paths)` – extrage mai multe valori dintr-un document.
- `sum_values(documents, path)` – calculează suma unor valori numerice.
- `group_sum(documents, group_path, value_path)` – grupează datele și calculează suma pentru fiecare grup.

## Rezultate și erori

Funcțiile returnează fie un rezultat pozitiv (`Ok(value)`), fie o eroare (`Err(error)`).

Printre erorile care pot apărea se numără:

- `INVALID_PATH` – calea introdusă nu este validă.
- `MISSING_FIELD` – câmpul căutat nu există.
- `MISSING_INDEX` – indexul nu există.
- `WRONG_TYPE` – tipul de date nu este cel așteptat.
- `TRANSFORM_ERROR` – a apărut o problemă la transformarea valorii.

Programul nu creează automat câmpuri care lipsesc din document.

## Cum funcționează

- Datele originale rămân neschimbate după modificări.
- La actualizarea unei valori sunt copiate doar părțile necesare din document.
- Părțile care nu au fost modificate sunt păstrate.
- Programul folosește recursivitatea pentru a găsi și modifica valorile din structuri imbricate.
- Erorile sunt returnate sub formă de rezultate, fără să oprească direct programul.

## Limitări

Numele câmpurilor pot conține litere, cifre, `_` și `-`. Nu sunt acceptate chei care conțin spații sau puncte.

De asemenea, funcția `set_path` poate modifica doar câmpuri care există deja în document.
