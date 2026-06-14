CREATE OR REPLACE VIEW accounts_charges AS (	
SELECT  r.country, s.account_id, DATE(DATE_TRUNC('MONTH', c.close_date)) AS month_closed,
        SUM(c.amount / rr.rate ) as amount_usd,
        SUM(c.amount) AS original_amount
        FROM charges AS c 
        JOIN subscriptions AS s ON s.id = c.subscription_id
        JOIN accounts AS a ON a.id = s.account_id
        JOIN resellers r ON r.id = a.reseller_id 
        JOIN currency_rates AS rr ON rr.date = c.close_date 
        	AND rr.rateable_currency = r.currency_iso_code
        WHERE c.status = 'closed'
        AND r.installation_id = 2
        GROUP BY r.country, s.account_id, month_closed
);