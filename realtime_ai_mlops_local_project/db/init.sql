CREATE TABLE IF NOT EXISTS prediction_audit (
id SERIAL PRIMARY KEY,
age INTEGER,
income NUMERIC,
credit_score INTEGER,
tenure INTEGER,
prediction VARCHAR(30),
probability NUMERIC,
model_version VARCHAR(50),
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
