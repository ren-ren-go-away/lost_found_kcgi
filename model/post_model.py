from model.database import get_db_connection


def create_post(
    post_type,
    category_id,
    user_name,
    user_student_id,
    user_contact,
    description,
    campus_location,
    building_location,
    floor,
    room_no,
    submission_location,
    date_occurred,
    time_occurred,
    image_path,
):
    """
    Create a new lost/found post.
    Returns the ID of the newly created post.
    """

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Posts (
            post_type,
            category_id,
            user_name,
            user_student_id,
            user_contact,
            description,
            campus_location,
            building_location,
            floor,
            room_no,
            submission_location,
            date_occurred,
            time_occurred,
            image_path
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        post_type,
        category_id,
        user_name,
        user_student_id,
        user_contact,
        description,
        campus_location,
        building_location,
        floor,
        room_no,
        submission_location,
        date_occurred,
        time_occurred,
        image_path
    ))

    post_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return post_id


def get_total_posts():
    """
    Returns the total number of posts.
    """

    conn = get_db_connection()

    total_posts = conn.execute(
        "SELECT COUNT(*) FROM Posts"
    ).fetchone()[0]

    conn.close()

    return total_posts


def get_all_posts(page=1, per_page=10):
    """
    Returns all posts ordered by newest first.
    """

    offset = (page - 1) * per_page

    conn = get_db_connection()

    posts = conn.execute("""
        SELECT
            p.id,
            pt.post_type,
            c.category_text,
            p.user_name,
            p.user_student_id,
            p.user_contact,
            p.description,
            ca.campus_name,
            b.building_name,
            f.floor_name,
            r.room_name,
            p.submission_location,
            p.date_occurred,
            p.time_occurred,
            p.image_path,
            p.created_at
        FROM Posts p
        JOIN PostType pt
            ON p.post_type = pt.id
        JOIN Category c
            ON p.category_id = c.id
        JOIN Campus ca
            ON p.campus_location = ca.id
        JOIN Building b
            ON p.building_location = b.id
        JOIN Floors f
            ON p.floor = f.id
        JOIN Rooms r
            ON p.room_no = r.id
        ORDER BY p.created_at DESC
        LIMIT ? OFFSET ?
    """, (per_page, offset)).fetchall()

    conn.close()

    return posts


def get_post_by_id(post_id):
    """
    Returns one post by its ID.
    """

    conn = get_db_connection()

    post = conn.execute("""
        SELECT
            p.*,
            pt.post_type,
            c.category_text,
            ca.campus_name,
            b.building_name,
            f.floor_name,
            r.room_name
        FROM Posts p
        JOIN PostType pt
            ON p.post_type = pt.id
        JOIN Category c
            ON p.category_id = c.id
        JOIN Campus ca
            ON p.campus_location = ca.id
        JOIN Building b
            ON p.building_location = b.id
        JOIN Floors f
            ON p.floor = f.id
        JOIN Rooms r
            ON p.room_no = r.id
        WHERE p.id = ?
    """, (post_id,)).fetchone()

    conn.close()

    return post


def search_by_filter(
    category=None,
    post_type=None,
    campus=None,
    building=None,
    floor=None,
    room=None,
    page=1,
    per_page=10
):
    """
    Returns filtered posts with pagination.
    """

    conn = get_db_connection()

    offset = (page - 1) * per_page

    query = """
        SELECT
            p.id,
            pt.post_type,
            c.category_text,
            p.user_name,
            p.user_student_id,
            p.user_contact,
            p.description,
            ca.campus_name,
            b.building_name,
            f.floor_name,
            r.room_name,
            p.submission_location,
            p.date_occurred,
            p.time_occurred,
            p.image_path,
            p.created_at
        FROM Posts p
        JOIN PostType pt
            ON p.post_type = pt.id
        JOIN Category c
            ON p.category_id = c.id
        JOIN Campus ca
            ON p.campus_location = ca.id
        JOIN Building b
            ON p.building_location = b.id
        JOIN Floors f
            ON p.floor = f.id
        JOIN Rooms r
            ON p.room_no = r.id
        WHERE 1=1
    """

    params = []

    if category:
        query += " AND p.category_id = ?"
        params.append(category)

    if post_type:
        query += " AND p.post_type = ?"
        params.append(post_type)

    if campus:
        query += " AND p.campus_location = ?"
        params.append(campus)

    if building:
        query += " AND p.building_location = ?"
        params.append(building)

    if floor:
        query += " AND p.floor = ?"
        params.append(floor)

    if room:
        query += " AND p.room_no = ?"
        params.append(room)

    query += " ORDER BY p.created_at DESC LIMIT ? OFFSET ?"

    params.extend([per_page, offset])

    posts = conn.execute(query, params).fetchall()

    conn.close()

    return posts


def get_filtered_post_count(
    category=None,
    post_type=None,
    campus=None,
    building=None,
    floor=None,
    room=None
):
    """
    Returns the number of posts matching the selected filters.
    """

    conn = get_db_connection()

    query = """
        SELECT COUNT(*)
        FROM Posts
        WHERE 1=1
    """

    params = []

    if category:
        query += " AND category_id = ?"
        params.append(category)

    if post_type:
        query += " AND post_type = ?"
        params.append(post_type)

    if campus:
        query += " AND campus_location = ?"
        params.append(campus)

    if building:
        query += " AND building_location = ?"
        params.append(building)

    if floor:
        query += " AND floor = ?"
        params.append(floor)

    if room:
        query += " AND room_no = ?"
        params.append(room)

    total_posts = conn.execute(query, params).fetchone()[0]

    conn.close()

    return total_posts


def get_dropdown_data():
    """
    Returns all dropdown values required by the UI.
    """

    conn = get_db_connection()

    data = {
        "post_types": conn.execute("SELECT * FROM PostType").fetchall(),
        "categories": conn.execute("SELECT * FROM Category").fetchall(),
        "campuses": conn.execute("SELECT * FROM Campus").fetchall(),
        "buildings": conn.execute("SELECT * FROM Building").fetchall(),
        "floors": conn.execute("SELECT * FROM Floors").fetchall(),
        "rooms": conn.execute("SELECT * FROM Rooms").fetchall(),
    }

    conn.close()

    return data