CREATE TABLE IF NOT EXISTS Carrier (
    CarrierID INTEGER PRIMARY KEY AUTOINCREMENT,
    CarrierName TEXT NOT NULL,
    DiscountPercentageThirtyDaysAdvanceBooking INTEGER,
    DiscountPercentageSixtyDaysAdvanceBooking INTEGER,
    DiscountPercentageNinetyDaysAdvanceBooking INTEGER,
    BulkBookingDiscount INTEGER,
    RefundPercentageForTicketCancellation2DaysBeforeTravelDate INTEGER,
    RefundPercentageForTicketCancellation10DaysBeforeTravelDate INTEGER,
    RefundPercentageForTicketCancellation20OrMoreBeforeTravelDate INTEGER,
    SilverUserDiscount INTEGER,
    GoldUserDiscount INTEGER,
    PlatinumUserDiscount INTEGER
);
