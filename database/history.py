import json
from database.connection import get_connection


def save_analysis(result):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO analysis_history
        (module, prediction, risk_level, risk_score, indicators, explanation)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            result.get("module"),
            result.get("prediction"),
            result.get("risk_level"),
            result.get("risk_score"),
            json.dumps(result.get("indicators", [])),
            result.get("explanation")
        )

        cursor.execute(query, values)

        connection.commit()

        return cursor.lastrowid

    finally:

        cursor.close()
        connection.close()


def get_all_analyses():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute("""
            SELECT * FROM analysis_history
            ORDER BY created_at DESC
        """)

        return cursor.fetchall()

    finally:

        cursor.close()
        connection.close()


def get_analysis_by_id(analysis_id):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            "SELECT * FROM analysis_history WHERE id = %s",
            (analysis_id,)
        )

        return cursor.fetchone()

    finally:

        cursor.close()
        connection.close()


def get_latest_analyses():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute("""
            SELECT * FROM analysis_history
            ORDER BY created_at DESC
            LIMIT 5
        """)

        return cursor.fetchall()

    finally:

        cursor.close()
        connection.close()