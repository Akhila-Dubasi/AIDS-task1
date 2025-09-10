def apply_discount(price, discount=0):
    return price - (price * discount / 100)
def add_gst(price, gst=18):
    return price + (price * gst / 100)
def generate_invoice(cart, discount=0, gst=18):
    subtotal = 0
    for item, price in cart.items():
        print(f"{item:<15}: ₹{price}")
        subtotal += price
    print(f"Subtotal: ₹{subtotal}")
    subtotal_after_discount = apply_discount(subtotal, discount)
    print(f"After {discount}% discount: ₹{subtotal_after_discount:.2f}")
    total = add_gst(subtotal_after_discount, gst)
    print(f"After {gst}% GST: ₹{total:.2f}")
