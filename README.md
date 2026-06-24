🎬 Movie ETL Project
📌 Përshkrimi i Projektit
Ky projekt implementon një proces ETL (Extract, Transform, Load) për të integruar dhe analizuar të dhënat e filmave dhe vlerësimeve të tyre nga burime të ndryshme.
Qëllimi kryesor është bashkimi i të dhënave nga IMDb dhe Netflix në një dataset të vetëm, pastrimi dhe transformimi i tyre sipas arkitekturës Medallion (Bronze, Silver, Gold), si dhe krijimi i analizave dhe vizualizimeve mbi rezultatet.

🎯 Objektivat e Projektit

Integrimi i 3 dataseteve në një dataset të vetëm.
Pastrimi i të dhënave (null values, N/A, duplicate records).
Unifikimi i tipeve të të dhënave.
Krijimi i shtresës Bronze.
Krijimi i tabelës append-only për ruajtjen e të dhënave Bronze.
Krijimi i tabelave Silver me Foreign Keys.
Krijimi i tabelave Gold për analiza statistikore.
Gjenerimi i grafikëve dhe histogramëve.


📊 Burimet e të Dhënave
Projekti përdor tre datasete të marra nga Kaggle:
1. IMDb Movie and Crew Data
Përmban:

Informacion mbi filmat
Regjisorët
Aktorët
Zhanret
Datën e publikimit
Të ardhurat

2. IMDb Review Dataset
Përmban:

User ID
Movie ID
Rating
Review

3. Netflix Ratings Dataset
Përmban:

User ID
Movie ID
Rating


Linket e dataset-eve gjenden në dokumentin PDF të detyrës së kursit (DataEng-CourseWork.pdf).


📁 Struktura e Projektit
movie_etl_project/
│
├── app/
├── data/
│   ├── bronze/
│   │   ├── imdb_movies/
│   │   ├── imdb_reviews/
│   │   └── netflix/
│   │
│   ├── silver/
│   └── gold/
│
├── db/
│
├── etl/
│
├── notebooks/
│
├── README.md
├── .gitignore
└── DataEng-CourseWork.pdf

🥉 Bronze Layer

Në shtresën Bronze ruhen të dhënat origjinale pa transformime.

Burimi lokal:
data/bronze/

Përmban:

imdb_movies
imdb_reviews
netflix

🥈 Silver Layer

Në shtresën Silver kryhen:

Pastrimi i vlerave Null
Heqja e dublikatave
Standardizimi i tipeve të kolonave
Krijimi i lidhjeve me Foreign Keys

Tabela kryesore:

Movies
movie_id
title
year
genre
director
actors
Ratings
rating_id
movie_id (FK)
user_id
rating
source
Users
user_id
source
🥇 Gold Layer

Në shtresën Gold krijohen tabela analitike.

Movie Statistics

Për secilin film llogariten:

Average Rating
Maximum Rating
Minimum Rating
User Statistics

Për secilin përdorues llogariten:

Average Rating
Maximum Rating
Minimum Rating
🗄️ Append-Only Bronze Table

Tabela append-only përdoret për ruajtjen e të dhënave që vijnë nga Bronze pa modifikuar rekordet ekzistuese.

Shembull:

CREATE TABLE bronze_append_only (
    id BIGSERIAL PRIMARY KEY,
    source TEXT,
    load_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data JSONB
);
🔄 Procesi ETL
Extract

Leximi i të dhënave nga:

IMDb Movie Dataset
IMDb Review Dataset
Netflix Ratings Dataset
Transform
Heqja e NULL values
Heqja e dublikatave
Unifikimi i tipeve të kolonave
Bashkimi i dataset-eve
Llogaritja e vlerësimeve mesatare
Load

Ngarkimi i të dhënave në:

Bronze
Silver
Gold
📈 Vizualizimet

Projeki përfshin:

Histogram

Top 10 filmat me vlerësimin mesatar më të lartë për çdo vit prodhimi.

Grafiqe të tjera
Numri i filmave sipas vitit.
Numri i filmave sipas zhanrit.
Shpërndarja e vlerësimeve IMDb.
Shpërndarja e vlerësimeve Netflix.
Top 10 përdoruesit me më shumë vlerësime.
⚙️ Teknologjitë e Përdorura
Python
Polars
PostgreSQL
Pandas
Matplotlib
Jupyter Notebook
Git & GitHub
▶️ Ekzekutimi i Projektit

Krijimi i virtual environment:
python -m venv env

Aktivizimi:

Windows

env\Scripts\activate

👨‍💻 Autori

Projekt i realizuar në kuadër të lëndës Data Engineering.

Viti Akademik: 2025-2026

Ky README është në format profesional për GitHub dhe përputhet me kërkesat e detyrës së kursit.
