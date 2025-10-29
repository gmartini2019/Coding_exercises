import sqlite3
from py2neo import Graph, Node


def migrate_database(conn, graph):

    select_all_query = "SELECT * FROM Users;"
    cursor = conn.cursor()
    cursor.execute(select_all_query)
    all_users = cursor.fetchall()
    conn.commit()

    for user in all_users:
        user_id, email, username, created_at = user

        user_node = Node("User",
        user_id = user_id,
        email = email,
        username = username,
        created_at = created_at
        )
        graph.create(user_node)
        
    return {"message" : "Migrated the user database to neo4j"}


    

