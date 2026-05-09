import os
import sys

psycopg_module = None
try:
    import psycopg2 as pg2
    psycopg_module = 'psycopg2'
except Exception:
    try:
        import psycopg as pg3
        psycopg_module = 'psycopg'
    except Exception as e:
        print('MISSING_PG_DRIVER', e)
        sys.exit(2)

url = os.environ.get('NEON_DATABASE_URL')
if not url:
    print('NO_URL')
    sys.exit(3)

try:
    if psycopg_module == 'psycopg2':
        conn = pg2.connect(url)
        cur = conn.cursor()
        cur.execute('SELECT 1')
        print('CONNECTED')
        conn.close()
    else:
        # psycopg (v3) connection API
        conn = pg3.connect(url)
        with conn.cursor() as cur:
            cur.execute('SELECT 1')
        conn.close()
        print('CONNECTED')
except Exception as e:
    print('ERROR', e)
    sys.exit(1)
