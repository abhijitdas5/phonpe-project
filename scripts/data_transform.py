from database.db_connection import connect_db

def insert_data(df):
    conn = connect_db()
    cursor = conn.cursor()

    for index, row in df.iterrows():
        sql = """
        INSERT INTO transactions(type, amount, count)
        VALUES(%s, %s, %s)
        """

        values = (
            row["type"],
            row["amount"],
            row["count"]
        )

        cursor.execute(sql, values)

    conn.commit()
    cursor.close()
    conn.close()

    print("Data inserted successfully")