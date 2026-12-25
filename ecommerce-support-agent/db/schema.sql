CREATE TABLE customers (id text PRIMARY KEY, email text UNIQUE NOT NULL);
CREATE TABLE orders (
  id text PRIMARY KEY,
  customer_id text NOT NULL REFERENCES customers(id),
  status text NOT NULL,
  total numeric(10,2) NOT NULL CHECK (total >= 0),
  stripe_payment_intent text
);
CREATE TABLE refunds (
  order_id text PRIMARY KEY REFERENCES orders(id),
  approved_by text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now()
);
