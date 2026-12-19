def calculate_subtotal(price, quantity):
    return price * quantity

def calculate_discount(subtotal, discount_percentage):
    return subtotal * discount_percentage / 100

def calculate_gst(amount, gst_percentage=18):
    return amount * gst_percentage / 100

def generate_order_summary(
        customer_name,
        product_name,
        price,
        quantity,
        discount_percentage=10
):

    subtotal = calculate_subtotal(price, quantity)

    discount = calculate_discount(
        subtotal,
        discount_percentage
    )

    taxable_amount = subtotal - discount 

    gst = calculate_gst(taxable_amount)

    final_amount = taxable_amount + gst

    return {
        "customer": customer_name,
        "product": product_name,
        "quantity": quantity,
        "subtotal": subtotal,
        "discount": discount,
        "gst": gst,
        "final_amount": final_amount
    }

order = generate_order_summary(
    customer_name="Rahul",
    product_name="Laptop",
    price=50000,
    quantity=2,
    discount_percentage=10
)

for key, value in order.items():
    print(key, ":", value)