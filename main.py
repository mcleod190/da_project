from import_functions import *


IMPORT_ID = ''
STEP = ''
LAST_RUN = ''


def main():
	logger.info("Starting data import to  DWH ...")

	try:
		LAST_RUN = get_last_successful_import_time()

		start_import()
		import_accounts(LAST_RUN)
		import_subscriptions(LAST_RUN)
		import_charges(LAST_RUN)
		import_plans(LAST_RUN)
		finish_import()

	except Exception as e:
		logger.error(f"Service error: {e}")


if __name__ == '__main__':
	main()