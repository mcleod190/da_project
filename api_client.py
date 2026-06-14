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
			params['page'] = page
			params['per_page'] = per_page
			res = self.send_request('charges', params)
			data = [{'id': dic['id'], 
						'subscription_id': dic['subscription_id'],
						'subscription_resource_id': dic['subscription_resource_id'],
						'subscription_resource_name': dic['subscription_resource_name'],
						'plan_resource_id': dic['plan_resource_id'],
						'resource_id': dic['resource_id'],
						'quantity': dic['quantity'],
						'operate_from': dic['operate_from'],
						'operate_to': dic['operate_to'],
						'duration': dic['duration'],
						'description': dic['description'],
						'unit_price': dic['unit_price'],
						'amount': dic['amount'],
						'status': dic['status'],
						'type': dic['type'],
						'order_id': dic['order_id'],
						'close_date': dic['close_date'],
						'created_at': to_utc(dic['created_at']),
						'updated_at': to_utc(dic['updated_at']),
						'reseller_id': self.reseller_id,
						'installation_id': self.installation_id} for dic in res]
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


	def get_plans(self, params):
		page = 1
		per_page = 1000
		next_page = True
		data = []
		while next_page:
			params['page'] = page
			params['per_page'] = per_page
			res = self.send_request('plans', params)
			data = [{'id': dic['id'], 
						'status': dic['status'],
						'name': dic['name'],
						'created_at': to_utc(dic['created_at']),
						'updated_at': to_utc(dic['updated_at']),
						'public': dic['public'],
						'product_category_id': dic['product_category_id'],
						'product_category': dic['product_category'],
						'product_id': dic['product_id'],
						'product_name': dic['product'],
						'plan_class_id': dic['plan_class_id'],
						'plan_class': dic['plan_class'],
						'billing_type': dic['billing_type'],
						'reseller_id': self.reseller_id,
						'installation_id': self.installation_id} for dic in res]
			next_page = len(res) == per_page
			page += 1
			yield data