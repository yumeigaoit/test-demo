# Utility Functions

def format_string(s, prefix="", suffix=""):
    return f"{prefix}{s}{suffix}"

def validate_input(value, min_length=1, max_length=100):
    if not value:
        return False
    if len(value) < min_length or len(value) > max_length:
        return False
    return True

def calculate_percentage(part, total):
    if total == 0:
        return 0
    return (part / total) * 100

if __name__ == "__main__":
    print(format_string("Hello", prefix="[", suffix="]"))
    print(validate_input("test"))
    print(calculate_percentage(25, 100))
