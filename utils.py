import datetime as dt
from dateutil.parser import parse


#helper functions
def to_utc(dt_string):
    return str(parse(dt_string).astimezone(dt.timezone.utc))