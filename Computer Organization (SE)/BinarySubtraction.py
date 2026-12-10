def decimal_to_binary(n, bits=8):
    return format(n, f'0{bits}b')


def ones_complement(binary):
    return ''.join('1' if bit == '0' else '0' for bit in binary)


def twos_complement(binary):
    ones = ones_complement(binary)
    twos = format(int(ones, 2) + 1, f'0{len(binary)}b')
    return ones, twos[-len(binary):]


def binary_add(a, b):
    carry = 0
    result = ""

    for i in range(len(a) - 1, -1, -1):
        total = int(a[i]) + int(b[i]) + carry

        result = str(total % 2) + result
        carry = total // 2

    return result, carry


def binary_to_decimal(binary):
    if binary[0] == '0':
        return int(binary, 2)

    inverted = ''.join('1' if b == '0' else '0' for b in binary)
    magnitude = int(inverted, 2) + 1
    return -magnitude


def main():
    print("=" * 50)
    print("      BINARY SUBTRACTION")
    print("=" * 50)

    a = int(input("Enter first number (A): "))
    b = int(input("Enter second number (B): "))

    print("\nSTEP 1: Decimal Numbers")
    print("-" * 50)
    print(f"A = {a}")
    print(f"B = {b}")

    a_bin = decimal_to_binary(abs(a))
    b_bin = decimal_to_binary(abs(b))

    print("\nSTEP 2: Binary Conversion")
    print("-" * 50)
    print(f"{a} = {a_bin}")
    print(f"{b} = {b_bin}")

    print("\nSTEP 3: Find 2's Complement of B")
    print("-" * 50)

    ones, twos = twos_complement(b_bin)

    print(f"B              : {b_bin}")
    print(f"1's Complement : {ones}")
    print(f"2's Complement : {twos}")

    print("\nSTEP 4: Add A and 2's Complement of B")
    print("-" * 50)

    result, carry = binary_add(a_bin, twos)

    print(f"    {a_bin}")
    print(f"+   {twos}")
    print("-" * 14)
    print(f"    {result}")

    print("\nCarry Out =", carry)

    print("\nSTEP 5: Interpret Result")
    print("-" * 50)

    if carry == 1:
        decimal_result = int(result, 2)

        print("Carry generated → Positive Result")
        print(f"Binary Result  : {result}")
        print(f"Decimal Result : {decimal_result}")

    else:
        ones_r = ones_complement(result)
        twos_r = format(int(ones_r, 2) + 1, '08b')

        decimal_result = -int(twos_r, 2)

        print("No Carry → Negative Result")
        print(f"Binary Result  : {result}")
        print(f"1's Complement : {ones_r}")
        print(f"2's Complement : {twos_r}")
        print(f"Decimal Result : {decimal_result}")

    print("\nVerification")
    print("-" * 50)
    print(f"{a} - {b} = {a - b}")

    if decimal_result == (a - b):
        print("✓ Correct")
    else:
        print("✗ Overflow occurred")


if __name__ == "__main__":
    main()