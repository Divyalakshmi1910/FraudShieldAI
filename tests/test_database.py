from database.connection import get_connection

try:
    connection = get_connection()

    if connection.is_connected():
        print("FraudShield AI database connected successfully!")

    connection.close()

except Exception as error:
    print("Database connection failed:", error)