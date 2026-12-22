import pytest

from app.quote import calculate_quote, validate


def test_ejemplo_del_enunciado():
    assert calculate_quote(30, "auto", 10000) == {
        "basePremium": 500,
        "ageSurcharge": 0,
        "productSurcharge": 0,
        "finalPremium": 500,
    }


def test_recargo_menor_de_25_y_hogar():
    q = calculate_quote(22, "home", 10000)
    assert q["ageSurcharge"] == 100
    assert q["productSurcharge"] == 25
    assert q["finalPremium"] == 625


def test_recargo_mayor_de_60():
    assert calculate_quote(65, "auto", 20000)["ageSurcharge"] == 150


@pytest.mark.parametrize("age", [25, 60])
def test_limites_de_edad_sin_recargo(age):
    assert calculate_quote(age, "auto", 1000)["ageSurcharge"] == 0


def test_datos_validos():
    assert validate({"age": 30, "productType": "auto", "insuredAmount": 10000}) is None


@pytest.mark.parametrize(
    "data, error",
    [
        ({"productType": "auto", "insuredAmount": 100}, "Missing field: age"),
        ({"age": 30, "productType": "vida", "insuredAmount": 100}, "Invalid field: productType"),
        ({"age": "30", "productType": "auto", "insuredAmount": 100}, "Invalid field: age"),
        ({"age": 30, "productType": "auto", "insuredAmount": -5}, "Invalid field: insuredAmount"),
    ],
)
def test_datos_invalidos(data, error):
    assert validate(data) == error
