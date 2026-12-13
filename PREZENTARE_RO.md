# Prezentarea proiectului — Procesor JSON imbricat

## Scop
Bibliotecă Python care simplifică lucrul cu răspunsuri JSON imbricate. Datele sunt accesate prin căi precum `comanda.produse[0].pret`.

## Funcționalități
- citirea valorilor de la o cale;
- actualizare imutabilă;
- transformare cu funcții primite ca argument;
- extragerea mai multor câmpuri;
- agregare numerică și grupare;
- erori explicite prin `Result`.

## Concepte demonstrate
**Structuri imbricate:** dicționare și liste conținute unele în altele.

**Actualizare imutabilă:** `set_path` întoarce o structură nouă și păstrează originalul.

**Result:** `Ok(value)` indică succes, iar `Err(error)` descrie problema.

**Recursivitate structurală:** funcția de actualizare parcurge recursiv segmentele căii și reconstruiește ramura modificată.

**Funcții de ordin superior:** `update_path` primește o funcție, de exemplu `lambda pret: pret * 0.9`.

## Exemplu

```python
doc = {"comanda": {"produse": [{"nume": "Caiet", "pret": 12}]}}
nou = set_path(doc, "comanda.produse[0].pret", 15)
```

Citirea aceleiași căi din `nou.value` întoarce `Ok(15)`, iar documentul `doc` păstrează prețul `12`.

## Testarea cerințelor
Testele verifică:
1. scriere urmată de citire;
2. scrierea aceleiași valori este no-op;
3. documentul original rămâne nemodificat;
4. ramurile neatinse sunt partajate structural;
5. câmpurile lipsă și tipurile greșite produc `Err`.

## Comenzi
```bash
pip install -r requirements.txt
python app.py
pytest -v
```

## Extensii posibile
Suport pentru chei cu spații, filtrare/sortare, medie/minim/maxim și validare JSON Schema.
