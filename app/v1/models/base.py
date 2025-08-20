import uuid


def generate_company_id():
    """Generate a unique company ID in the format TYE-{uniqueID}"""
    unique_part = str(uuid.uuid4()).split('-')[0].upper()  # Get first part of UUID and uppercase it
    return f"SYS-{unique_part}"

def generate_model_id(number):
    """Generate a unique model ID in the format oil_tank001, oil_tank002, ..., oil_tank999"""
    if number < 1:
        raise ValueError("Number must be greater than or equal to 1")
    
    return f"oil_tank{number:03d}"  # Formats the number as three digits (001, 002, ..., 999)