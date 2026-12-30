-- Add check_count column to users table
-- This tracks how many times user checked results

ALTER TABLE users 
ADD COLUMN IF NOT EXISTS result_check_count INTEGER DEFAULT 0;

-- Add index for faster queries
CREATE INDEX IF NOT EXISTS idx_users_check_count ON users(result_check_count);

-- Update existing users to 0
UPDATE users SET result_check_count = 0 WHERE result_check_count IS NULL;

-- Verify
SELECT telegram_id, username, result_check_count FROM users LIMIT 5;
