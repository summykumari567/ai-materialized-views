from src.checksum import get_table_hash
from src.summarizer import llm_summarize

TABLES = ["sales", "reviews", "tickets"]

def refresh_ai_summaries(conn):
    with conn.cursor() as cur:
        for table in TABLES:

            # get new hash
            new_hash = get_table_hash(cur, table)

            # get old hash
            cur.execute(
                "SELECT hash FROM table_checksums WHERE tbl=%s",
                (table,)
            )
            result = cur.fetchone()
            old_hash = result[0] if result else None

            if new_hash != old_hash:
                print(f"🔄 Updating {table}...")

                # refresh materialized view
                cur.execute(
                    f"REFRESH MATERIALIZED VIEW CONCURRENTLY mv_{table}_stats"
                )

                # fetch sample data
                cur.execute(f"SELECT * FROM mv_{table}_stats LIMIT 50")
                data = cur.fetchall()

                # generate summary
                summary = llm_summarize(str(data))

                # upsert summary
                cur.execute("""
                    INSERT INTO ai_summaries (tbl, summary, updated_at)
                    VALUES (%s, %s, NOW())
                    ON CONFLICT (tbl)
                    DO UPDATE SET summary = EXCLUDED.summary,
                                  updated_at = NOW()
                """, (table, summary))

                # update checksum
                cur.execute("""
                    INSERT INTO table_checksums (tbl, hash)
                    VALUES (%s, %s)
                    ON CONFLICT (tbl)
                    DO UPDATE SET hash = EXCLUDED.hash
                """, (table, new_hash))

    conn.commit()