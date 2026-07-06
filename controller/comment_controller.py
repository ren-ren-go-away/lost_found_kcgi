from flask import request, render_template, redirect, url_for
from model.comment_model import create_comment
from model.post_model import get_post_by_id

def show_comment_page(post_id):
    post = get_post_by_id(post_id)

    return render_template(
        "comment.html",
        post=post
    )

def add_comment(post_id):
    """
    Handle comment submission.
    """
    print("FORM DATA:", request.form)
    if request.method == "POST":

        create_comment(
            post_id,
            request.form.get("user_name"),
            request.form.get("user_student_id"),
            request.form.get("user_contact"),
            request.form.get("comment"),
        )

        return redirect(url_for("post_detail_route", post_id=post_id))