import json
import os
import pytest

from function import find_tallest, to_cm

# Общая проверка, что функция возвращает самого высокого героя среди подходящих
@pytest.mark.parametrize("gender", ["Male", "Female"])
@pytest.mark.parametrize("has_work", [True, False])
def test_returns_actual_tallest(gender, has_work):
    path = os.path.join(os.path.dirname(__file__), "api", "all.json")
    with open(path, encoding="utf-8") as f:
        heroes = json.load(f)
        
    result = find_tallest(gender, has_work)

    assert result is not None
    assert result["appearance"]["gender"].lower() == gender.lower()
    assert (result["work"]["occupation"] != "-") == has_work

    result_h = to_cm(result["appearance"]["height"][1])
    assert result_h is not None

    match = []
    for hero in heroes:
        if hero["appearance"]["gender"].lower() == gender.lower() and (hero["work"]["occupation"] != "-") == has_work:
            h_cm = to_cm(hero["appearance"]["height"][1])
            if h_cm is not None:
                match.append((hero, h_cm))
    assert match
    max_h = None
    for _, h_cm in match:
        if max_h is None or h_cm > max_h:
            max_h = h_cm
    assert result_h == max_h

# Фильтры по полу
def test_gender_filter():
    male = find_tallest("Male", True)
    female = find_tallest("Female", True)
    assert male is not None
    assert female is not None
    assert male != female
    assert male["appearance"]["gender"].lower() == "male"
    assert female["appearance"]["gender"].lower() == "female"

@pytest.mark.parametrize("gender", ["Male", "Female"])
def test_gender_filter_no_work(gender):
    result = find_tallest(gender, False)

    assert result is not None
    assert result["appearance"]["gender"].lower() == gender.lower()
    assert result["work"]["occupation"] == "-"

@pytest.mark.parametrize("gender", [None, 123, ["Male"]])
def test_gender_no_string(gender):
    with pytest.raises(AttributeError):
        find_tallest(gender, True)

@pytest.mark.parametrize("a,b", [
    ("Male", "male"),
    ("Male", "MALE"),
    ("male", "MALE"),
    ("MaLe", "male"),

    ("Female", "female"),
    ("Female", "FEMALE"),
    ("female", "FEMALE"),
    ("FeMaLe", "FEMALE")
])
def test_gender_filter_register(a, b):
    res_a = find_tallest(a, True)
    res_b = find_tallest(b, True)
    assert res_a == res_b
    if res_a is not None:
        assert res_a["appearance"]["gender"].lower() == a.lower()

# Ничего не нашлось (None)
def test_unknown_gender_true():
    assert find_tallest("Masha", True) is None

def test_unknown_gender_false():
    assert find_tallest("Masha", False) is None

def test_empty_gender_with_work():
    assert find_tallest("", True) is None

def test_empty_gender_with_no_work():
    assert find_tallest("", False) is None

def test_empty_space_gender_with_work():
    assert find_tallest("   ", True) is None

def test_empty_space_gender_with_no_work():
    assert find_tallest("   ", False) is None

# Фильтры по работе
@pytest.mark.parametrize("gender", ["Male", "Female"])
def test_has_work_filter(gender):
    with_work = find_tallest(gender, True)
    without_work = find_tallest(gender, False)
    if with_work is not None:
        assert with_work["work"]["occupation"] != "-"
        assert with_work["appearance"]["gender"].lower() == gender.lower()
    if without_work is not None:
        assert without_work["work"]["occupation"] == "-"
        assert without_work["appearance"]["gender"].lower() == gender.lower()

# Тесты для функци to_cm
@pytest.mark.parametrize("value, expected", [
    ("180 cm", 180.0),
    ("180.5 cm", 180.5),
    ("1.8 meters", 180.0),
    ("2 meters", 200.0),
    ("0 cm", 0.0)
])
def test_to_cm_valid(value, expected):
    assert to_cm(value) == expected