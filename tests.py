import pytest

from function import find_tallest


# Общая проверка, что функция возвращает
def test_returns_dict_or_none():
    result = find_tallest("Male", True)
    assert result is None or isinstance(result, dict)

def test_returns_correct_dict():
    result = find_tallest("Male", True)
    assert result is not None
    assert isinstance(result, dict)
    assert result["appearance"]["height"][1]

# Фильтры по полу
def test_gender_filter():
    male = find_tallest("Male", True)
    female = find_tallest("Female", True)
    assert male is not None
    assert female is not None
    assert male != female

@pytest.mark.parametrize("a,b", [
    ("Male", "male"),
    ("Male", "MALE"),
    ("male", "MALE"),

    ("Female", "female"),
    ("Female", "FEMALE"),
    ("female", "FEMALE")
])

def test_gender_filter_register(a, b):
    res_a = find_tallest(a, True)
    res_b = find_tallest(b, True)
    assert res_a is not None
    assert res_b is not None
    assert res_a == res_b

# ничего не нашлось (None)
def test_unknown_gender_true():
    assert find_tallest("Masha", True) is None

def test_unknown_gender_false():
    assert find_tallest("Masha", False) is None

def test_empty_gender():
    assert find_tallest("", True) is None

def test_empty_space_gender():
    assert find_tallest("   ", True) is None

# Фильтр по работе
def test_has_work_filter():
    with_work = find_tallest("Male", True)
    without_work = find_tallest("Male", False)
    assert with_work != without_work