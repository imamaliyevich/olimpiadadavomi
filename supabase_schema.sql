-- Supabase Database Schema for Olimpiada Bot

-- Users table (Telegram users)
CREATE TABLE IF NOT EXISTS users (
    id BIGSERIAL PRIMARY KEY,
    telegram_id BIGINT UNIQUE NOT NULL,
    username VARCHAR(255),
    language VARCHAR(5) DEFAULT 'uz',
    is_registered BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Registrations table (Olimpiada registrations)
CREATE TABLE IF NOT EXISTS registrations (
    id BIGSERIAL PRIMARY KEY,
    telegram_id BIGINT NOT NULL,
    fullname VARCHAR(255) NOT NULL,
    grade VARCHAR(50) NOT NULL,
    education_language VARCHAR(50) NOT NULL,
    school VARCHAR(255) NOT NULL,
    parent VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    extra_phone VARCHAR(20),
    specialty_subject1 VARCHAR(100),
    specialty_subject2 VARCHAR(100),
    language VARCHAR(5) DEFAULT 'uz',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    FOREIGN KEY (telegram_id) REFERENCES users(telegram_id) ON DELETE CASCADE
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_users_telegram_id ON users(telegram_id);
CREATE INDEX IF NOT EXISTS idx_registrations_telegram_id ON registrations(telegram_id);
CREATE INDEX IF NOT EXISTS idx_registrations_grade ON registrations(grade);
CREATE INDEX IF NOT EXISTS idx_registrations_created_at ON registrations(created_at DESC);

-- Enable Row Level Security (RLS)
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE registrations ENABLE ROW LEVEL SECURITY;

-- Create policies for authenticated access (service role)
CREATE POLICY "Enable all access for service role" ON users
    FOR ALL USING (true);

CREATE POLICY "Enable all access for service role" ON registrations
    FOR ALL USING (true);

-- Function to automatically update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Trigger to call the function before update
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Comments for documentation
COMMENT ON TABLE users IS 'Telegram bot users';
COMMENT ON TABLE registrations IS 'Olimpiada registration data';
COMMENT ON COLUMN users.telegram_id IS 'Unique Telegram user ID';
COMMENT ON COLUMN users.language IS 'User interface language (uz/ru)';
COMMENT ON COLUMN users.is_registered IS 'Whether user has completed registration';
COMMENT ON COLUMN registrations.grade IS 'Grade level (e.g., 1-sinf, 2-sinf (UZ))';
COMMENT ON COLUMN registrations.education_language IS 'Education language (Uzbek/Rus)';
COMMENT ON COLUMN registrations.specialty_subject1 IS 'First specialty subject for grades 8-10';
COMMENT ON COLUMN registrations.specialty_subject2 IS 'Second specialty subject for grades 8-10';
