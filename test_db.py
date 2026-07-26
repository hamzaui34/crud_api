import psycopg2

conn = psycopg2.connect(
    host="127.0.0.1",
    port=5432,
    database="task_manager",
    user="postgres",
    password="postgres123"
)

print("Connected successfully!")

conn.close()