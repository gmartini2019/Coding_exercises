from class_configs.input_classes import SQL_create_user, SQL_create_friend

async def CREATE_user(conn, csu : SQL_create_user):
    insert_query = f"INSERT INTO Users VALUES ({csu.user_id},' {csu.email}', '{csu.username}', '{csu.created_at}');"
    cursor = conn.cursor()
    cursor.execute(insert_query)
    conn.commit()
    return {"message" : f"{csu.username} added successfully"}

async def CREATE_friend(conn, scf : SQL_create_friend):
    conn = give_out_conn()
    insert_query = f"INSERT INTO Friends VALUES ({scf.user_id_1}, {scf.user_id_2});"
    cursor = conn.cursor()
    user_1 = cursor.execute(f"SELECT username FROM Users WHERE user_id = {scf.user_id_1}")
    conn.commit()
    user_2 = cursor.execute(f"SELECT username FROM Users WHERE user_id = {scf.user_id_2}")
    conn.commit()
    cursor.execute(insert_query)
    conn.commit()
    return {"message" : f"Added friend connection between {user_1} and {user_2}"}
