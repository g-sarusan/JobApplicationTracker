from database import get_connection

def add_application(company, role, resume_name, resume_family, source, applied_at, url):
    conn = get_connection()
    cur = conn.cursor()
    sql = """
    insert into applications (
        company, 
        role,
        resume_name,
        resume_family,
        source,
        applied_at,
        url
    )
    values (%s, %s, %s, %s, %s, %s, %s)
    on conflict (url)
    where url is not null
    do nothing;
    """

    cur.execute(sql, (
        company,
        role,
        resume_name,
        resume_family,
        source,
        applied_at,
        url
    ))

    conn.commit()
    cur.close()
    conn.close()

    print("Application successfully added")


def update_application_status(application_id, new_status, notes=None):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        update applications
        set current_status = %s
        where application_id = %s;
        """,
        (new_status, application_id))

    cur.execute("""
        insert into status_history (
        application_id,
        status,
        notes
        )
        values (%s, %s, %s);
    """, (application_id, new_status, notes))

    conn.commit()
    cur.close()
    conn.close()

    