from werkzeug.security import generate_password_hash, check_password_hash
import db


def get_user(user_id):
    sql = "SELECT id, username FROM users WHERE id = ?"

    result = db.query(sql, [user_id])
    return result[0] if result else None


def get_courses(user_id):
    sql = """
    SELECT id, name, code, credits, grade,
           SUM(credits) OVER() as total_credits, 
           /* Weighted average calculated across all rows */
          COALESCE(SUM(grade * credits) OVER() * 1.0 / NULLIF(SUM(credits) OVER(), 0), 0) AS grade_avg
    FROM courses 
    WHERE user_id = ?"""
    return db.query(sql, [user_id])

def get_reviews(user_id):
    sql = """
    SELECT r.id, r.course_id, r.user_id, r.rating, c.name
    FROM reviews r
    JOIN courses c ON c.id = r.course_id  
    WHERE r.user_id = ?
    """
    return db.query(sql, [user_id])


def create_user(username, password1):
    password_hash = generate_password_hash(password1)

    sql = "INSERT INTO users (username, password_hash) VALUES (?, ?)"
    db.execute(sql, [username, password_hash])


def check_login(username, password):
    sql = "SELECT id, password_hash FROM users WHERE username = ?"
    result = db.query(sql, [username])
    if not result:
        return None

    user_id = result[0]["id"]
    password_hash = result[0]["password_hash"]
    if check_password_hash(password_hash, password):
        return user_id
    else:
        return None
