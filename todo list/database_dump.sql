BEGIN TRANSACTION;
CREATE TABLE todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            priority TEXT NOT NULL,
            completed BOOLEAN NOT NULL DEFAULT 0,
            created_at TIMESTAMP NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        );
INSERT INTO "todos" VALUES(1,1,'leet code','High',1,'2026-03-23 18:28:01.665446');
INSERT INTO "todos" VALUES(2,1,'gym','Low',0,'2026-03-23 18:30:34.395271');
INSERT INTO "todos" VALUES(3,1,'learning ','Low',0,'2026-03-23 18:35:13.842994');
CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT NOT NULL,
            password BLOB NOT NULL,
            created_at TIMESTAMP NOT NULL
        );
INSERT INTO "users" VALUES(1,'Adarsh','megharajadarsh2@gmail.com',X'243262243132244B31556B46725562427575704D3077496D4175356F4F6E70436443794B787A6F2E4C7134352E30765743705439726E37766D4B5A69','2026-03-23 18:27:13.795670');
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('users',1);
INSERT INTO "sqlite_sequence" VALUES('todos',3);
COMMIT;
