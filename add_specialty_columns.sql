-- Migration: Add specialty subject columns to registrations table

-- Add columns if they don't exist
ALTER TABLE registrations 
ADD COLUMN IF NOT EXISTS specialty_subject1 VARCHAR(100),
ADD COLUMN IF NOT EXISTS specialty_subject2 VARCHAR(100);

-- Add comments
COMMENT ON COLUMN registrations.specialty_subject1 IS 'First specialty subject for grades 8-10';
COMMENT ON COLUMN registrations.specialty_subject2 IS 'Second specialty subject for grades 8-10';
