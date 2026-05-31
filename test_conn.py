import psycopg,sys
try:
    conn=psycopg.connect('postgresql://time-user:time-pwd@127.0.0.1:5432/timescaledb', connect_timeout=5)
    cur=conn.cursor()
    cur.execute('select current_user')
    print('ok',cur.fetchone())
    cur.close(); conn.close()
except Exception as e:
    print('ERR',e)
    sys.exit(1)
