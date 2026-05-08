from database.db_connection import connect_db
import pandas as pd

def top_transaction_types():
    conn = connect_db()
    query = """
        SELECT type, SUM(amount) AS total_amount
        FROM transactions
        GROUP BY type
        ORDER BY total_amount DESC
        
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return result