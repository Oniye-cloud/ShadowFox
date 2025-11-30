def format_number(num, format_char):
    """Format a number using the format function"""
    result = format(num, format_char)
    return result

result = format_number(145, 'o')
print(f"format(145, 'o') = {result}")
print(f"Representation: Octal (base-8) number system")
print()