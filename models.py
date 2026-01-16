from app import db

class User(db.Model):
    __tablename__ = "user"

    userID = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(45), nullable=False)
    password = db.Column(db.String(255), nullable=False)   # matches VARCHAR(45)
    email = db.Column(db.String(100), nullable=False)     # matches VARCHAR(100)
    dateOfBirth = db.Column(db.Date, nullable=False)

    def __repr__(self):
        return f"User:{self.username}"

    def __init__(self, username, password, email, dateOfBirth):
        self.username = username
        self.password = password
        self.email = email
        self.dateOfBirth = dateOfBirth


class HotelBooking(db.Model):
    __tablename__ = 'hotel_booking'

    hotelBookingID = db.Column(db.Integer, primary_key=True)  # matches DB
    userID = db.Column(db.Integer, db.ForeignKey('user.userID'))
    fullName = db.Column(db.String(100))
    checkInDate = db.Column(db.Date)
    checkOutDate = db.Column(db.Date)
    roomType = db.Column(db.String(50))
    numberOfGuests = db.Column(db.Integer)


class ZooBooking(db.Model):
    __tablename__ = "zoo_booking"

    zooBookingID = db.Column(db.Integer, primary_key=True)
    userID = db.Column(db.Integer, db.ForeignKey("user.userID"), nullable=False)
    numberOfAdults = db.Column(db.Integer, nullable=False)
    numberOfChildren = db.Column(db.Integer, nullable=False)
    visitDate = db.Column(db.DateTime, nullable=False)
    fullName = db.Column(db.String(45), nullable=False)

    def __repr__(self):
        return f"<ZooBooking {self.zooBookingID}>"

    def __init__(self, userID, numberOfAdults, numberOfChildren, visitDate, fullName):
        self.userID = userID
        self.numberOfAdults = numberOfAdults
        self.numberOfChildren = numberOfChildren
        self.visitDate = visitDate
        self.fullName = fullName

class BookingDetails(db.Model):
    __tablename__ = "booking_details"

    id = db.Column(db.Integer, primary_key=True)
    hotelBookingID = db.Column(db.Integer, db.ForeignKey("hotel_booking.hotelBooking_ID"), nullable=False)
    zooBookingID = db.Column(db.Integer, db.ForeignKey("zoo_booking.zooBookingID"), nullable=False)
    bookingDate = db.Column(db.Date, nullable=False)

    def __repr__(self):
        return f"Booking Date:{self.bookingDate}"

    def __init__(self, hotelBookingID, zooBookingID, bookingDate):
        self.hotelBookingID = hotelBookingID
        self.zooBookingID = zooBookingID
        self.bookingDate = bookingDate
