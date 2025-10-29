import sqlite3
import py2neo
from py2neo import Graph, Node

def model_user_relationships(conn, graph):
    all_relationships_select_query = "SELECT * FROM Friends;"
    cursor = conn.cursor()
    cursor.execute(all_relationships_select_query)

    all_relationships = cursor.fetchall()

    conn.commit()

    for relationship in all_relationships:
        user_id_1, user_id_2 = relationship

        select_query_1 = f"SELECT username FROM Users WHERE user_id = {user_id_1}"
        cursor.execute(select_query_1)
        first_user = cursor.fetchall()[0]
        print(first_user)
        
        select_query_2 = f"SELECT username FROM Users WHERE user_id = {user_id_2}"
        cursor.execute(select_query_2)
        second_user = cursor.fetchall()[0]
        print(second_user[0])

        

        friendship_cypher_query = f"""
        MATCH (a:User{{user_id: {user_id_1}}}), (b:User {{user_id: {user_id_2}}}) CREATE (a)-[:FRIENDS_WITH]->(b), (b)-[:FRIENDS_WITH]->(a);"""
        
        graph.run(friendship_cypher_query)

        print(f"Friendship between user id: {select_query_1} and {select_query_2} created")
    
    return {"Message" : "Relationships modelled"}

