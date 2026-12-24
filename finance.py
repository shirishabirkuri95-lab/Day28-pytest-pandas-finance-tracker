def calculate_total(amounts):
    if not amounts: return 0
    return sum(a for a in amounts if a and a>0)

def calculate_average(amounts):
    valid=[a for a in amounts if a and a>0]
    if not valid: return 0
    return sum(valid)/len(valid)

def filter_by_type(records, record_type):
    if not records: return []
    return [r for r in records if r.get("type")==record_type]

def validate_amount(amount):
    if amount is None: return False
    if amount<=0: return False
    return True

def get_category_total(records, category):
    if not records: return 0
    return sum(r["amount"] for r in records if r.get("category")==category and validate_amount(r.get("amount")))
