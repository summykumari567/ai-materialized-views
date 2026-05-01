def get_table_hash(cur, table):
    cur.execute(f"SELECT md5(array_agg(t::text)::text) FROM {table} t")
    return cur.fetchone()[0]