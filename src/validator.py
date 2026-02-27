import csv

def load_csv(file_path):
    with open(file_path,newline="") as f:
        reader = list(csv.DictReader(f))

    return reader

def validate_schema(data,expected_columns):
    if not data:
        return {"valid":False,"missing_columns":expected_columns}
    
    actual_columns=data[0].keys()
    missing = [col for col in expected_columns if col not in actual_columns]

    return {
        "valid":len(missing)==0,
        "missing_columns":missing
    }
    

def check_missing(data):
    missing_count=0
    for row in data:
        for value in row.values():
            if value is None or value.strip()=="":
                missing_count +=1

    return missing_count

def check_duplicates(data):
    seen = set()
    duplicates = 0

    for row in data:
        row_tuple = tuple(sorted(row.items()))
        if row_tuple in seen:
            duplicates += 1
        else:
            seen.add(row_tuple)

    return duplicates


def check_numeric_range(data, column, min_val, max_val):
    invalid = 0
    for row in data:
        try:
            value = float(row[column])
            if value < min_val or value > max_val:
                invalid += 1
        except (ValueError, KeyError):
            invalid += 1
    return invalid


def generate_report(data, expected_columns):
    schema_result = validate_schema(data, expected_columns)

    report = {
        "schema_valid": schema_result["valid"],
        "missing_columns": schema_result["missing_columns"],
        "missing_values": check_missing(data),
        "duplicate_rows": check_duplicates(data),
    }

    return report
