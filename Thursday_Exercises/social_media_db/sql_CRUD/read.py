from class_configs.input_classes import SQL_read_user, SQL_read_friend

async def READ_user(conn, sru : SQL_read_user):
    print("IN READ_USER")
    select_query_baseline = "SELECT * FROM Users WHERE "
    conditions = []
    if sru.user_id:
        conditions.append(f"user_id = {sru.user_id}")
    if sru.email:
        conditions.append(f"email = '{sru.email}'")
    if sru.username:
        conditions.append(f"username = '{sru.username}'")
    if sru.created_at:
        conditions.append(f"created_at = '{sru.created_at}'")
    
    filters = " AND ".join(conditions)
    final_select = select_query_baseline + filters + ";"
    print(final_select)
    cursor = conn.cursor()
    cursor.execute(final_select)
    result = cursor.fetchall()
    
    print(result)
    conn.commit()
    return {"data" : str(result)}

async def READ_friend(conn, srf : SQL_read_friend):
    select_query_baseline = f"SELECT user_id_2 FROM Friends WHERE user_id_1 = {srf.user_id};"

    cursor = conn.cursor()
    cursor.execute(select_query_baseline)
    results = cursor.fetchall()

    conn.commit()
    return {"data" : str(results)}
