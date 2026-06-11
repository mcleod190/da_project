import requests
from utils import to_utc


class ActivePlatformApi:

	def __init__(self, installation_id, reseller_id, base_url, api_token,):
		self.base_url = base_url
		self.api_token = api_token
		self.reseller_id = reseller_id
		self.installation_id = installation_id


	def send_request(self, method, params = {}, debug = True):
		headers = {'accept':'application/vnd.api+json', 'content-type':'application/vnd.api+json'}
		payload = params
		payload['api_token'] = self.api_token
		uri = self.base_url + '/api/reseller/v1/' + method
		r = requests.get(uri, params = payload, headers=headers)
		if debug:
			print(r.request.url)
		r.raise_for_status()
		if r.status_code != 204:
			return r.json()


	def get_reseller_charges(self, params):
		page = 1
		per_page = 1000
		next_page = True
		data = []
		while next_page:
			params['page[number]'] = page
			res = self.send_request(self.reseller_id, 'charges', params)
			data = [{'id': dic['id'], 
						'subscription_id': dic['attributes']['subscription_id'],
						'amount': dic['attributes']['amount'],
						'net_cost': dic['attributes']['net_cost'],
						'reseller_id': dic['relationships']['reseller']['data']['id'],
						'installation_id': 1,
						'operate_from': dic['attributes']['operate_from'],
						'operate_to': dic['attributes']['operate_to'],
						'create_at': to_utc(dic['attributes']['created_at']),
						'plan_id': dic['relationships']['plan']['data']['id']} for dic in res['data']]
			next_page = len(res) == per_page
			page += 1
			yield data



	def get_subscriptions(self, params):
		page = 1
		per_page = 1000
		next_page = True
		data = []
		while next_page:
			params['page'] = page
			params['per_page'] = per_page
			res = self.send_request('subscriptions', params)
			data = [{'id': dic['id'], 
						'plan_id': dic['plan_id'],
						'account_id': dic['account_id'],
						'reseller_id': self.reseller_id,
						'installation_id': self.installation_id,
						'name': dic['name'],
						'start_date': dic['start_date'],
						'expiration_date': dic['expiration_date'],
						'created_at': to_utc(dic['created_at']),
						'updated_at': to_utc(dic['updated_at']),
						'status': dic['status'],
						'promo_code': dic['promo_code'],
						'trial': dic['trial'],
						'plan_period_id': dic['plan_period_id']
						} for dic in res]
			next_page = len(res) == per_page
			page += 1
			yield data


	def get_accounts(self, params):
		page = 1
		per_page = 1000
		next_page = True
		data = []
		while next_page:
			params['page'] = page
			params['per_page'] = per_page
			res = self.send_request('accounts', params)
			data = [{'id': dic['id'], 
						'created_at': to_utc(dic['created_at']),
						'updated_at': to_utc(dic['updated_at']),
						'reseller_id': self.reseller_id,
						'installation_id': self.installation_id,
						'name': dic['name'],
						'account_class_id': dic['account_class_id'],
						'primary_name': dic['primary_name'],
						'country': dic['country'],
						'email': dic['email'],
						'status': dic['status'],
						'balance': dic['balance'],
						'account_type_id': dic['account_type_id'],
						'owner_id': dic['owner_id'],
						'tech_user_id': dic['tech_user_id'],
						'bill_user_id': dic['bill_user_id'],
						'manager_id': dic['manager_id'],
						'account_type_id': dic['account_type_id'],
						'custom_attributes': dic['custom_attributes']
						} for dic in res]
			next_page = len(res) == per_page
			page += 1
			yield data