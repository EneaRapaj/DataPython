-- =============================================================
-- DIMENSIONI KRYESOR (PRINDI)
-- =============================================================
CREATE TABLE IF NOT EXISTS silver_movies (
    movie_id_pk SERIAL PRIMARY KEY,
    MovieTitle VARCHAR(500) UNIQUE,
    original_title VARCHAR(500)
);

-- =============================================================
-- NËN-DIMENSIONET (DEGËZIMET SNOWFLAKE - 1-to-1 me silver_movies)
-- =============================================================
CREATE TABLE IF NOT EXISTS silver_movie_characteristics (
    movie_id_pk INT PRIMARY KEY,
    ReleaseYear INT,
    date_published DATE,
    duration INT,
    country VARCHAR(255),
    genre VARCHAR(255),
    description TEXT,
    FOREIGN KEY (movie_id_pk) REFERENCES silver_movies(movie_id_pk) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS silver_movie_crew (
    movie_id_pk INT PRIMARY KEY,
    director TEXT,
    writer TEXT,
    actors TEXT,
    production_company TEXT,
    FOREIGN KEY (movie_id_pk) REFERENCES silver_movies(movie_id_pk) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS silver_movie_stats (
    movie_id_pk INT PRIMARY KEY,
    avg_vote FLOAT,
    votes INT,
    FOREIGN KEY (movie_id_pk) REFERENCES silver_movies(movie_id_pk) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS silver_movie_financials (
    movie_id_pk INT PRIMARY KEY,
    budget VARCHAR(100),
    usa_gross_income VARCHAR(100),
    worldwide_gross_income VARCHAR(100),
    FOREIGN KEY (movie_id_pk) REFERENCES silver_movies(movie_id_pk) ON DELETE CASCADE
);

-- =============================================================
-- TABELAT E FAKTEVE (VLERËSIMET - Many-to-1 me silver_movies)
-- =============================================================
CREATE TABLE IF NOT EXISTS silver_netflix_ratings (
    rating_id SERIAL PRIMARY KEY,
    CustId INT,
    movie_id_pk INT,
    Rating FLOAT,
    Date DATE,
    FOREIGN KEY (movie_id_pk) REFERENCES silver_movies(movie_id_pk) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS silver_imdb_reviews (
    review_id VARCHAR(100) PRIMARY KEY,
    movie_id_pk INT,
    reviewer VARCHAR(255),
    rating INT,
    review_summary TEXT,
    review_date DATE,
    spoiler_tag INT,
    review_detail TEXT,
    helpful INT,
    FOREIGN KEY (movie_id_pk) REFERENCES silver_movies(movie_id_pk) ON DELETE CASCADE
);