# Simple and Compound Interest Calculator

def calculate_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

def calculate_compound_interest(principal, rate, time):
    amount = principal * (pow((1 + rate / 100), time))
    return amount - principal

if __name__ == "__main__":
    p = 10000  # Principal amount in BDT
    r = 8.5    # Annual interest rate in %
    t = 3      # Time in years

    si = calculate_simple_interest(p, r, t)
    ci = calculate_compound_interest(p, r, t)

    print(f"Principal Amount: {p} BDT")
    print(f"Simple Interest after {t} years: {si:.2f} BDT")
    print(f"Compound Interest after {t} years: {ci:.2f} BDT")
