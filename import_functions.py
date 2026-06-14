import logging
import datetime as dt
from api_client import ActivePlatformApi
from config import installations, pg_config
from db.db_client import PostgreClient
from db.upsert_queries import update_accounts_query, update_subscriptions_query, update_charges_query, update_plans_query
from psycopg2.extras import Json
from psycopg2.extensions import register_adapter


register_adapter(dict, Json)



# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("import.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def get_last_successful_import_time():
	conn = PostgreClient(pg_config)
	last_successful_import_time = conn.execute("""SELECT execution_start FROM import
	WHERE success = %s ORDER BY id DESC LIMIT %s""", (True, 1))[0][0]
	return last_successful_import_time

def start_import():
	global IMPORT_ID
	conn = PostgreClient(pg_config)
	IMPORT_ID = conn.insert_and_return_id("INSERT INTO import(success) VALUES (%s)", [(False,)])

def finish_import():
	conn = PostgreClient(pg_config)
	conn.execute("UPDATE import SET success = %s WHERE id = %s", [(True, IMPORT_ID)])


def update_import():
	conn = PostgreClient(pg_config)
	conn.execute("UPDATE import SET last_successfull_step = %s WHERE id = %s", [(STEP, IMPORT_ID)])



# ---------Import finctions go below -------
def import_accounts(from_date: dt.datetime):
	global STEP 
	STEP = 'accounts'
	for installation in installations:
		logger.info(f"fetching {installation.get('short_name')} reseller's {installation.get('reseller_id')} accounts")
		client = ActivePlatformApi(installation.get('id'), installation.get('reseller_id'), 
			installation.get('base_url'), installation.get('api_token'))
		params = {'filters[created_at][]': '> ' + str(from_date.astimezone().isoformat())}
		dest_conn = PostgreClient(pg_config)
		for batch in client.get_accounts(params):
			logger.info(f"{len(batch)} new records fetched")
			dest_conn.execute(update_accounts_query, [tuple(account.values()) for account in batch])
	update_import()


def import_subscriptions(from_date: dt.datetime):
	global STEP 
	STEP = 'subscriptions'
	for installation in installations:
		logger.info(f"fetching {installation.get('short_name')} reseller's {installation.get('reseller_id')} subscriptions")
		client = ActivePlatformApi(installation.get('id'), installation.get('reseller_id'), 
			installation.get('base_url'), installation.get('api_token'))
		params = {'filters[updated_at][]': '> ' + str(from_date.astimezone().isoformat())}
		dest_conn = PostgreClient(pg_config)
		for batch in client.get_subscriptions(params):
			logger.info(f"{len(batch)} new records fetched")
			dest_conn.execute(update_subscriptions_query, [tuple(sub.values()) for sub in batch])
	update_import()


def import_charges(from_date: dt.datetime):
	global STEP 
	STEP = 'charges'
	for installation in installations:
		logger.info(f"fetching {installation.get('short_name')} reseller's {installation.get('reseller_id')} charges")
		client = ActivePlatformApi(installation.get('id'), installation.get('reseller_id'), 
			installation.get('base_url'), installation.get('api_token'))
		params = {'filters[updated_at][]': '> ' + str(from_date.astimezone().isoformat())}
		dest_conn = PostgreClient(pg_config)
		for batch in client.get_reseller_charges(params):
			logger.info(f"{len(batch)} new records fetched")
			dest_conn.execute(update_charges_query, [tuple(charge.values()) for charge in batch])
	update_import()

def import_plans(from_date: dt.datetime):
	global STEP 
	STEP = 'plans'
	for installation in installations:
		logger.info(f"fetching {installation.get('short_name')} reseller's {installation.get('reseller_id')} plans")
		client = ActivePlatformApi(installation.get('id'), installation.get('reseller_id'), 
			installation.get('base_url'), installation.get('api_token'))
		params = {'filters[updated_at][]': '> ' + str(from_date.astimezone().isoformat())}
		dest_conn = PostgreClient(pg_config)
		for batch in client.get_plans(params):
			logger.info(f"{len(batch)} new records fetched")
			dest_conn.execute(update_plans_query, [tuple(plan.values()) for plan in batch])
	update_import()