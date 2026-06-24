import os
import matplotlib.pyplot as plt
import polars as pl
import seaborn as sns

# RRUGËTIMET E SAKTA SIPAS DISKUT TËND
GOLD_MOVIE_DATA = r"C:\Users\Admin\Desktop\LeksionSeminar\DataPython\DetyreKursi\movie_etl_project\data\gold\imdb_movie_and_crew_data_gold.parquet"
# SAKTËSIMI I EMRAVE (Shtohet 's' te movies dhe users sipas screenshot-it tënd)
GOLD_MOVIE_SUMMARY = r"C:\Users\Admin\Desktop\LeksionSeminar\DataPython\DetyreKursi\movie_etl_project\data\gold\gold_movies_ratings_summary.parquet"
GOLD_USER_SUMMARY = r"C:\Users\Admin\Desktop\LeksionSeminar\DataPython\DetyreKursi\movie_etl_project\data\gold\gold_users_ratings_summary.parquet"
PLOTS_DIR = r"C:\Users\Admin\Desktop\LeksionSeminar\DataPython\DetyreKursi\movie_etl_project\data\plots"


def gjenero_paketen_e_grafikeve():
    os.makedirs(PLOTS_DIR, exist_ok=True)
    sns.set_theme(style="whitegrid")

    print("📊 Duke kontrolluar ekzistencën e skedarëve Gold...")
    if not os.path.exists(GOLD_MOVIE_SUMMARY) or not os.path.exists(GOLD_USER_SUMMARY):
        print("❌ Skedarët nuk u gjetën. Ju lutem kontrolloni emrat në folderin /data/gold/")
        return

    print("📖 Duke lexuar skedarët Gold për ndërtimin e grafikëve...")
    df_gold = pl.read_parquet(GOLD_MOVIE_DATA)
    df_movie_sum = pl.read_parquet(GOLD_MOVIE_SUMMARY)
    df_user_sum = pl.read_parquet(GOLD_USER_SUMMARY)

    # Gjejmë emrin e saktë të kolonës së vlerësimit mesatar (nëse ka ndryshuar rastësisht)
    movie_cols = df_movie_sum.columns
    user_cols = df_user_sum.columns
    
    movie_avg_col = "vleresimi_mesatar" if "vleresimi_mesatar" in movie_cols else movie_cols[1]
    user_avg_col = "vleresimi_mesatar" if "vleresimi_mesatar" in user_cols else user_cols[1]

    # =================================================================
    # KËRKESA KRYESORE: Histogrami / Bar Chart i 10 filmave më të mirë sipas vitit
    # =================================================================
    print("📈 Grafiku 1: Top 10 filmat më të mirë sipas vitit prodhimi...")
    df_ranked = (
        df_gold.filter(
            pl.col("year").is_not_null() & pl.col("avg_vote").is_not_null()
        )
        .with_columns(
            pl.col("avg_vote")
            .rank(method="dense", descending=True)
            .over("year")
            .alias("rank")
        )
        .filter(pl.col("rank") <= 10)
    )

    top_movies = (
        df_ranked.sort(["avg_vote", "year"], descending=[True, False])
        .head(10)
        .to_pandas()
    )
    top_movies["Movie_Label"] = (
        top_movies["MovieTitle"] + " (" + top_movies["year"].astype(str) + ")"
    )

    plt.figure(figsize=(12, 5))
    ax = sns.barplot(
        x="avg_vote",
        y="Movie_Label",
        data=top_movies,
        palette="flare",
        hue="Movie_Label",
        legend=False,
    )
    plt.title("Top 10 Filmat me Vlerësimin Më të Lartë të Ndarë Sipas Vitit", fontsize=13, weight="bold")
    plt.xlabel("Vlerësimi Mesatar (IMDb)")
    for i in ax.containers:
        ax.bar_label(i, fmt="%.1f", padding=5, weight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "1_top_movies_per_year.png"), dpi=300)
    plt.close()

    # =================================================================
    # GRAFIKU 2: Shpërndarja (Histogrami) e Vlerësimeve Mesatare të Filmave
    # =================================================================
    print("📊 Grafiku 2: Histogrami i vlerësimeve mesatare të filmave...")
    plt.figure(figsize=(10, 5))
    sns.histplot(
        df_movie_sum[movie_avg_col].to_pandas(),
        bins=20,
        kde=True,
        color="skyblue",
    )
    plt.title("Shpërndarja e Vlerësimeve Mesatare për çdo Film (Netflix)", fontsize=12, weight="bold")
    plt.xlabel("Vlerësimi Mesatar")
    plt.ylabel("Numri i Filmave")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "2_movie_avg_rating_distribution.png"), dpi=300)
    plt.close()

    # =================================================================
    # GRAFIKU 3: Boxplot-i i Vlerësimeve Mesatare të Përdoruesve (I rregulluar)
    # =================================================================
    print("📊 Grafiku 3: Boxplot i sjelljes së përdoruesve...")
    plt.figure(figsize=(10, 4))
    sns.boxplot(x=df_user_sum[user_avg_col].to_pandas(), color="salmon")
    plt.title("Analiza Boxplot: Si variojnë vlerësimet mesatare të Përdoruesve", fontsize=12, weight="bold")
    plt.xlabel("Vlerësimi Mesatar i dhënë nga Përdoruesi")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "3_user_rating_boxplot.png"), dpi=300)
    plt.close()

    # =================================================================
    # GRAFIKU 4: Korrelacioni midis Buxhetit dhe Fitimit Botëror (Scatter Plot)
    # =================================================================
    print("📊 Grafiku 4: Scatter plot Buxheti vs Fitimet...")
    df_fin = df_gold.filter(
        pl.col("budget").is_not_null()
        & pl.col("worldwide_gross_income").is_not_null()
    ).to_pandas()
    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        x="budget", y="worldwide_gross_income", data=df_fin, alpha=0.6, color="teal"
    )
    plt.title("Analizë Financiare: Lidhja midis Buxhetit dhe Fitimit Global ($)", fontsize=12, weight="bold")
    plt.xlabel("Buxheti i Filmit")
    plt.ylabel("Fitimet në mbarë Botën")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "4_budget_vs_revenue_scatter.png"), dpi=300)
    plt.close()

    # =================================================================
    # GRAFIKU 5: Top 10 Kompanitë e Prodhimit me më shumë Filma (Bar Chart)
    # =================================================================
    print("📊 Grafiku 5: Top kompanitë prodhuese...")
    df_prod = (
        df_gold.filter(pl.col("production_company").is_not_null())
        .group_by("production_company")
        .count()
        .sort("count", descending=True)
        .head(10)
        .to_pandas()
    )
    plt.figure(figsize=(12, 5))
    sns.barplot(
        x="count",
        y="production_company",
        data=df_prod,
        palette="viridis",
        hue="production_company",
        legend=False,
    )
    plt.title("Top 10 Kompanitë e Prodhimit me numrin më të madh të Filmave", fontsize=12, weight="bold")
    plt.xlabel("Numri Total i Filmave të Prodhuar")
    plt.ylabel("Kompania e Prodhimit")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "5_top_production_companies.png"), dpi=300)
    plt.close()

    # =================================================================
    # GRAFIKU 6: Trendi i Kohëzgjatjes Mesatare të Filmave ndër Vite (Line Plot)
    # =================================================================
    print("📊 Grafiku 6: Trendi i kohëzgjatjes së filmave ndër vite...")
    df_duration = (
        df_gold.filter(
            pl.col("year").is_not_null() & pl.col("duration").is_not_null()
        )
        .group_by("year")
        .agg(pl.col("duration").mean())
        .sort("year")
        .to_pandas()
    )
    plt.figure(figsize=(12, 5))
    sns.lineplot(
        x="year", y="duration", data=df_duration, color="crimson", linewidth=2.5
    )
    plt.title("Evolucioni i Filmit: Ndryshimi i Kohëzgjatjes Mesatare (Minuta) ndër Vite", fontsize=12, weight="bold")
    plt.xlabel("Viti i Prodhimit")
    plt.ylabel("Kohëzgjatja Mesatare (Minuta)")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "6_movie_duration_trend.png"), dpi=300)
    plt.close()

    print(f"\n🎉 [SUKSES] Të 6 grafikët u gjeneruan dhe u ruajtën te folderi:\n👉 {PLOTS_DIR}")


if __name__ == "__main__":
    gjenero_paketen_e_grafikeve()