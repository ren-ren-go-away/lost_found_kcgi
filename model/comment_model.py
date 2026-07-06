from model.database import get_db_connection


def create_comment(post_id, user_name, user_student_id, user_contact, message):
    """
    Insert a new comment into database.
    """

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Comments (
            post_id,
            user_name,
            user_student_id,
            user_contact,
            message,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, datetime('now'))
    """, (
        post_id,
        user_name,
        user_student_id,
        user_contact,
        message
    ))

    conn.commit()
    conn.close()


def get_comments_by_post(post_id):
    """
    Get all comments for a post.
    """

    conn = get_db_connection()

    comments = conn.execute("""
        SELECT *
        FROM Comments
        WHERE post_id = ?
        ORDER BY created_at DESC
    """, (post_id,)).fetchall()

    conn.close()

    return comments