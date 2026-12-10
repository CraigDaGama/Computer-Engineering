def to_binary(n, bits):
    """Convert signed integer to binary."""
    if n >= 0:
        return format(n, f'0{bits}b')
    return format((1 << bits) + n, f'0{bits}b')


def twos_complement(binary):
    """Return 2's complement of a binary string."""
    bits = len(binary)
    value = int(binary, 2)
    value = (~value + 1) & ((1 << bits) - 1)
    return format(value, f'0{bits}b')


def binary_add(a, b):
    """Add two binary strings."""
    bits = len(a)
    result = (int(a, 2) + int(b, 2)) & ((1 << bits) - 1)
    return format(result, f'0{bits}b')


def arithmetic_right_shift(A, Q, Q1):
    """Perform arithmetic right shift on A,Q,Q-1."""
    combined = A + Q + Q1

    sign_bit = combined[0]

    shifted = sign_bit + combined[:-1]

    n = len(A)

    A = shifted[:n]
    Q = shifted[n:2 * n]
    Q1 = shifted[-1]

    return A, Q, Q1


def print_separator():
    print("+------+----------+----------+------+------------------+-------+")


def print_row(step, A, Q, Q1, operation, count):
    print(
        f"| {str(step):^4} "
        f"| {A:^8} "
        f"| {Q:^8} "
        f"| {Q1:^4} "
        f"| {operation:^16} "
        f"| {str(count):^5} |"
    )


def binary_to_decimal(binary):
    """Convert signed binary to decimal."""
    bits = len(binary)

    if binary[0] == '0':
        return int(binary, 2)

    return int(binary, 2) - (1 << bits)


def booths_multiplication(multiplicand, multiplier):

    bits = max(
        abs(multiplicand).bit_length(),
        abs(multiplier).bit_length()
    ) + 1

    M = to_binary(multiplicand, bits)
    minus_M = twos_complement(M)

    A = "0" * bits
    Q = to_binary(multiplier, bits)
    Q1 = "0"

    count = bits

    print("\n" + "=" * 70)
    print("          BOOTH'S MULTIPLICATION ALGORITHM")
    print("=" * 70)

    print(f"\nMultiplicand (M) = {multiplicand}")
    print(f"Multiplier   (Q) = {multiplier}")

    print(f"\nM   = {M}")
    print(f"-M  = {minus_M}")

    print()

    print_separator()
    print_row("Step", "A", "Q", "Q-1", "Operation", "Cnt")
    print_separator()

    print_row("Init", A, Q, Q1, "Initial State", count)

    step = 1

    while count > 0:

        q0 = Q[-1]

        if q0 == '0' and Q1 == '1':
            A = binary_add(A, M)
            operation = "A = A + M"

        elif q0 == '1' and Q1 == '0':
            A = binary_add(A, minus_M)
            operation = "A = A - M"

        else:
            operation = "No Operation"

        print_row(step, A, Q, Q1, operation, count)

        A, Q, Q1 = arithmetic_right_shift(A, Q, Q1)

        count -= 1

        print_row("", A, Q, Q1, "AR Shift", count)

        step += 1

    print_separator()

    result_binary = A + Q
    result_decimal = binary_to_decimal(result_binary)

    print("\nFINAL RESULT")
    print("-" * 70)

    print(f"AQ (Binary)      = {result_binary}")
    print(f"Decimal Result   = {result_decimal}")

    print("\nVerification")
    print("-" * 70)
    print(f"{multiplicand} × {multiplier} = {multiplicand * multiplier}")

    if result_decimal == multiplicand * multiplier:
        print("✓ Correct")
    else:
        print("✗ Error")


def main():
    print("=" * 50)
    print("       BOOTH'S MULTIPLICATION")
    print("=" * 50)

    multiplicand = int(input("\nEnter Multiplicand (M): "))
    multiplier = int(input("Enter Multiplier (Q): "))

    booths_multiplication(multiplicand, multiplier)


if __name__ == "__main__":
    main()