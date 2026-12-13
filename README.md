# Procesor de documente JSON imbricate

Bibliotecă Python pentru citirea, extragerea, transformarea și agregarea datelor din documente JSON imbricate, prin căi precum `comanda.produse[0].pret`.

## Instalare și rulare

Necesită Python 3.10+.

```bash
python -m venv .venv
```
Windows: `.venv\\Scripts\\activate`  
macOS/Linux: `source .venv/bin/activate`

```bash
pip install -r requirements.txt
python app.py
```

Teste:
```bash
pytest -v
```

## Funcții

- `parse_path(path)` — parsează chei și indexuri.
- `get_path(document, path)` — citește o valoare.
- `set_path(document, path, value)` — actualizează imutabil o cale existentă.
- `update_path(document, path, function)` — transformă valoarea cu o funcție.
- `extract(document, paths)` — extrage mai multe câmpuri.
- `sum_values(documents, path)` — însumează valori numerice.
- `group_sum(documents, group_path, value_path)` — însumează pe grupuri.

## Result și erori

Operațiile întorc `Ok(value)` sau `Err(error)`. Coduri posibile: `INVALID_PATH`, `MISSING_FIELD`, `MISSING_INDEX`, `WRONG_TYPE`, `TRANSFORM_ERROR`. Nu se creează automat câmpuri lipsă.

## Principii

- Funcții pure: documentul inițial nu este modificat.
- Actualizare imutabilă: sunt copiate doar structurile de pe ramura schimbată.
- Partajare structurală: ramurile nemodificate sunt reutilizate.
- Recursivitate structurală: actualizarea coboară pe cale și reconstruiește drumul.
- `Result`: erorile obișnuite sunt întoarse ca valori.

## Limitări

Cheile acceptă litere, cifre, `_` și `-`. Nu sunt suportate chei cu spații sau puncte. `set_path` actualizează doar căi deja existente.
