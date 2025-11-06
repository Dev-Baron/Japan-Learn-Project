import structlog
import aiosqlite

logger = structlog.get_logger()

class Database:
    def __init__(self, db_path: str = 'database.sqlite'):
        self.db = db_path
        
    async def init_db(self):
        async with aiosqlite.connect(self.db) as db:
            await db.execute(
                '''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    user_id INTEGER UNIQUE NOT NULL,
                    full_name TEXT,
                    created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            '''
            )
            
            await db.execute(
                '''CREATE TABLE IF NOT EXISTS users_progress (
                    user_id INTEGER UNIQUE NOT NULL,
                    passed_quests INTEGER DEFAULT 0,
                    strike_days INTEGER DEFAULT 0,
                    game_points INTEGER DEFAULT 0
                )
            '''
            )
            await db.commit()
            logger.info('DB INITIALIZED')
            

    async def add_user(self, user_id: int, full_name: str):
        async with aiosqlite.connect(self.db) as db:
            await db.execute("INSERT OR IGNORE INTO users (user_id, full_name) VALUES (?, ?)", (user_id, full_name))
            await db.execute("INSERT OR IGNORE INTO users_progress (user_id) VALUES (?)", (user_id,))
            await db.commit()

    async def get_user(self, user_id):
        async with aiosqlite.connect(self.db) as db:
            cs = await db.cursor()
            await cs.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))

            row = await cs.fetchone()
            if row:
                return {"user_id": row[1], "full_name": row[2]}
            return None

    async def get_progress(self, user_id: int):
        async with aiosqlite.connect(self.db) as db:
            cs = await db.cursor()
            await cs.execute("SELECT * FROM users_progress WHERE user_id = ?", (user_id,))
            
            row = await cs.fetchone()
            if row:
                return {"passed": row[1], 
                        "strike": row[2], 
                        "points": row[3]
                }
            return None

    async def add_points(self, user_id: int, amount: int = 1):
        async with aiosqlite.connect(self.db) as db:
            await db.execute("UPDATE users_progress SET game_points = game_points + ? WHERE user_id = ?", (amount, user_id))
            await db.commit()

    async def get_leaderboard(self, limit: int = 10):
        async with aiosqlite.connect(self.db) as db:
            db.row_factory = aiosqlite.Row
            cursor = await db.execute("""
                SELECT u.full_name, p.game_points
                FROM users_progress p
                JOIN users u ON p.user_id = u.user_id
                ORDER BY p.game_points DESC
                LIMIT ?
            """, (limit,))
            rows = await cursor.fetchall()
            return [{"name": row["full_name"], "points": row["game_points"]} for row in rows]

db = Database()