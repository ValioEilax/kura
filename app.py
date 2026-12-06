import sqlite3
import re
import math
from flask import Flask
from flask import redirect, render_template, request, session, flash, abort
import secrets
import config
import courses
import reviews
import users

app = Flask(__name__)
app.secret_key = config.secret_key

def require_login():
    if "user_id" not in session:
        abort(403)
        
def check_csrf():
    if "csrf_token" not in request.form:
        abort(403)
    if request.form["csrf_token"] != session["csrf_token"]:
        abort(403)

PER_PAGE_COURSES = 5
PER_PAGE_REVIEWS = 5

@app.route("/")
def index_root():
    return redirect("/c/1/r/1")

@app.route("/c/<int:c_page>/r/<int:r_page>")
def index(c_page=1, r_page=1):

    c_page = max(1, c_page)
    r_page = max(1, r_page)

    total_courses = courses.count_courses()
    total_reviews = reviews.count_reviews()

    c_pages = max(1, math.ceil(total_courses / PER_PAGE_COURSES)) if total_courses else 1
    r_pages = max(1, math.ceil(total_reviews / PER_PAGE_REVIEWS)) if total_reviews else 1

    # Redirect out-of-range to nearest valid
    if c_page > c_pages:
        return redirect(f"/c/{c_pages}/r/{r_page}")
    if r_page > r_pages:
        return redirect(f"/c/{c_page}/r/{r_pages}")


    c_offset = (c_page - 1) * PER_PAGE_COURSES
    r_offset = (r_page - 1) * PER_PAGE_REVIEWS

    # Fetch
    page_courses = courses.get_courses_paginated(PER_PAGE_COURSES, c_offset)
    page_reviews = reviews.get_reviews_paginated(PER_PAGE_REVIEWS, r_offset)

    return render_template(
        "index.html",
        courses=page_courses,
        reviews=page_reviews,
        c_page=c_page, c_pages=c_pages,
        r_page=r_page, r_pages=r_pages
    )


@app.route("/user/<int:user_id>")
def show_user(user_id):
    user = users.get_user(user_id)
    if not user:
        abort(404)
    user_courses = users.get_courses(user_id)
    user_reviews = users.get_reviews(user_id)
    return render_template("show_user.html", user=user, courses=user_courses, reviews=user_reviews)

@app.route("/find_course")
def find_course():
    query = request.args.get("query")
    if query:
        results = courses.find_courses(query)
    else:
        query = ""
        results = []
    return render_template("find_course.html", query=query, results=results)

@app.route("/course/<int:course_id>")
def show_course(course_id):
    course = courses.get_course(course_id)
    review = courses.get_review(course_id)

    if not course:
        abort(404)
    classes = courses.get_classes(course_id)
    return render_template("show_course.html", course=course, classes=classes, review=review)

@app.route("/new_course")
def new_course():
    require_login()

    classes = courses.get_all_classes()
    return render_template("new_course.html", classes=classes)


@app.route("/create_course", methods=["POST"])
def create_course():
    require_login()
    check_csrf()

    name = request.form["name"].strip()
    if not name:
        flash("VIRHE: Kurssin nimi ei voi olla tyhjä.")
        return redirect("/new_course")
    if len(name) > 50:
        abort(403)
        
    code = request.form["code"].strip()
    if not code: 
        flash("VIRHE: Kurssin koodi ei voi olla tyhjä.")
        return redirect("/new_course")
    if len(code) > 20:
        abort(403)
        
    try:
        course_credits = int(request.form["credits"])
        grade = int(request.form["grade"])
    except ValueError:
        abort(403)

    if course_credits < 0 or course_credits > 30 or grade < 0 or grade > 5:
        abort(403)

    all_classes = courses.get_all_classes()
    classes = []
    for entry in request.form.getlist("classes"):
        if entry:
            if ":" not in entry:
                abort(403)
            class_title, class_value = entry.split(":", 1)
            if class_title not in all_classes:
                abort(403)
            if class_value not in all_classes[class_title]:
                abort(403)
            classes.append((class_title, class_value))

    user_id = session["user_id"]

    courses.add_course(name, code, grade, course_credits, user_id, classes)

    return redirect("/")


@app.route("/update_course", methods=["POST"])
def update_course():
    require_login()
    check_csrf()

    course_id = request.form["course_id"]
    course = courses.get_course(course_id)
    if not course:
        abort(404)
    if course["user_id"] != session["user_id"]:
        abort(403)

    name = request.form["name"].strip()
    if not name: 
        flash("VIRHE: Kurssin nimi ei voi olla tyhjä.")
        return redirect("/edit_course/" + str(course_id))
    if len(name) > 50:
        abort(403)
        
    code = request.form["code"].strip()
    if not code:
        flash("VIRHE: Kurssin koodi ei voi olla tyhjä.")
        return redirect("/edit_course/" + str(course_id))
    if len(code) > 20:
        abort(403)
        
    try:
        course_credits = int(request.form["credits"])
        grade = int(request.form["grade"])
    except ValueError:
        abort(403)

    if course_credits < 0 or course_credits > 30 or grade < 0 or grade > 5:
        abort(403)

    all_classes = courses.get_all_classes()
    classes = []
    for entry in request.form.getlist("classes"):
        if entry:
            if ":" not in entry:
                abort(403)
            class_title, class_value = entry.split(":", 1)
            if class_title not in all_classes:
                abort(403)
            if class_value not in all_classes[class_title]:
                abort(403)
            classes.append((class_title, class_value))

    courses.update_course(course_id, name, code, grade, course_credits, classes)

    return redirect("/course/" + str(course_id))


@app.route("/edit_course/<int:course_id>")
def edit_course(course_id):
    require_login()

    course = courses.get_course(course_id)
    if not course:
        abort(404)
    if course["user_id"] != session["user_id"]:
        abort(403)

    all_classes = courses.get_all_classes()
    classes = {}
    for my_class in all_classes:
        classes[my_class] = ""
    for entry in courses.get_classes(course_id):
        classes[entry["title"]] = entry["value"]

    return render_template("edit_course.html",
                           course=course,
                           classes=classes,
                           all_classes=all_classes)


@app.route("/remove_course/<int:course_id>", methods=["GET", "POST"])
def remove_course(course_id):
    require_login()

    course = courses.get_course(course_id)
    if not course:
        abort(404)
    if course["user_id"] != session["user_id"]:
        abort(403)

    if request.method == "GET":
        return render_template("remove_course.html", course=course)

    if request.method == "POST":
        check_csrf()
        if "remove" in request.form:
            courses.remove_course(course_id)
            return redirect("/")
        else:
            return redirect("/course/" + str(course_id))


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/create", methods=["POST"])
def create():
    username = request.form["username"].strip()
    password1 = request.form["password1"]
    password2 = request.form["password2"]
    
    if not username:
        flash("VIRHE: Käyttäjätunnus ei voi olla tyhjä.")
        return render_template("register.html", username=username)
        
    if not re.match("^[a-zA-Z0-9_]+$", username):
        flash("VIRHE: Tunnus voi sisältää vain kirjaimia, numeroita ja alaviivoja.")
        return render_template("register.html", username=username)

    if len(username) > 30:
        flash("VIRHE: Käyttäjätunnuksen maksimipituus on 30")
        return render_template("register.html", username=username)

    if not password1:
        flash("VIRHE: Syötä salasana.")
        return render_template("register.html", username=username)

    if password1 != password2:
        flash("VIRHE: salasanat eivät täsmää")
        return render_template("register.html", username=username)

    try:
        users.create_user(username, password1)
    except sqlite3.IntegrityError:
        flash("VIRHE: Valitsemasi tunnus on jo varattu")
        return render_template("register.html", username=username)

    flash("Tunnus luotu onnistuneesti! Voit nyt kirjautua sisään.")
    return redirect("/login")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user_id = users.check_login(username, password)
        if user_id:
            session["user_id"] = user_id
            session["username"] = username
            session["csrf_token"] = secrets.token_hex(16)
            return redirect("/")
        else:
            flash("VIRHE: väärä tunnus tai salasana")
            return render_template("login.html", username=username)


@app.route("/course/<int:course_id>/new_review")
def new_review(course_id):
    require_login()
    
    course = courses.get_course(course_id)
    if not course: 
        abort(404)
    if course["user_id"] != session["user_id"]: 
        abort(403)
    
    return render_template("new_review.html", course=course)

@app.route("/course/<int:course_id>/create_review", methods=["POST"])
def create_review(course_id):
    require_login()
    check_csrf()

    user_id = session["user_id"]

    course = courses.get_course(course_id)
    if not course: 
        abort(404)
    if course["user_id"] != user_id: 
        abort(403)
        
    try:
        difficulty = int(request.form["difficulty"])
        workload = int(request.form["workload"])
        rating = int(request.form["rating"])
    except ValueError:
        abort(403)

    if difficulty < 1 or difficulty > 5 or workload < 1 or workload > 112 or rating < 0 or rating > 5:
        abort(403)

    feedback = request.form["feedback"].strip()
    if not feedback:
        flash("VIRHE: Palaute ei voi olla tyhjä.")
        return redirect("/course/" + str(course_id) + "/new_review")
    if len(feedback) > 1000:
        abort(403)

    if reviews.user_has_reviewed(course_id, user_id):
        flash("Olet jo jättänyt palautteen tälle kurssille.", "error")
        return redirect("/course/" + str(course_id))

    reviews.add_review(course_id, user_id, difficulty, workload, rating, feedback)

    flash("Arvostelu lisätty onnistuneesti!", "success")
    return redirect("/")


@app.route("/course/<int:course_id>/show_review")
def show_review(course_id):
    review = reviews.get_review(course_id)
    if not review:
        abort(404)

    comments = reviews.get_comments(review["id"])

    return render_template("show_review.html", review=review, comments=comments)


@app.route("/remove_review/<int:review_id>", methods=["GET", "POST"])
def remove_review(review_id):
    require_login()
    
    review = reviews.get_review_by_id(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)

    if request.method == "GET":
        return render_template("remove_review.html", review=review)

    if request.method == "POST":
        check_csrf()
        if "remove" in request.form:
            reviews.remove_review(review_id)
            flash("Kurssin arvostelu poistettu onnistuneesti!", "success")

    if request.form.get("back"):
        return redirect(f"/course/{review['course_id']}/show_review")

    return redirect(f"/course/{review['course_id']}")


@app.route("/edit_review/<int:review_id>")
def edit_review(review_id):
    require_login()

    review = reviews.get_review_by_id(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)
    return render_template("edit_review.html", review=review)


@app.route("/update_review", methods=["POST"])
def update_review():
    require_login()
    check_csrf()

    review_id = request.form["review_id"]
    review = reviews.get_review_by_id(review_id)
    if not review:
        abort(404)
    if review["user_id"] != session["user_id"]:
        abort(403)

    try:
        difficulty = int(request.form["difficulty"])
        workload = int(request.form["workload"])
        rating = int(request.form["rating"])
    except ValueError:
        abort(403)

    if difficulty < 1 or difficulty > 5 or workload < 1 or workload > 112 or rating < 0 or rating > 5:
        abort(403)

    feedback = request.form["feedback"].strip()
    if not feedback:
        flash("VIRHE: Palaute ei voi olla tyhjä.")
        return redirect("/edit_review/" + str(review_id))
    if len(feedback) > 1000:
        abort(403)

    reviews.update_review(review_id, difficulty, workload, rating, feedback)

    flash("Kurssin arvostelua muokattu onnistuneesti!", "success")
    return redirect("/course/" + str(review["course_id"]) + "/show_review")


@app.route("/review/<int:review_id>/comment", methods=["POST"])
def add_comment(review_id):
    require_login()
    check_csrf()
    
    review = reviews.get_review_by_id(review_id)
    if not review: 
        abort(404)

    content = request.form["content"].strip()

    if not content:
        flash("Kommentti ei voi olla tyhjä")
    elif len(content) > 500:
        flash("Kommentti on liian pitkä (max 500 merkkiä)")
    else:
        reviews.add_comment(review_id, session["user_id"], content)
        flash("Kommentti lisätty!")

    return redirect("/course/" + str(review["course_id"]) + "/show_review")


@app.route("/comment/<int:comment_id>/delete", methods=["POST"])
def delete_comment(comment_id):
    require_login()
    check_csrf()

    comment = reviews.get_comment_by_id(comment_id)

    if not comment:
        abort(404)

    if comment["user_id"] != session["user_id"]:
        abort(403)

    review = reviews.get_review_by_id(comment["review_id"])

    reviews.remove_comment(comment_id, session["user_id"])
    flash("Kommentti poistettu.")

    return redirect("/course/" + str(review["course_id"]) + "/show_review")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
