from carrier.carrier_service import insert_carrier

def add_carrier():
    try:
        name = input("Carrier Name: ")
        d30 = int(input("Discount 30 days advance booking: "))
        d60 = int(input("Discount 60 days advance booking: "))
        d90 = int(input("Discount 90 days advance booking: "))
        bulk = int(input("Bulk Booking Discount: "))
        r2 = int(input("Refund % 2 days before travel: "))
        r10 = int(input("Refund % 10 days before travel: "))
        r20 = int(input("Refund % 20 or more days before travel: "))
        silver = int(input("Silver User Discount: "))
        gold = int(input("Gold User Discount: "))
        platinum = int(input("Platinum User Discount: "))

        carrier_id = insert_carrier(
            (name, d30, d60, d90, bulk, r2, r10, r20, silver, gold, platinum)
        )

        print(f"Carrier {carrier_id} is inserted successfully")

    except Exception:
        print("Carrier information is not saved. Please check the data and try again")
