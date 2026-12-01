-- ============================================================
-- SUPABASE SQL EDITOR'DA ISHGA TUSHIRING
-- ============================================================
-- Bu skriptni to'liq nusxalab, Supabase SQL Editor'da Run bosing
--
-- Qadamlar:
-- 1. https://app.supabase.com/project/gcvdvsxraqtbxvxibyxs
-- 2. Chap menyu -> SQL Editor
-- 3. New query
-- 4. Bu faylni to'liq nusxalang
-- 5. Run bosing (yoki Ctrl+Enter)
-- ============================================================

-- Service role'ga to'liq ruxsat berish
GRANT ALL PRIVILEGES ON public.users TO service_role;
GRANT ALL PRIVILEGES ON public.registrations TO service_role;

-- Sequence'larga ruxsat (auto-increment ID uchun)
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO service_role;

-- RLS ni o'chirish
ALTER TABLE IF EXISTS public.users DISABLE ROW LEVEL SECURITY;
ALTER TABLE IF EXISTS public.registrations DISABLE ROW LEVEL SECURITY;

-- Anon role'ga ham ruxsat (optional, lekin yaxshisi)
GRANT ALL PRIVILEGES ON public.users TO anon;
GRANT ALL PRIVILEGES ON public.registrations TO anon;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO anon;

-- Authenticator role'ga ham ruxsat
GRANT ALL PRIVILEGES ON public.users TO authenticator;
GRANT ALL PRIVILEGES ON public.registrations TO authenticator;

-- ============================================================
-- TEKSHIRISH - Natijani ko'ring
-- ============================================================
SELECT 
    tablename, 
    rowsecurity as "RLS Enabled"
FROM pg_tables 
WHERE schemaname = 'public' 
    AND tablename IN ('users', 'registrations')
ORDER BY tablename;

-- Natija: RLS Enabled = false bo'lishi kerak
