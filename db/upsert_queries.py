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