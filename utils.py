import datetime as dt
from dateutil.parser import parse
from config import pg_config
from db.db_client import PostgreClient



#helper functions
def to_utc(dt_string):
    return str(parse(dt_string).astimezone(dt.timezone.utc))

def current_timestamp():
    return dt.datetime.now()


def get_last_currency_update_date():
    conn = PostgreClient(pg_config)
    last_successful_import_time = conn.execute(f"SELECT date FROM currency_rates ORDER BY date DESC LIMIT 1")[0][0]
    return last_successful_import_time

