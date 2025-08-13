#!/usr/bin/env python3
"""
Example usage of the sophone Python package.
"""

from sophone import (
    validate, 
    normalize_e164, 
    format_local, 
    format_international,
    get_operator, 
    get_operator_info,
    get_all_operators,
    validate_batch
)

def main():
    print("🇸🇴 Sophone Python Package Demo\n")
    
    # Test numbers
    test_numbers = [
        "+252 61 123 4567",  # Hormuud
        "0771234567",        # Hormuud  
        "+252621234567",     # Somtel
        "0631234567",        # Telesom
        "123456789",         # Invalid prefix
        "invalid"            # Invalid input
    ]
    
    print("1. Individual Validation:")
    print("-" * 40)
    for number in test_numbers[:4]:  # Only valid ones
        result = validate(number)
        if result.ok:
            print(f"✓ {number}")
            print(f"  E.164: {result.value['e164']}")
            print(f"  Local: {result.value['local']}")
            print(f"  Operator: {result.value['operator']}")
            print()
    
    print("2. Formatting Examples:")
    print("-" * 40)
    number = "0611234567"
    print(f"Original: {number}")
    print(f"E.164: {normalize_e164(number)}")
    print(f"Local: {format_local(number)}")
    print(f"International: {format_international(number)}")
    print()
    
    print("3. Operator Information:")
    print("-" * 40)
    info = get_operator_info("+252771234567")
    if info:
        print(f"Name: {info['name']}")
        print(f"Prefixes: {', '.join(info['prefixes'])}")
        print(f"Website: {info['website']}")
        print(f"Type: {info['type']}")
    print()
    
    print("4. All Operators:")
    print("-" * 40)
    operators = get_all_operators()
    for op in operators:
        prefixes = ', '.join(op['prefixes'])
        print(f"{op['name']} ({prefixes})")
    print()
    
    print("5. Batch Processing:")
    print("-" * 40)
    results = validate_batch(test_numbers)
    for result in results:
        if result['ok']:
            operator = result['value']['operator'] or 'Unknown'
            print(f"✓ {result['input']} → {result['value']['e164']} ({operator})")
        else:
            print(f"✗ {result['input']} → {result['error']['message']}")
    
    valid_count = sum(1 for r in results if r['ok'])
    print(f"\nSummary: {valid_count}/{len(results)} valid numbers")

if __name__ == "__main__":
    main()