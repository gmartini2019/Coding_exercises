CREATE_USERS_QUERY = """
        CREATE TABLE Users(
            user_id INTEGER primary key,
            username VARCHAR(100),
            creation_date DATE,
            level VARCHAR(100)
        );
"""

CREATE_FRIENDS_QUERY = """
CREATE TABLE Friends(
    user_id_1 INT,
    user_id_2 INT,
    FOREIGN KEY (user_id_1) REFERENCES Users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id_2) REFERENCES Users(user_id) ON DELETE CASCADE,
    PRIMARY KEY (user_id_1, user_id_2)
);
"""

POPULATE_USERS_LIST = [
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (1, 'Alice', 'alice@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (2, 'Bob', 'bob@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (3, 'Charlie', 'charlie@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (4, 'David', 'david@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (5, 'Eve', 'eve@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (6, 'Frank', 'frank@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (7, 'Grace', 'grace@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (8, 'Hank', 'hank@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (9, 'Ivy', 'ivy@example.com', NOW());",
    "INSERT INTO Users (user_id, username, email, created_at) VALUES (10, 'Jack', 'jack@example.com', NOW());",
]

POPULATE_FRIENDS_LIST = [
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (1, 2);",
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (1, 3);",
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (1, 4);",
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (2, 3);",
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (2, 5);", 
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (3, 6);", 
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (4, 5);", 
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (4, 6);", 
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (4, 7);",
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (5, 7);", 
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (5, 8);",
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (6, 9);", 
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (7, 9);",
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (8, 10);",
    "INSERT INTO Friends (user_id_1, user_id_2) VALUES (9, 10);", 
]