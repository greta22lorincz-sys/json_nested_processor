from copy import deepcopy
import pytest
from hypothesis import given, strategies as st
from domain import Err, Ok
from paths import parse_path
from processor import get_path, set_path, update_path, group_sum

@pytest.fixture
def doc():
    return {"comanda":{"produse":[{"nume":"Caiet","pret":12},{"nume":"Pix","pret":4}],"client":{"oras":"Oradea"}}}

def test_read(doc):
    assert get_path(doc, "comanda.produse[0].pret") == Ok(12)

def test_write_then_read(doc):
    changed = set_path(doc, "comanda.produse[0].pret", 20)
    assert isinstance(changed, Ok)
    assert get_path(changed.value, "comanda.produse[0].pret") == Ok(20)

def test_original_unchanged(doc):
    before = deepcopy(doc)
    set_path(doc, "comanda.produse[0].pret", 20)
    assert doc == before

def test_same_value_is_noop(doc):
    result = set_path(doc, "comanda.produse[0].pret", 12)
    assert isinstance(result, Ok) and result.value is doc

def test_structural_sharing(doc):
    result = set_path(doc, "comanda.produse[0].pret", 20)
    assert result.value is not doc
    assert result.value["comanda"]["client"] is doc["comanda"]["client"]

def test_missing_and_wrong_type(doc):
    assert get_path(doc, "comanda.lipsa") .error.code == "MISSING_FIELD"
    assert get_path(doc, "comanda.client.oras[0]").error.code == "WRONG_TYPE"

def test_update(doc):
    result = update_path(doc, "comanda.produse[0].pret", lambda x: x * 2)
    assert get_path(result.value, "comanda.produse[0].pret") == Ok(24)

def test_bad_path():
    assert isinstance(parse_path("comanda..pret"), Err)
    assert isinstance(parse_path("produse[abc]"), Err)

def test_group_sum():
    docs = [{"oras":"Oradea","total":10},{"oras":"Cluj","total":5},{"oras":"Oradea","total":7}]
    assert group_sum(docs, "oras", "total") == Ok({"Oradea":17, "Cluj":5})

@given(st.integers(), st.integers())
def test_property_write_read_and_original_unchanged(old, new):
    doc = {"valoare": old}
    changed = set_path(doc, "valoare", new)
    assert get_path(changed.value, "valoare") == Ok(new)
    assert doc["valoare"] == old
