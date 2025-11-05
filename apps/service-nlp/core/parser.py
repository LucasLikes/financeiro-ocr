import re
from datetime import datetime, timedelta
import dateparser

CATEGORIES = {
    "mercado": "Alimentação",
    "supermercado": "Alimentação",
    "restaurante": "Alimentação",
    "lanche": "Alimentação",
    "uber": "Transporte",
    "gasolina": "Transporte",
    "ônibus": "Transporte",
    "salário": "Salário",
    "internet": "Contas Fixas",
    "aluguel": "Contas Fixas",
    "academia": "Saúde",
    "cinema": "Lazer",
}

def parse_natural_text(text: str) -> dict:
    text = text.lower().strip()

    # Detectar tipo de transação
    if any(w in text for w in ["gastei", "paguei", "comprei"]):
        tx_type = "expense"
    elif any(w in text for w in ["recebi", "ganhei", "entrou", "salário"]):
        tx_type = "income"
    else:
        tx_type = "expense"  # padrão

    # Extrair valor
    value_match = re.search(r"(\d+[.,]?\d*)\s*(reais|r\$)?", text)
    value = float(value_match.group(1).replace(",", ".")) if value_match else None

    # Extrair data (hoje, ontem, etc.)
    if "ontem" in text:
        date = (datetime.now() - timedelta(days=1)).date()
    elif "hoje" in text:
        date = datetime.now().date()
    else:
        parsed = dateparser.parse(text, languages=["pt"])
        date = parsed.date() if parsed else datetime.now().date()

    # Categoria provável
    category = "Outros"
    for word, cat in CATEGORIES.items():
        if word in text:
            category = cat
            break

    # Descrição
    description = None
    for w in CATEGORIES.keys():
        if w in text:
            description = w
            break
    description = description or text.split(" ")[-1]

    return {
        "type": tx_type,
        "value": value,
        "description": description.capitalize(),
        "category": category,
        "expenseType": "variaveis" if tx_type == "expense" else None,
        "date": str(date)
    }
