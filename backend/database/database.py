import sqlite3
DB_PATH = "./findly.db"


def initialize_database():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
             CREATE TABLE IF NOT EXISTS documents (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 file_name TEXT NOT NULL,
                 file_path TEXT NOT NULL UNIQUE,
                 file_type TEXT NOT NULL,
                 file_size INTEGER,
                 extracted_text TEXT,
                 created_at TEXT NOT NULL, modified_at TEXT NOT NULL
             );
                 """)
    conn.commit()
    conn.close()


def insert_document(document: dict):
    # --------- A document will have --------------------
    # document = {
    #     "file_name": "resume.pdf",
    #     "file_path": "/home/user/Documents/resume.pdf",
    #     "file_type": ".pdf",
    #     "file_size": 102400,
    #     "extracted_text": "This is the extracted content...",
    #     "created_at": "2026-12-22 12:00",
    #     "modified_at": "2026-12-28 6:00"
    # }
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO documents (
            file_name,
            file_path,
            file_type,
            file_size,
            extracted_text,
            created_at,
            modified_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        document["file_name"],
        document["file_path"],
        document["file_type"],
        document["file_size"],
        document["extracted_text"],
        document["created_at"],
        document["modified_at"]
    ))

    conn.commit()
    conn.close()


if __name__ == '__main__':
    initialize_database()
    # insert_document(document)
    print("Database initialized successfully!")
