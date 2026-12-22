"""Cálculo de cotizaciones de seguros (auto y hogar)."""

BASE_RATE = 0.05
PRODUCT_SURCHARGES = {"auto": 0.0, "home": 0.05}
REQUIRED_FIELDS = ("age", "productType", "insuredAmount")


def validate(data):
    """Devuelve None si los datos son válidos o un mensaje de error."""
    for field in REQUIRED_FIELDS:
        if field not in data:
            return f"Missing field: {field}"
    age = data["age"]
    if not isinstance(age, int) or isinstance(age, bool) or not 0 <= age <= 120:
        return "Invalid field: age"
    if data["productType"] not in PRODUCT_SURCHARGES:
        return "Invalid field: productType"
    amount = data["insuredAmount"]
    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
        return "Invalid field: insuredAmount"
    return None


def calculate_quote(age, product_type, insured_amount):
    """Calcula la prima base, los recargos y la prima final."""
    base = insured_amount * BASE_RATE
    if age < 25:
        age_rate = 0.20
    elif age > 60:
        age_rate = 0.15
    else:
        age_rate = 0.0
    age_surcharge = base * age_rate
    product_surcharge = base * PRODUCT_SURCHARGES[product_type]
    return {
        "basePremium": round(base, 2),
        "ageSurcharge": round(age_surcharge, 2),
        "productSurcharge": round(product_surcharge, 2),
        "finalPremium": round(base + age_surcharge + product_surcharge, 2),
    }
