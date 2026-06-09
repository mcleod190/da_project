CREATE TABLE resellers
(
  id bigserial,
  name character varying,
  installation_id integer NOT NULL,
  created_at timestamp without time zone NOT NULL,
  updated_at timestamp without time zone NOT NULL,
  ancestry character varying,
  api_token character varying,
  currency_iso_code character varying DEFAULT 'USD'::character varying,
  account_manager_id integer,
  company_name character varying,
  first_address character varying,
  second_address character varying,
  city character varying,
  region character varying,
  zip character varying,
  country character varying,
  company_phone character varying,
  fax character varying,
  company_email character varying,
  first_name character varying,
  middle_name character varying,
  last_name character varying,
  position character varying,
  phone character varying,
  email character varying,
  UNIQUE(id, installation_id),
  CONSTRAINT fk_installations FOREIGN KEY (installation_id)
      REFERENCES installations (id) MATCH SIMPLE
      ON UPDATE NO ACTION ON DELETE NO ACTION
)
WITH (
  OIDS=FALSE
);