-- Create new schema for user data
CREATE SCHEMA IF NOT EXISTS user_data;

-- Use the new schema
USE user_data;

-- Users table (linked to Clerk)
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    clerk_user_id VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255),
    name VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Marksheet data table (only extracted form data)
CREATE TABLE marksheet_data (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    file_name VARCHAR(255),
    -- Extracted data from marksheet (what shows on form page)
    extracted_name VARCHAR(255),
    exam_year INT,
    percentile FLOAT,
    category VARCHAR(50),
    -- Raw OCR text for reference
    raw_text TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- User preferences table (form selections)
CREATE TABLE user_preferences (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    marksheet_id INT NOT NULL,
    -- Form preferences
    cap VARCHAR(10),
    caste_category VARCHAR(50),
    branch VARCHAR(100),
    city VARCHAR(50),
    state VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (marksheet_id) REFERENCES marksheet_data(id) ON DELETE CASCADE
);

-- Prediction results table
CREATE TABLE prediction_results (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    marksheet_id INT NOT NULL,
    preferences_id INT NOT NULL,
    -- Prediction data
    exam_year INT,
    user_score FLOAT,
    college_name VARCHAR(255),
    college_code VARCHAR(50),
    branch_name VARCHAR(100),
    admission_chance FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (marksheet_id) REFERENCES marksheet_data(id) ON DELETE CASCADE,
    FOREIGN KEY (preferences_id) REFERENCES user_preferences(id) ON DELETE CASCADE
);

-- Create indexes for better performance
CREATE INDEX idx_users_clerk_id ON users(clerk_user_id);
CREATE INDEX idx_marksheet_user_id ON marksheet_data(user_id);
CREATE INDEX idx_preferences_user_id ON user_preferences(user_id);
CREATE INDEX idx_predictions_user_id ON prediction_results(user_id);
