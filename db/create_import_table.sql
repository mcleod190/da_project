CREATE TABLE import
(
  id bigserial PRIMARY KEY,
  execution_start timestamp without time zone NOT NULL DEFAULT (NOW() at time zone 'utc'),
  success boolean,
  last_successfull_step text,
  error_message text
)