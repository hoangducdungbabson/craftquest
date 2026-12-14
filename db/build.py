"""Rebuild the local database from the committed CSV files."""
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent
DB = ROOT / "database.duckdb"


def build():
    temporary = ROOT / "next.duckdb"
    temporary.unlink(missing_ok=True)
    with duckdb.connect(str(temporary)) as con:
        con.execute("""
            CREATE TABLE categories(category_id VARCHAR PRIMARY KEY, theme VARCHAR UNIQUE NOT NULL);
            CREATE TABLE artworks(artwork_id INTEGER PRIMARY KEY,
                category_id VARCHAR NOT NULL REFERENCES categories(category_id),
                title VARCHAR NOT NULL, origin VARCHAR NOT NULL, period VARCHAR NOT NULL,
                medium VARCHAR NOT NULL, record VARCHAR NOT NULL);
            CREATE TABLE workshop_activities(activity_id INTEGER PRIMARY KEY,
                category_id VARCHAR NOT NULL REFERENCES categories(category_id),
                activity VARCHAR UNIQUE NOT NULL, min_age INTEGER NOT NULL CHECK(min_age>=6),
                min_minutes INTEGER NOT NULL CHECK(min_minutes>=20),
                supplies VARCHAR NOT NULL, instructions VARCHAR NOT NULL);
            CREATE TABLE materials(id INTEGER PRIMARY KEY, item VARCHAR UNIQUE, unit VARCHAR, price DECIMAL(10,2) CHECK(price>=0));
            CREATE TABLE activity_materials(activity_id INTEGER REFERENCES workshop_activities(activity_id),
                material_id INTEGER REFERENCES materials(id), units INTEGER CHECK(units>0),
                share INTEGER CHECK(share>0), PRIMARY KEY(activity_id,material_id));
        """)
        for table, filename in [("categories","categories"), ("artworks","artworks"),
                                ("workshop_activities","activities"), ("materials","materials"), ("activity_materials","recipes")]:
            # Only fixed table names from the list above enter the SQL text.
            path = ROOT / "data" / (filename + ".csv")
            con.execute("INSERT INTO " + table + " SELECT * FROM read_csv(?, header=true, all_varchar=true)", [str(path)])
            print(table, con.execute("SELECT count(*) FROM " + table).fetchone()[0])
        print("After category join", con.execute("""
            SELECT count(*) FROM artworks JOIN categories USING(category_id)
        """).fetchone()[0])
        print("After activity join", con.execute("""
            SELECT count(*) FROM artworks JOIN categories USING(category_id)
            JOIN workshop_activities USING(category_id)
        """).fetchone()[0])
    temporary.replace(DB)


if __name__ == "__main__":
    build()
