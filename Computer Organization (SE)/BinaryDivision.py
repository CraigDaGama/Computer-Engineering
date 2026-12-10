def to_binary(n, bits):
    return format(n, f'0{bits}b')


def twos_complement(binary):
    bits = len(binary)
    value = int(binary, 2)
    value = (~value + 1) & ((1 << bits) - 1)
    return format(value, f'0{bits}b')


def binary_add(a, b):
    bits = len(a)
    result = (int(a, 2) + int(b, 2)) & ((1 << bits) - 1)
    return format(result, f'0{bits}b')


def left_shift(A, Q):
    combined = A + Q
    shifted = combined[1:] + "0"

    n = len(A)

    return shifted[:n], shifted[n:]


def is_negative(binary):
    return binary[0] == '1'


def print_line():
    print("+------+----------+----------+----------------------+-------+")


def print_row(step, A, Q, operation, count):
    print(
        f"| {str(step):^4} "
        f"| {A:^8} "
        f"| {Q:^8} "
        f"| {operation:^20} "
        f"| {str(count):^5} |"
    )


def restoring_division(dividend, divisor):

    if divisor == 0:
        print("Division by zero not allowed.")
        return

    bits = max(
        dividend.bit_length(),
        divisor.bit_length()
    ) + 1

    A = "0" * bits
    Q = to_binary(dividend, bits)

    M = to_binary(divisor, bits)
    minus_M = twos_complement(M)

    count = bits

    print("\n" + "=" * 75)
    print("           RESTORING DIVISION ALGORITHM")
    print("=" * 75)

    print(f"\nDividend (Q) = {dividend}")
    print(f"Divisor  (M) = {divisor}")

    print(f"\nA  = {A}")
    print(f"Q  = {Q}")
    print(f"M  = {M}")
    print(f"-M = {minus_M}")

    print()

    print_line()
    print_row("Step", "A", "Q", "Operation", "Cnt")
    print_line()

    print_row("Init", A, Q, "Initial State", count)

    step = 1

    while count > 0:

        A, Q = left_shift(A, Q)
        print_row(step, A, Q, "Left Shift", count)

        A = binary_add(A, minus_M)
        print_row("", A, Q, "A = A - M", count)

        if is_negative(A):

            Q = Q[:-1] + "0"
            print_row("", A, Q, "Q0 = 0", count)

            A = binary_add(A, M)
            print_row("", A, Q, "Restore A", count)

        else:

            Q = Q[:-1] + "1"
            print_row("", A, Q, "Q0 = 1", count)

        count -= 1
        step += 1

    print_line()

    quotient = int(Q, 2)
    remainder = int(A, 2)

    print("\nFINAL RESULT")
    print("-" * 75)

    print(f"Quotient  (Q) = {Q} = {quotient}")
    print(f"Remainder (A) = {A} = {remainder}")

    print("\nVerification")
    print("-" * 75)
    print(
        f"{dividend} = ({divisor} × {quotient}) + {remainder}"
    )


def main():

    print("=" * 50)
    print("      BINARY DIVISION")
    print("=" * 50)

    dividend = int(input("\nEnter Dividend : "))
    divisor = int(input("Enter Divisor  : "))

    restoring_division(dividend, divisor)


if __name__ == "__main__":
    main()