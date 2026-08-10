-- Initialize target schema container for the complaint handling service
CREATE DATABASE IF NOT EXISTS nexora_db;
USE nexora_db;

-- 1. Core Users Table mapping distinct role-based permissions
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL, -- Stored as cryptographic hashes for password privacy
    role ENUM('Student', 'Faculty', 'Admin') NOT NULL
);

-- 2. Normalized Complaints Table establishing structural foreign key relationships
CREATE TABLE IF NOT EXISTS complaints (
    ticket_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT, -- Maps back to unique user id profile
    title VARCHAR(150) NOT NULL,
    description TEXT NOT NULL,
    department ENUM('Academics', 'Infrastructure', 'IT Support', 'Hostel') NOT NULL,
    status ENUM('Pending', 'In Progress', 'Resolved') DEFAULT 'Pending', -- Lifecycle state machine flag
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    -- Maintain transactional relational integrity; purge complaints if account is dropped
    FOREIGN KEY (student_id) REFERENCES users(user_id) ON DELETE CASCADE
);
