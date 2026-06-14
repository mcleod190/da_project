CREATE TABLE currency_rates (
   id bigserial PRIMARY KEY,
   date date,
   base_currency character varying,
   rateable_currency character varying,
   base_unit integer,
   rate numeric,
   UNIQUE (date, base_currency, rateable_currency)
);