from flask import Flask, render_template
from controller.post_controller import (
    show_home,
    create_new_post,
    view_post
)
from controller.comment_controller import (
    show_comment_page,
    add_comment
)

# ✅ ADD THESE IMPORTS
from model.init_db import init_db
from model.seed_db import seed_database
from model.database import get_db_connection

app = Flask(__name__)

# DATABASE SETUP
def setup_database():
    # 1. ALWAYS create schema first
    init_db()

    # 2. then check safely
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT 1 FROM Rooms LIMIT 1")
        exists = cur.fetchone()
    except Exception:
        exists = None

    conn.close()

    # 3. seed only if empty
    if not exists:
        seed_database()

# Run once at startup
setup_database()


# =========================
# ROUTES
# =========================

# HOME PAGE
@app.route("/", endpoint="show_home")
def home():
    return show_home()

# CREATE POST
@app.route("/create", methods=["GET", "POST"])
def create_post_route():
    return create_new_post()

# VIEW SINGLE POST
@app.route("/posts/<int:post_id>")
def post_detail_route(post_id):
    return view_post(post_id)

# COMMENT PAGE (GET)
@app.route("/posts/<int:post_id>/comment", methods=["GET"])
def show_comment_page_route(post_id):
    return show_comment_page(post_id)

# COMMENT SUBMIT (POST)
@app.route("/posts/<int:post_id>/comment", methods=["POST"])
def add_comment_route(post_id):
    return add_comment(post_id)

# PAGE NOT FOUND 404
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)