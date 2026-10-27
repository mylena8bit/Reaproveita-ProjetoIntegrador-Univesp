CREATE SCHEMA IF NOT EXISTS analytics;
CREATE TABLE IF NOT EXISTS analytics.dim_tempo (
    time_id SERIAL PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    year INT NOT NULL,
    month INT NOT NULL,
    day INT NOT NULL,
    month_name VARCHAR(20) NOT NULL,
    week INT NOT NULL
);
CREATE TABLE IF NOT EXISTS analytics.dim_alimento (
    food_id SERIAL PRIMARY KEY,
    category VARCHAR(120) NOT NULL,
    description TEXT NOT NULL,
    UNIQUE (category, description)
);
CREATE TABLE IF NOT EXISTS analytics.dim_instituicao (
    institution_key SERIAL PRIMARY KEY,
    institution_id INT NOT NULL,
    name VARCHAR(150) NOT NULL,
    description TEXT,
    address VARCHAR(255),
    phone VARCHAR(40),
    email VARCHAR(120),
    UNIQUE (institution_id)
);
CREATE TABLE IF NOT EXISTS analytics.fato_doacoes (
    fact_id SERIAL PRIMARY KEY,
    donation_id INT NOT NULL,
    destination_id INT,
    food_id INT NOT NULL,
    institution_key INT NOT NULL,
    time_id INT NOT NULL,
    donation_quantity NUMERIC(10, 2) NOT NULL,
    quantity_destined NUMERIC(10, 2) NOT NULL,
    donation_status VARCHAR(30) NOT NULL,
    destination_observation TEXT,
    destination_date DATE NOT NULL,
    created_at TIMESTAMP NOT NULL,
    CONSTRAINT fk_fact_food FOREIGN KEY (food_id) REFERENCES analytics.dim_alimento(food_id),
    CONSTRAINT fk_fact_instituicao FOREIGN KEY (institution_key) REFERENCES analytics.dim_instituicao(institution_key),
    CONSTRAINT fk_fact_tempo FOREIGN KEY (time_id) REFERENCES analytics.dim_tempo(time_id),
    CONSTRAINT chk_fact_quantity CHECK (donation_quantity > 0),
    CONSTRAINT chk_fact_destined CHECK (quantity_destined > 0)
);
CREATE INDEX IF NOT EXISTS idx_fato_doacoes_status ON analytics.fato_doacoes (donation_status);
CREATE INDEX IF NOT EXISTS idx_fato_doacoes_data ON analytics.fato_doacoes (destination_date);
CREATE INDEX IF NOT EXISTS idx_dim_instituicao_id ON analytics.dim_instituicao (institution_id);
CREATE INDEX IF NOT EXISTS idx_dim_alimento_categoria ON analytics.dim_alimento (category);