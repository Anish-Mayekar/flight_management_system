from carrier.carrier_service import get_carrier_by_id, update_carrier

def edit_carrier():
    try:
        carrier_id = int(input("Enter Carrier ID to edit: "))
        carrier = get_carrier_by_id(carrier_id)

        if carrier is None:
            print("Either the data is incorrect or no carrier information is available for the given carrier id")
            return

        print("Current Details:", carrier)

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

        rows = update_carrier(
            carrier_id,
            (name, d30, d60, d90, bulk, r2, r10, r20, silver, gold, platinum)
        )

        if rows > 0:
            print("Carrier details are updated successfully")
        else:
            print("Either the data is incorrect or no carrier information is available for the given carrier id")

    except Exception:
        print("Either the data is incorrect or no carrier information is available for the given carrier id")
