import sqlite3
from py2neo import Graph, Node, Relationship

from sql_queries.lifespan_queries import CREATE_USERS_QUERY, CREATE_FRIENDS_QUERY, POPULATE_USERS_LIST, POPULATE_FRIENDS_LIST, DROP_USERS_TABLE, DROP_FRIENDS_TABLE

NEO4J_HOST = "bolt://localhost:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Giulio02@"



def initiate_services_db(conn):
    try:
        conn = sqlite3.connect(":memory:", check_same_thread=False)
        cursor = conn.cursor()

    except Exception as connection_error:
        print(f"There was a problem connecting to the database: {connection_error}")
        raise Exception

    try:
        cursor.execute(DROP_USERS_TABLE)
        conn.commit()
        cursor.execute(CREATE_USERS_QUERY)
        conn.commit()

    except Exception as table_creation_eror:
        print(f"Error creating table Users: {table_creation_eror}")
        raise Exception
    
    try:
        cursor.execute(DROP_FRIENDS_TABLE)
        conn.commit()
        cursor.execute(CREATE_FRIENDS_QUERY)
        print("Friends table created")
        conn.commit()
    except Exception as table_creation_eror:
        print(f"Error creating table Friends: {table_creation_eror}")
        raise Exception

    try:

        for query in POPULATE_USERS_LIST:
            cursor.execute(query)
        print("Users table populated")
    
    except Exception as table_population_error:
        print(f"Error populating Users table: {str(table_population_error)}")
        raise Exception
    
    try:
        for query in POPULATE_FRIENDS_LIST:
            cursor.execute(query)
        print("Friends table populated")
    
    except Exception as table_population_error:
        print(f"Error populating Friends table: {str(table_population_error)}")
        raise Exception

    print("Connection to database opened")

    return conn



def initiate_neo4j_graph(graph):
    try:
        graph = Graph(NEO4J_HOST, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))
        return graph
    except Exception as Neo4j_exception:
        print(f"An error happened when connecting to the Neo4j: {str(Neo4j_exception)}")

