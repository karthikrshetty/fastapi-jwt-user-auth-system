-- docker exec -i fastapi-jwt-user-auth-system-db-1 \
-- psql -U postgres -d app < schema_and_seed.sql

-- =====================================
-- DROP EXISTING TABLES (SAFE RESET)
-- =====================================

DROP TABLE IF EXISTS resources;
DROP TABLE IF EXISTS users;

-- =====================================
-- CREATE USERS TABLE
-- =====================================

CREATE TABLE users (
    id VARCHAR(36) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- =====================================
-- CREATE RESOURCES TABLE
-- =====================================

CREATE TABLE resources (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    required_role VARCHAR(20) NOT NULL DEFAULT 'user',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- =====================================
-- INSERT USERS (bcrypt hashes)
-- password = password123
-- =====================================

INSERT INTO users (id, email, username, hashed_password, role)
VALUES
(
    '11111111-1111-1111-1111-111111111111',
    'admin@example.com',
    'admin1',
    '$2b$12$u1A9yVYTRJ1G3vV9rUuHJe9nW2pVd4Iph5PrxQzD6p0j5J/2fY0eO',
    'admin'
),
(
    '22222222-2222-2222-2222-222222222222',
    'user@example.com',
    'user1',
    '$2b$12$u1A9yVYTRJ1G3vV9rUuHJe9nW2pVd4Iph5PrxQzD6p0j5J/2fY0eO',
    'user'
);

-- =====================================
-- INSERT RESOURCES
-- =====================================

INSERT INTO resources (id, name, content, required_role)
VALUES
(
    'aaaa1111-1111-1111-1111-aaaaaaaaaaaa',
    'User Dashboard Data',
    'This is visible to all authenticated users.',
    'user'
),
(
    'bbbb2222-2222-2222-2222-bbbbbbbbbbbb',
    'Admin Confidential Data',
    'This is restricted to admin users only.',
    'admin'
);

-- =====================================
-- VERIFY DATA
-- =====================================

SELECT * FROM users;
SELECT * FROM resources;