"""
Direct PostgreSQL database integration (alternative to Supabase client)
"""
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        # PostgreSQL connection string
        self.connection_string = os.environ.get("DATABASE_URL") or \
            f"postgresql://postgres.gcvdvsxraqtbxvxibyxs:Eljas_maktabi2026@aws-1-ap-northeast-1.pooler.supabase.com:5432/postgres"
        
        self._conn = None
        self._user_cache = {}
    
    def _get_connection(self):
        """Get database connection"""
        if self._conn is None or self._conn.closed:
            self._conn = psycopg2.connect(self.connection_string)
        return self._conn
    
    def _execute_query(self, query, params=None, fetch=True):
        """Execute query with error handling"""
        try:
            conn = self._get_connection()
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params or ())
                if fetch:
                    result = cur.fetchall()
                else:
                    result = None
                conn.commit()
                return result
        except Exception as e:
            print(f"Database error: {e}")
            if self._conn:
                self._conn.rollback()
            return None if fetch else False
    
    def create_user(self, telegram_id: int, username: str = None, language: str = 'uz'):
        """Create new user"""
        query = """
            INSERT INTO users (telegram_id, username, language, is_registered)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (telegram_id) DO NOTHING
            RETURNING *
        """
        result = self._execute_query(query, (telegram_id, username, language, False))
        return result
    
    def get_user(self, telegram_id: int):
        """Get user by telegram_id"""
        if telegram_id in self._user_cache:
            return self._user_cache[telegram_id]
        
        query = "SELECT telegram_id, language, is_registered FROM users WHERE telegram_id = %s LIMIT 1"
        result = self._execute_query(query, (telegram_id,))
        
        if result and len(result) > 0:
            user = dict(result[0])
            self._user_cache[telegram_id] = user
            return user
        return None
    
    def update_user(self, telegram_id: int, data: dict):
        """Update user data"""
        # Clear cache
        if telegram_id in self._user_cache:
            del self._user_cache[telegram_id]
        
        # Build update query dynamically
        set_clause = ", ".join([f"{key} = %s" for key in data.keys()])
        query = f"UPDATE users SET {set_clause} WHERE telegram_id = %s RETURNING *"
        
        params = list(data.values()) + [telegram_id]
        result = self._execute_query(query, params)
        return result
    
    def create_registration(self, user_data: dict):
        """Create new registration"""
        query = """
            INSERT INTO registrations 
            (telegram_id, language, fullname, grade, education_language, school, parent, phone, extra_phone, specialty_subject1, specialty_subject2, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            RETURNING *
        """
        params = (
            user_data.get('telegram_id'),
            user_data.get('language'),
            user_data.get('fullname'),
            user_data.get('grade'),
            user_data.get('education_language'),
            user_data.get('school'),
            user_data.get('parent'),
            user_data.get('phone'),
            user_data.get('extra_phone'),
            user_data.get('specialty_subject1'),
            user_data.get('specialty_subject2'),
            user_data.get('created_at')
        )
        result = self._execute_query(query, params)
        return result
    
    def get_registration(self, telegram_id: int):
        """Get registration by telegram_id"""
        query = "SELECT * FROM registrations WHERE telegram_id = %s LIMIT 1"
        result = self._execute_query(query, (telegram_id,))
        
        if result and len(result) > 0:
            return dict(result[0])
        return None
    
    def update_registration(self, telegram_id: int, data: dict):
        """Update registration data"""
        set_clause = ", ".join([f"{key} = %s" for key in data.keys()])
        query = f"UPDATE registrations SET {set_clause} WHERE telegram_id = %s RETURNING *"
        
        params = list(data.values()) + [telegram_id]
        result = self._execute_query(query, params)
        return result
    
    def get_all_registrations(self):
        """Get all registrations"""
        query = "SELECT * FROM registrations ORDER BY created_at DESC"
        result = self._execute_query(query)
        return [dict(row) for row in result] if result else []
    
    def get_registrations_by_grade(self, grade: str):
        """Get registrations by grade"""
        query = "SELECT * FROM registrations WHERE grade = %s ORDER BY created_at DESC"
        result = self._execute_query(query, (grade,))
        return [dict(row) for row in result] if result else []
    
    def get_statistics(self):
        """Get registration statistics"""
        query = "SELECT grade, COUNT(*) as count FROM registrations GROUP BY grade"
        result = self._execute_query(query)
        
        stats = {
            'total': 0,
            'by_grade': {}
        }
        
        if result:
            for row in result:
                grade = row['grade']
                count = row['count']
                stats['by_grade'][grade] = count
                stats['total'] += count
        
        return stats
    
    def get_all_users(self):
        """Get all registered users for broadcasting"""
        query = "SELECT telegram_id FROM users WHERE is_registered = TRUE"
        result = self._execute_query(query)
        return [row['telegram_id'] for row in result] if result else []
    
    def get_user_check_count(self, telegram_id: int):
        """Get the number of times user has checked results"""
        query = "SELECT result_check_count FROM users WHERE telegram_id = %s"
        result = self._execute_query(query, (telegram_id,))
        
        if result and len(result) > 0:
            return result[0]['result_check_count'] or 0
        return 0
    
    def increment_check_count(self, telegram_id: int):
        """Increment user's result check count"""
        # Clear cache
        if telegram_id in self._user_cache:
            del self._user_cache[telegram_id]
        
        query = """
            UPDATE users 
            SET result_check_count = COALESCE(result_check_count, 0) + 1 
            WHERE telegram_id = %s
            RETURNING result_check_count
        """
        result = self._execute_query(query, (telegram_id,))
        
        if result and len(result) > 0:
            return result[0]['result_check_count']
        return None
    
    def save_grant_feedback(self, feedback_data: dict):
        """Save grant feedback from user"""
        query = """
            INSERT INTO grant_feedback 
            (telegram_id, maxsus_kod, sinf, grant_percent, will_use_grant, reason, custom_reason, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, NOW())
            RETURNING *
        """
        params = (
            feedback_data.get('telegram_id'),
            feedback_data.get('maxsus_kod'),
            feedback_data.get('sinf'),
            feedback_data.get('grant_percent'),
            feedback_data.get('will_use_grant'),
            feedback_data.get('reason'),
            feedback_data.get('custom_reason')
        )
        result = self._execute_query(query, params)
        return result
    
    def get_grant_feedback_stats(self):
        """Get grant feedback statistics"""
        query = """
            SELECT 
                sinf,
                COUNT(*) as total,
                SUM(CASE WHEN will_use_grant = TRUE THEN 1 ELSE 0 END) as will_use,
                SUM(CASE WHEN will_use_grant = FALSE THEN 1 ELSE 0 END) as wont_use
            FROM grant_feedback
            GROUP BY sinf
            ORDER BY sinf
        """
        result = self._execute_query(query)
        return [dict(row) for row in result] if result else []
    
    def get_grant_feedback_reasons(self):
        """Get reasons why users won't use grant"""
        query = """
            SELECT 
                reason,
                COUNT(*) as count,
                sinf
            FROM grant_feedback
            WHERE will_use_grant = FALSE AND reason IS NOT NULL
            GROUP BY reason, sinf
            ORDER BY sinf, count DESC
        """
        result = self._execute_query(query)
        return [dict(row) for row in result] if result else []
    
    def get_custom_feedback(self):
        """Get custom feedback comments"""
        query = """
            SELECT 
                telegram_id,
                maxsus_kod,
                sinf,
                grant_percent,
                custom_reason,
                created_at
            FROM grant_feedback
            WHERE custom_reason IS NOT NULL AND custom_reason != ''
            ORDER BY created_at DESC
        """
        result = self._execute_query(query)
        return [dict(row) for row in result] if result else []
    
    def get_grant_feedback_by_grade(self, grade=None):
        """Get all grant feedback for a specific grade or all grades"""
        if grade:
            query = """
                SELECT 
                    gf.telegram_id,
                    gf.maxsus_kod,
                    gf.sinf,
                    gf.grant_percent,
                    gf.will_use_grant,
                    gf.reason,
                    gf.custom_reason,
                    gf.created_at,
                    r.fullname,
                    r.phone
                FROM grant_feedback gf
                LEFT JOIN registrations r ON gf.telegram_id = r.telegram_id
                WHERE gf.sinf = %s
                ORDER BY gf.created_at DESC
            """
            result = self._execute_query(query, (grade,))
        else:
            query = """
                SELECT 
                    gf.telegram_id,
                    gf.maxsus_kod,
                    gf.sinf,
                    gf.grant_percent,
                    gf.will_use_grant,
                    gf.reason,
                    gf.custom_reason,
                    gf.created_at,
                    r.fullname,
                    r.phone
                FROM grant_feedback gf
                LEFT JOIN registrations r ON gf.telegram_id = r.telegram_id
                ORDER BY gf.sinf, gf.created_at DESC
            """
            result = self._execute_query(query)
        
        return [dict(row) for row in result] if result else []
    
    def get_results_view_statistics(self):
        """Get statistics of users who viewed results"""
        query = """
            SELECT 
                COUNT(DISTINCT telegram_id) as total_users_checked,
                SUM(result_check_count) as total_checks,
                COUNT(DISTINCT CASE WHEN result_check_count >= 3 THEN telegram_id END) as users_reached_limit
            FROM users
            WHERE result_check_count > 0
        """
        result = self._execute_query(query)
        
        if result and len(result) > 0:
            return dict(result[0])
        return {
            'total_users_checked': 0,
            'total_checks': 0,
            'users_reached_limit': 0
        }
    
    def get_grant_feedback_summary(self):
        """Get summary of grant feedback responses"""
        query = """
            SELECT 
                COUNT(*) as total_feedback,
                SUM(CASE WHEN will_use_grant = TRUE THEN 1 ELSE 0 END) as will_use,
                SUM(CASE WHEN will_use_grant = FALSE THEN 1 ELSE 0 END) as wont_use
            FROM grant_feedback
        """
        result = self._execute_query(query)
        
        if result and len(result) > 0:
            return dict(result[0])
        return {
            'total_feedback': 0,
            'will_use': 0,
            'wont_use': 0
        }
    
    def get_users_who_viewed_results(self):
        """Get list of users who viewed results with their info including grant feedback"""
        query = """
            SELECT 
                u.telegram_id,
                u.username,
                u.result_check_count,
                u.updated_at as last_check_time,
                r.fullname,
                r.phone,
                r.school,
                gf.maxsus_kod,
                gf.grant_percent,
                gf.will_use_grant
            FROM users u
            LEFT JOIN registrations r ON u.telegram_id = r.telegram_id
            LEFT JOIN grant_feedback gf ON u.telegram_id = gf.telegram_id
            WHERE u.result_check_count > 0
            ORDER BY u.result_check_count DESC, u.updated_at DESC
        """
        result = self._execute_query(query)
        
        return [dict(row) for row in result] if result else []
    
    def __del__(self):
        """Close connection on cleanup"""
        if self._conn and not self._conn.closed:
            self._conn.close()

# Global database instance
db = Database()
