def calculate_bill(amount):
    if amount < 500:
        percentage_offer = amount * 0.05
        percentage_offer = amount - percentage_offer
        print(percentage_offer)
    elif amount >= 500 and amount < 2500:
        percentage_offer = amount * 0.10
        percentage_offer = amount - percentage_offer
        print(percentage_offer)
    else:
        percentage_offer = amount * 0.200
        percentage_offer = amount - percentage_offer
        print(percentage_offer)
    return amount


amount = int(input())
result = calculate_bill(amount)
