CURRENCIES = {
    "USD": {"symbol": "$", "rate": 1.0, "name": "US Dollar", "flag": "🇺🇸", "decimals": 2},
    "UZS": {"symbol": "so'm", "rate": 12850.0, "name": "O'zbek so'mi", "flag": "🇺🇿", "decimals": 0},
    "RUB": {"symbol": "₽", "rate": 92.0, "name": "Российский рубль", "flag": "🇷🇺", "decimals": 0},
    "EUR": {"symbol": "€", "rate": 0.92, "name": "Euro", "flag": "🇪🇺", "decimals": 2},
    "TRY": {"symbol": "₺", "rate": 34.5, "name": "Türk Lirası", "flag": "🇹🇷", "decimals": 0},
    "KZT": {"symbol": "₸", "rate": 495.0, "name": "Қазақ теңгесі", "flag": "🇰🇿", "decimals": 0},
    "GBP": {"symbol": "£", "rate": 0.79, "name": "British Pound", "flag": "🇬🇧", "decimals": 2},
    "AED": {"symbol": "د.إ", "rate": 3.67, "name": "UAE Dirham", "flag": "🇦🇪", "decimals": 2},
}


def format_price(usd_amount: float, currency_code: str = "USD") -> str:
    """Convert USD amount to target currency and format cleanly."""
    cur = CURRENCIES.get(currency_code, CURRENCIES["USD"])
    converted = usd_amount * cur["rate"]
    decimals = cur["decimals"]
    if decimals == 0:
        formatted = f"{int(round(converted)):,}".replace(",", " ")
    else:
        formatted = f"{converted:,.{decimals}f}".replace(",", " ")

    if currency_code in ("USD", "EUR", "GBP"):
        return f"{cur['symbol']}{formatted}"
    return f"{formatted} {cur['symbol']}"
