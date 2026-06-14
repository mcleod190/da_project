from utils import *
import requests
from db.upsert_queries import update_currency_query


USD_CODE = '431'
NBRB_BASE_API = 'https://api.nbrb.by/exrates/rates'

def get_rate(date):
    api_url = NBRB_BASE_API + '/' + USD_CODE
    payload = {
    'ondate': date,
    }
    res = requests.get(api_url, params=payload).json()
    rate = res['Cur_OfficialRate']
    return {'date': str(date), 'base_currency': 'USD', 'rateable_currency': 'BYN', 'rate': rate}


def main():
    date_from = get_last_currency_update_date()
    date_to = dt.datetime.today().date()
    date_range = [
		dt.date.fromordinal(ordinal) 
		for ordinal in range(
		                     date_from.toordinal(), 
		                     date_to.toordinal())
	]
    if date_range != []:
        print(f"Getting rates from #{date_from} to #{date_to}")
        client = PostgreClient(pg_config)
        rates = [get_rate(date) for date in date_range]
        client.execute(update_currency_query, [tuple(rate.values()) for rate in rates])

        print("Done.")

if __name__ == '__main__':
    main()