CREATE TABLE subscriptions (
	id integer NOT NULL,
	plan_id int4 NULL,
	account_id int4 NULL,
	reseller_id integer NOT NULL, 
	installation_id integer NOT NULL, 
	"name" varchar(255) NULL DEFAULT ''::character varying,
	start_date date NULL,
	expiration_date date NULL,
	created_at timestamp NOT NULL,
	updated_at timestamp NOT NULL,
	status varchar(255) NULL,
	promo_code varchar(255) NULL,
	trial bool,
	plan_period_id integer,
	UNIQUE(id, account_id, reseller_id, installation_id)
);

CREATE INDEX index_subscriptions_on_account_id ON public.subscriptions USING btree (account_id);
CREATE INDEX index_subscriptions_on_plan_id ON public.subscriptions USING btree (plan_id);
