from model.database import get_connection


def create_user(
    student_id,
    name,
    email,
    password_hash,
    verification_code,
    verification_expires_at
):
    """
    Creates a new user in the database.
    Returns the newly created user's ID.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO Users (
            student_id,
            name,
            email,
            password_hash,
            is_verified,
            verification_code,
            verification_expires_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            student_id,
            name,
            email,
            password_hash,
            False,
            verification_code,
            verification_expires_at
        )
    )

    conn.commit()

    user_id = cursor.lastrowid

    conn.close()

    return user_id


def get_user_by_email(email):
    """
    Returns a user by email.
    Returns None if no matching user exists.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM Users
        WHERE email = ?
        AND is_deleted = FALSE
        """,
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    return user


def get_user_by_student_id(student_id):
    """
    Returns a user by student ID.
    Returns None if no matching user exists.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM Users
        WHERE student_id = ?
        AND is_deleted = FALSE
        """,
        (student_id,)
    )

    user = cursor.fetchone()

    conn.close()

    return user


def get_user_by_id(user_id):
    """
    Returns a user by ID.
    Returns None if no matching user exists.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM Users
        WHERE id = ?
        AND is_deleted = FALSE
        """,
        (user_id,)
    )

    user = cursor.fetchone()

    conn.close()

    return user


def verify_user(user_id):
    """
    Marks a user as verified and clears the OTP fields.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE Users
        SET
            is_verified = TRUE,
            verification_code = NULL,
            verification_expires_at = NULL
        WHERE id = ?
        """,
        (user_id,)
    )

    conn.commit()
    conn.close()


def update_verification_code(
    user_id,
    verification_code,
    verification_expires_at
):
    """
    Updates the OTP and its expiry time.
    Useful for a future 'Resend OTP' feature.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE Users
        SET
            verification_code = ?,
            verification_expires_at = ?
        WHERE id = ?
        """,
        (
            verification_code,
            verification_expires_at,
            user_id
        )
    )

    conn.commit()
    conn.close()


def delete_user_by_id(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM Users
        WHERE id = ?
        """,
        (user_id,)
    )

    conn.commit()
    conn.close()