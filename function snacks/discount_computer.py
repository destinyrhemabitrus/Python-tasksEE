"""Question 2"""

def discount(name,original_price,promo_code):
    if(promo_code == "SAVE10"):
        discount = (original_price * 10)/100
        price_to_pay = original_price - discount
#        print("discounted price: " + price_to_pay)
        print(f"discounted price: {price_to_pay}")
    elif(promo_code == "HALFOFF"):
        discount = (original_price * 50)/100
        price_to_pay = original_price - discount
#        print("discounted price: " + price_to_pay)
        print(f"discounted price: {price_to_pay}")
    elif(promo_code != "SAVE10" and promo_code != "HALFOFF"):
        print(original_price)

name = "Biscuit"
original_price = 1000
promo_code = "HALFOFF"
discount(name,original_price, promo_code)

