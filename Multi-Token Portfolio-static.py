tokens = ["ETH", "USDC", "LINK", "AAVE"]
num = len(tokens)  # for calculations
amount = [3.5, 2500, 85, 12]
tokens_and_amounts = tokens + amount
E, U, L, A = amount  # for calculatins
prices = [3200.50, 1.00, 18.50, 95.20]
# user input
name = input("Enter Your Name:")
raw_addr = input("Enter Your Address:")
addr = raw_addr.strip().replace(" ", "")
short_addr = addr[:6] + "..." + addr[-4:]
# values
eth = amount[0] * prices[0]
usdc = amount[1] * prices[1]
link = amount[2] * prices[2]
aave = amount[3] * prices[3]
portfolio = eth + usdc + link + aave
# portfolio
print("=" * 45)
print("\tPORTFOLIO SUMMARY")
print("=" * 45)
print(f"Owner: {name}")
print(f"Wallet:", short_addr)
print("-" * 45)
print("Token Holdings:")
print(f"ETH :\t{E}\t${eth:,.2f}")
print(f"USDC:\t{U}\t${usdc:,.2f}")
print(f"LINK :\t{L}\t${link:,.2f}")
print(f"AAVE :\t{A}\t${aave:,.2f}")
print("-" * 45)
print(f"Total Tokens:\t{num}")
print(f"Total Value:\t{(eth + usdc + link + aave):,.2f}")
