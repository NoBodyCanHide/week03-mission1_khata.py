khata = {}

def add_due (khata, name, amount):

    if amount <= 0:
        return "Due Amount Must Be More Than Zero(0)"
    khata[name] = khata.get(name,0) + amount
    return khata[name]

def pay(khata,name,amount=None):
    if name not in khata:
        return "Not Enlisted"
    if amount is None:
        amount = khata[name]
    if amount <= 0:
        return "Amount Must Be More Than Zero(0)"
    if amount >= khata[name]:
        extra = amount - khata[name]
        del khata[name]
        return amount, extra
    else:
        khata[name] -= amount
        return amount, 0

def total_due(khata):
    return sum(khata.values())

def top_debtor(khata):
    if not khata:
        return None
    name = max(khata, key=khata.get)
    return (name, khata[name])

def report(khata):
    print("\n=========== MAMUR DOKANER BAKIR KHATA ==========")
    if not khata:
        print("No Due Amount")
        return
    for name, amount in khata.items():
        print(f"{name} : {amount}")
    print("\n--------------------------------------------------")
    print(f"Total Due: {total_due(khata)} taka")

    debtor = top_debtor(khata)

    print(f"Top Debtor: {debtor[0]} ({debtor[1]})")
    print("\n==================================================")


def add_many(khata, *entries):
    for name, amount in entries:
        result = add_due(khata, name, amount)
        if isinstance(result, str):
            return khata

# add due

add_due(khata, "Rohim", 500)
add_due(khata, "Korim", 1200)
add_due(khata, "Rohim", 300)
add_due(khata, "Sumi", 450)

# Report
report(khata)

payment, extra = pay(khata, "Korim", 700)
print("\nKorim's Payment:", payment)
print("Korim's Present Due:", khata["Korim"])

payment, extra = pay(khata, "Sumi", 450)
print("\nSumi's Payment:", payment)


payment, extra = pay(khata, "Rohim", 1000)
print("\nRohim's Payment:", payment)
print("Return to Rohim:", extra)

print("\nPresent Due Statement:", khata)
print("\nTotal Due:", total_due(khata))





    