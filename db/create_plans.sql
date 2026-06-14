CREATE TABLE plans (
	id integer NOT NULL,
	status varchar NULL,
	name varchar NULL DEFAULT ''::character varying,
	created_at timestamp NOT NULL,
	updated_at timestamp NOT NULL,
	public bool NULL DEFAULT true,
    product_category_id int4 NULL,
    product_category varchar NULL,
	product_id int4 NULL,
    product_name varchar NULL,
	plan_class_id int4 NULL,
	plan_class varchar NULL,
	billing_type varchar NULL,
    reseller_id int4 NOT NULL,
	installation_id int4 NOT NULL,
	UNIQUE(id, reseller_id, installation_id)
);