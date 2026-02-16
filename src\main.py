import argparse

def main():
    parser = argparse.ArgumentParser(
        description='CLI Interest Calculator',
        epilog='Examples:\n'
               '  python src/main.py 1000 5 2  # compound monthly\n'
               '  python src/main.py 1000 5 2 --simple  # simple interest'
    )
    parser.add_argument('principal', type=float, help='Principal amount')
    parser.add_argument('rate', type=float, help='Annual interest rate (%)')
    parser.add_argument('time', type=float, help='Time in years')
    parser.add_argument('--simple', action='store_true', help='Use simple interest (default: compound)')
    parser.add_argument('--freq', type=int, default=12, help='Compounding frequency per year (default: 12)')

    args = parser.parse_args()

    principal = args.principal
    rate = args.rate / 100
    time = args.time
    freq = args.freq

    if args.simple:
        amount = principal * (1 + rate * time)
    else:
        amount = principal * (1 + rate / freq) ** (freq * time)

    interest = amount - principal

    print(f"Principal: ${principal:,.2f}")
    print(f"Interest:  ${interest:,.2f}")
    print(f"Total:     ${amount:,.2f}")

if __name__ == "__main__":
    main()
