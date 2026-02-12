from database.connection import get_connection

def insert_carrier(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Carrier (
            CarrierName,
            DiscountPercentageThirtyDaysAdvanceBooking,
            DiscountPercentageSixtyDaysAdvanceBooking,
            DiscountPercentageNinetyDaysAdvanceBooking,
            BulkBookingDiscount,
            RefundPercentageForTicketCancellation2DaysBeforeTravelDate,
            RefundPercentageForTicketCancellation10DaysBeforeTravelDate,
            RefundPercentageForTicketCancellation20OrMoreBeforeTravelDate,
            SilverUserDiscount,
            GoldUserDiscount,
            PlatinumUserDiscount
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    carrier_id = cursor.lastrowid
    conn.close()
    return carrier_id


def get_carrier_by_id(carrier_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Carrier WHERE CarrierID = ?", (carrier_id,))
    carrier = cursor.fetchone()

    conn.close()
    return carrier


def update_carrier(carrier_id, data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Carrier SET
            CarrierName = ?,
            DiscountPercentageThirtyDaysAdvanceBooking = ?,
            DiscountPercentageSixtyDaysAdvanceBooking = ?,
            DiscountPercentageNinetyDaysAdvanceBooking = ?,
            BulkBookingDiscount = ?,
            RefundPercentageForTicketCancellation2DaysBeforeTravelDate = ?,
            RefundPercentageForTicketCancellation10DaysBeforeTravelDate = ?,
            RefundPercentageForTicketCancellation20OrMoreBeforeTravelDate = ?,
            SilverUserDiscount = ?,
            GoldUserDiscount = ?,
            PlatinumUserDiscount = ?
        WHERE CarrierID = ?
    """, (*data, carrier_id))

    conn.commit()
    rows = cursor.rowcount
    conn.close()
    return rows
