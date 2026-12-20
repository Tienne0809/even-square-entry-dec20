import sys


def main():
    # Tokens may run to 1,000 digits (and the exact sum past 2,000), so lift
    # Python's decimal-conversion cap before parsing or printing anything.
    sys.set_int_max_str_digits(0)
    total = 0
    # Parity is decided by the last digit alone, so odd tokens -- however
    # huge -- are skipped without ever paying to parse them as integers.
    # split() absorbs any mix of spaces, tabs and newlines, and empty input
    # simply leaves the total at zero.
    for token in sys.stdin.buffer.read().split():
        if token[-1:] in b"02468":
            value = int(token)
            total += value * value
    sys.stdout.write(str(total) + "\n")


if __name__ == "__main__":
    main()
