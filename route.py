import sys
from flask import Flask, render_template, request, flash, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
from models import User, HotelBooking

def register_routes(app, db):

    @app.route('/')
    def home_page():
        return render_template("index.html", logged_in=session.get("logged_in"))

    @app.route('/login', methods=['GET', 'POST'])
    def login_page():
        if session.get("logged_in"):
            return redirect(url_for("home_page"))

        if request.method == "POST":
            login_email = request.form["email"]
            login_password = request.form["password"]

            user = User.query.filter_by(email=login_email).first()
            if user and check_password_hash(user.password, login_password):
                session["logged_in"] = True
                session["userID"] = user.userID
                return redirect(url_for("home_page"))
            else:
                flash("Incorrect email or password")
                return redirect(url_for("login_page"))

        return render_template("login.html")

    @app.route('/logout')
    def logout():
        session.clear()
        flash("Logged out successfully.", "info")
        return redirect(url_for('home_page'))

    @app.route('/register', methods=['GET', 'POST'])
    def register_page():
        if request.method == "POST":
            hashed_password = generate_password_hash(request.form["password"], method="pbkdf2:sha256")
            new_user = User(
                username=request.form["username"],
                password=hashed_password,
                email=request.form["email"],
                dateOfBirth=request.form["dateOfBirth"]
            )

            db.session.add(new_user)
            db.session.commit()

            flash("Account created successfully!", "success")
            return redirect(url_for("home_page"))

        return render_template("register.html")

    @app.route('/tickets', methods=['GET', 'POST'])
    def tickets():
        from models import ZooBooking
        from datetime import datetime

        if not session.get("logged_in"):
            flash("You must log in before booking tickets.", "warning")
            return redirect(url_for("login_page"))

        if request.method == "POST":
            full_name = request.form["fullName"]
            num_adults = int(request.form["numberOfAdults"])
            num_children = int(request.form["numberOfChildren"])
            visit_date = datetime.strptime(request.form["bookingDate"], "%Y-%m-%d")

            new_booking = ZooBooking(
                userID=session["userID"],
                fullName=full_name,
                numberOfAdults=num_adults,
                numberOfChildren=num_children,
                visitDate=visit_date
            )

            db.session.add(new_booking)
            db.session.commit()

            flash("Zoo tickets booked!", "success")
            return render_template("successPage.html")

        return render_template("tickets.html")

    @app.route('/roomBooking', methods=['GET', 'POST'])
    def roomBooking():
        if not session.get("logged_in"):
            flash("You must log in to book a room.", "warning")
            return redirect(url_for("login_page"))

        if request.method == "POST":
            new_booking = HotelBooking(
                userID=session["userID"],
                fullName=request.form["fullName"],
                checkInDate=request.form["checkInDate"],
                checkOutDate=request.form["checkOutDate"],
                roomType=request.form["roomType"],
                numberOfGuests=request.form["numberOfGuests"]
            )

            db.session.add(new_booking)
            db.session.commit()

            flash("Room booked successfully!", "success")
            return render_template("roomSuccessPage.html")

        return render_template("roomBooking.html")

    @app.route('/accounts')
    def accounts():
        if not session.get("logged_in"):
            flash("You must log in to view your account.", "warning")
            return redirect(url_for("login_page"))

        from models import ZooBooking

        user = User.query.filter_by(userID=session["userID"]).first()
        zoo_tickets = ZooBooking.query.filter_by(userID=user.userID).all()
        hotel_bookings = HotelBooking.query.filter_by(userID=user.userID).all()

        return render_template(
            "accounts.html",
            user=user,
            zoo_tickets=zoo_tickets,
            hotel_bookings=hotel_bookings,
        )

    # -----------------------------
    # CANCEL ZOO BOOKING
    # -----------------------------
    @app.route('/cancel_zoo_booking/<int:booking_id>', methods=["POST"])
    def cancel_zoo_booking(booking_id):
        from models import ZooBooking

        if not session.get("logged_in"):
            flash("You must log in first.", "warning")
            return redirect(url_for("login_page"))

        booking = ZooBooking.query.filter_by(zooBookingID=booking_id, userID=session["userID"]).first()

        if not booking:
            flash("Booking not found.", "danger")
            return redirect(url_for("accounts"))

        db.session.delete(booking)
        db.session.commit()

        flash("Zoo booking canceled.", "success")
        return redirect(url_for("accounts"))

    # -----------------------------
    # CANCEL HOTEL BOOKING
    # -----------------------------
    @app.route('/cancel_hotel_booking/<int:booking_id>', methods=["POST"])
    def cancel_hotel_booking(booking_id):

        if not session.get("logged_in"):
            flash("You must log in first.", "warning")
            return redirect(url_for("login_page"))

        booking = HotelBooking.query.filter_by(hotelBookingID=booking_id, userID=session["userID"]).first()

        if not booking:
            flash("Hotel booking not found.", "danger")
            return redirect(url_for("accounts"))

        db.session.delete(booking)
        db.session.commit()

        flash("Hotel booking canceled.", "success")
        return redirect(url_for("accounts"))

    @app.route("/educationalVisits")
    def educationalVisits():
        return render_template("educationalVisits.html")

    @app.route("/animals")
    def animals():
        return render_template("animals.html")