from flask import render_template, request, redirect, url_for
from models.model import Student
from models import db
from sqlalchemy import or_

# Home Page
def home():
    return render_template("home.html")


# Students List Page
def index():
    # Pagination & search parameters
    page = int(request.args.get("page", 1))
    size = int(request.args.get("size", 5))
    search = request.args.get("search", "")

    # Base query
    query = Student.query

    # Search filter
    if search:
        query = query.filter(
            or_(
                Student.name.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%"),
                Student.phone.like(f"%{search}%"),
                Student.room_no.like(f"%{search}%"),
                Student.fees.like(f"%{search}%")
            )
        )

    # Total number of records (all matching search)
    total_records = query.count()

    # Offset calculation
    offset = (page - 1) * size

    # Fetch paginated results
    students = query.limit(size).offset(offset).all()

    return render_template(
        "students.html",
        students=students,
        page=page,
        size=size,
        total_records=total_records,
        search=search
    )


# Add Student
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        room_no = request.form["room_no"]
        fees = request.form["fees"]

        new_student = Student(
            name=name,
            email=email,
            phone=phone,
            room_no=room_no,
            fees=fees
        )

        db.session.add(new_student)
        db.session.commit()

        return redirect(url_for("students"))

    return render_template("add.html")


# Edit Student
def edit_student(id):
    student = Student.query.get_or_404(id)

    if request.method == "POST":
        student.name = request.form["name"]
        student.email = request.form["email"]
        student.phone = request.form["phone"]
        student.room_no = request.form["room_no"]
        student.fees = request.form["fees"]

        db.session.commit()
        return redirect(url_for("students"))

    return render_template("edit.html", student=student)


# Delete Student
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()

    return redirect(url_for("students"))