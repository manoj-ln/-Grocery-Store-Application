import mysql.connector
from mysql.connector import Error


def get_sql_connection():
    try:
        return mysql.connector.connect(
            user='root',
            password='manu@1343',
            host='127.0.0.1',
            database='gst_mgt'
        )
    except Error as exc:
        raise RuntimeError(f"Could not connect to MySQL: {exc}") from exc