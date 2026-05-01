from src.db import get_connection
from src.refresher import refresh_ai_summaries

if __name__ == "__main__":
    conn = get_connection()

    refresh_ai_summaries(conn)

    conn.close()
    print("✅ AI summaries refreshed!")