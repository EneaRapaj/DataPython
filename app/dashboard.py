import os
import matplotlib.pyplot as plt
import polars as pl
import seaborn as sns

# Rrugëtimi i skedarit Gold
GOLD_PATH = r"C:\Users\Admin\Desktop\LeksionSeminar\DataPython\DetyreKursi\movie_etl_project\data\gold\imdb_movie_and_crew_data_gold.parquet"


def vizualizo_top_filmat_sipas_vitit():
    if not os.path.exists(GOLD_PATH):
        print(f"❌ Skedari Gold nuk u gjet në rrugëtimin: {GOLD_PATH}")
        return

    # 1. Lexojmë të dhënat Gold
    df = pl.read_parquet(GOLD_PATH)

    # Pastrojmë të dhënat nga vlerat NULL në kolonat kyçe
    df_clean = df.filter(
        pl.col("year").is_not_null() & pl.col("avg_vote").is_not_null()
    )

    # 2. Logjika: Gjejmë top 10 filmat me vlerësimin më të lartë për çdo vit
    # Përdorim window function të Polars për të renditur filmat brenda të njëjtit vit
    df_ranked = df_clean.with_columns(
        pl.col("avg_vote")
        .rank(method="dense", descending=True)
        .over("year")
        .alias("rank")
    ).filter(pl.col("rank") <= 10)

    # Marrja e një shembulli vizual: Pasi vitet mund të jenë të shumta,
    # po marrim Top 10 filmat më të mirë historikë të renditur sipas vitit për vizualizim të pastër
    top_10_global = (
        df_ranked.sort(["avg_vote", "year"], descending=[True, False])
        .head(10)
        .to_pandas()
    )

    # 3. Ndërtimi i Grafikut (Bar Chart / Histogram i vlerësimeve)
    plt.figure(figsize=(12, 6))
    sns.set_theme(style="whitegrid")

    # Krijojmë grafikun ku boshti X ka Titullin dhe Vitin, ndërsa boshti Y ka Vlerësimin
    top_10_global["Movie_Label"] = (
        top_10_global["MovieTitle"]
        + " ("
        + top_10_global["year"].astype(str)
        + ")"
    )

    ax = sns.barplot(
        x="avg_vote",
        y="Movie_Label",
        data=top_10_global,
        palette="viridis",
        hue="Movie_Label",
        legend=False,
    )

    # Dekorimi i grafikut
    plt.title(
        "Top 10 Filmat me Vlerësimin Më të Lartë (Sipas Vitit të Prodhimit)",
        fontsize=14,
        weight="bold",
        pad=15,
    )
    plt.xlabel("Vlerësimi Mesatar (IMDb Avg Vote)", fontsize=12)
    plt.ylabel("Filmi (Viti i Prodhimit)", fontsize=12)
    plt.xlim(0, 10)  # Vlerësimet shkojnë nga 0 në 10

    # Shtojmë vlerat numerike mbi çdo shtyllë grafiku
    for i in ax.containers:
        ax.bar_label(i, fmt="%.1f", padding=5, weight="bold")

    plt.tight_layout()

    # Ruajmë grafikun si imazh në folderin e projektit
    output_plot_dir = os.path.dirname(GOLD_PATH).replace("gold", "plots")
    os.makedirs(output_plot_dir, exist_ok=True)
    plot_save_path = os.path.join(output_plot_dir, "top_movies_per_year.png")
    plt.savefig(plot_save_path, dpi=300)

    # Shfaqim grafikun në ekran
    plt.show()
    print(f"📊 Grafiku u gjenerua dhe u ruajt me sukses në: {plot_save_path}")


if __name__ == "__main__":
    vizualizo_top_filmat_sipas_vitit()