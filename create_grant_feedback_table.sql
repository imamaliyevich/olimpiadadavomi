-- Create grant feedback table
CREATE TABLE IF NOT EXISTS grant_feedback (
    id SERIAL PRIMARY KEY,
    telegram_id BIGINT NOT NULL,
    maxsus_kod VARCHAR(10),
    sinf VARCHAR(50),
    grant_percent INTEGER,
    will_use_grant BOOLEAN,
    reason VARCHAR(255),
    custom_reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (telegram_id) REFERENCES users(telegram_id)
);

-- Create index for faster queries
CREATE INDEX IF NOT EXISTS idx_grant_feedback_telegram_id ON grant_feedback(telegram_id);
CREATE INDEX IF NOT EXISTS idx_grant_feedback_sinf ON grant_feedback(sinf);
CREATE INDEX IF NOT EXISTS idx_grant_feedback_will_use ON grant_feedback(will_use_grant);
