from flask import request, render_template, redirect, url_for
from werkzeug.utils import secure_filename
import os

from model.post_model import (
    create_post,
    get_all_posts,
    get_post_by_id,
    search_by_filter,
    get_dropdown_data,
    get_total_posts,
    get_filtered_post_count
)

from model.comment_model import get_comments_by_post

UPLOAD_FOLDER = "static/uploads"


def show_home():
    """
    Display all posts or filtered posts with pagination.
    """

    # ----------------------------
    # Get filters
    # ----------------------------
    category = request.args.get("category")
    post_type = request.args.get("post_type")
    campus = request.args.get("campus")
    building = request.args.get("building")
    floor = request.args.get("floor")
    room = request.args.get("room")

    # ----------------------------
    # Pagination params
    # ----------------------------
    page = request.args.get("page", 1, type=int)
    per_page = 10

    dropdowns = get_dropdown_data()

    # ----------------------------
    # Decide query type
    # ----------------------------
    filters_applied = any([
        category, post_type, campus,
        building, floor, room
    ])

    if not filters_applied:
        posts = get_all_posts(page, per_page)
        total_posts = get_total_posts()
    else:
        posts = search_by_filter(
            category,
            post_type,
            campus,
            building,
            floor,
            room,
            page,
            per_page
        )

        total_posts = get_filtered_post_count(
            category,
            post_type,
            campus,
            building,
            floor,
            room
        )

    # ----------------------------
    # Pagination math
    # ----------------------------
    total_pages = (total_posts + per_page - 1) // per_page

    # ----------------------------
    # Render
    # ----------------------------
    return render_template(
        "index.html",
        posts=posts,
        dropdowns=dropdowns,
        current_page=page,
        total_pages=total_pages
    )


def create_new_post():
    """
    Display Create Post form or save a new post.
    """

    dropdowns = get_dropdown_data()

    if request.method == "GET":
        return render_template(
            "create_post.html",
            dropdowns=dropdowns
        )

    image = request.files.get("image")
    image_path = None

    if image and image.filename != "":
        filename = secure_filename(image.filename)
        image_path = os.path.join("uploads", filename)
        image.save(os.path.join(UPLOAD_FOLDER, filename))

    post_id = create_post(
        request.form["post_type"],
        request.form["category"],
        request.form["user_name"],
        request.form["student_id"],
        request.form["contact"],
        request.form["description"],
        request.form["campus"],
        request.form["building"],
        request.form["floor"],
        request.form["room"],
        request.form["submission_location"],
        request.form["date_occurred"],
        request.form["time_occurred"],
        image_path
    )

    return redirect(url_for("post_detail_route", post_id=post_id))


def view_post(post_id):
    """
    Display a single post with its comments.
    """

    post = get_post_by_id(post_id)
    comments = get_comments_by_post(post_id)

    return render_template(
        "post_detail.html",
        post=post,
        comments=comments
    )