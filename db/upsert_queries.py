update_accounts_query = """
INSERT INTO accounts(
            id, created_at, updated_at, reseller_id, installation_id, name, account_class_id, 
            primary_name, country, email, status, balance, 
            account_type_id, owner_id, tech_user_id, bill_user_id, manager_id, custom_attributes)
    VALUES (%s, %s, %s, %s,%s, %s, %s, 
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s)
	ON CONFLICT (id, reseller_id, installation_id)
	DO UPDATE SET (
            created_at, updated_at, name, account_class_id, 
            primary_name, country, email, status, balance, 
            account_type_id, owner_id, tech_user_id, bill_user_id, manager_id, custom_attributes)
			= (
            EXCLUDED.created_at, EXCLUDED.updated_at, EXCLUDED.name, EXCLUDED.account_class_id,
            EXCLUDED.primary_name, EXCLUDED.country, EXCLUDED.email, EXCLUDED.status, EXCLUDED.balance, 
            EXCLUDED.account_type_id, EXCLUDED.owner_id, EXCLUDED.tech_user_id, EXCLUDED.bill_user_id, EXCLUDED.manager_id, EXCLUDED.custom_attributes)
;
"""


update_subscriptions_query = """
INSERT INTO subscriptions(
            id, plan_id, account_id, reseller_id, installation_id, name, start_date, 
            expiration_date, created_at, updated_at, status, promo_code, trial, plan_period_id)
    VALUES (%s, %s, %s, %s, %s, %s, %s, 
            %s, %s, %s, %s, %s, %s, %s)
	ON CONFLICT (id, account_id, reseller_id, installation_id)
	DO UPDATE SET (
            plan_id, name, start_date, expiration_date, created_at, 
            updated_at, status, promo_code, trial, plan_period_id)
			= (
            EXCLUDED.plan_id, EXCLUDED.name, EXCLUDED.start_date, EXCLUDED.expiration_date,
            EXCLUDED.created_at, EXCLUDED.updated_at, EXCLUDED.status, EXCLUDED.promo_code, EXCLUDED.trial, EXCLUDED.plan_period_id)
;
"""


update_charges_query = """
INSERT INTO charges(
            id, subscription_id, subscription_resource_id, subscription_resource_name, plan_resource_id, 
            resource_id, quantity, operate_from, operate_to, duration, description, unit_price, amount, status, 
            type, order_id, close_date, created_at, updated_at, reseller_id, installation_id)
    VALUES (%s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s)
	ON CONFLICT (id, subscription_id, reseller_id, installation_id)
	DO UPDATE SET (
            subscription_resource_id, subscription_resource_name, plan_resource_id, resource_id, 
            quantity, operate_from, operate_to, duration, description, unit_price,
            amount, status, type, order_id, close_date, created_at, updated_at)
			= (
            EXCLUDED.subscription_resource_id, EXCLUDED.subscription_resource_name, EXCLUDED.plan_resource_id, EXCLUDED.resource_id,
            EXCLUDED.quantity, EXCLUDED.operate_from, EXCLUDED.operate_to, EXCLUDED.duration, EXCLUDED.description, EXCLUDED.unit_price,
            EXCLUDED.amount, EXCLUDED.status, EXCLUDED.type, EXCLUDED.order_id, EXCLUDED.close_date, EXCLUDED.created_at, EXCLUDED.updated_at)
;
"""


update_currency_query = """INSERT INTO currency_rates(date, base_currency, rateable_currency, rate)
			VALUES(%s, %s, %s, %s)
			ON CONFLICT (date, base_currency, rateable_currency)
			DO UPDATE SET rate = EXCLUDED.rate;
			"""


update_plans_query = """
    INSERT INTO plans (id, status, name, created_at, updated_at, public, product_category_id, product_category, 
    product_id, product_name, plan_class_id, plan_class, billing_type, reseller_id, installation_id) 
    
    VALUES(%s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (id, reseller_id, installation_id)
    DO UPDATE SET (status, name, created_at, updated_at, public, product_category_id, product_category, 
    product_id, product_name, plan_class_id, plan_class, billing_type)
    =(
    EXCLUDED.status, EXCLUDED.name, EXCLUDED.created_at, EXCLUDED.updated_at,  EXCLUDED.public, EXCLUDED.product_category_id, EXCLUDED.product_category, 
    EXCLUDED.product_id, EXCLUDED.product_name, EXCLUDED.plan_class_id, EXCLUDED.plan_class, EXCLUDED.billing_type
    )
"""