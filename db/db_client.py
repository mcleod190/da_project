import psycopg2
import psycopg2.extras
import logging
import sys


class PostgreClient(object):
	"""docstring for PostgreClient"""
	def __init__(self, params):
		self.params = params
		self.conn = None

	def __del__(self):
		if self.conn:
			print("Closing connection..")
			self.conn.close()
			self.conn = None

	def init(self):
		"""Connect to a Postgres database."""
		try:
			if(self.conn is None):
				print('Establish Database connection.')
				self.conn = psycopg2.connect(**self.params)
		except psycopg2.DatabaseError as e:
			logging.error(e)
			sys.exit()

	def execute(self, query, params=''):
		"""Run a SQL query."""
		try:
			self.init()
			with self.conn.cursor() as cur:
				if 'SELECT' in query:
					records = []
					cur.execute(query, params)
					result = cur.fetchall()
					for row in result:
						records.append(row)
					cur.close()
					return records
				else:
					result = psycopg2.extras.execute_batch(cur, query, params)
					self.conn.commit()
					cur.close()
					return {'success': True, 'message': ''}
		except psycopg2.DatabaseError as e:
			logging.error(e)
			self.conn.rollback()
			raise
	def insert_and_return_id(self, query, params=''):
		"""specifically for 1 insert or update with returning_id"""
		query += " RETURNING id"
		try:
			self.init()
			with self.conn.cursor() as cur:
				cur.execute(query, params)
				self.conn.commit()
				res = cur.fetchone()
				last_inserted_id = res[0]
				cur.close()
				return last_inserted_id
		except psycopg2.DatabaseError as e:
			logging.error(e)
			self.conn.rollback()