import duckdb


def process_csv(con, file_path):
    print(f"Loading {file_path}")

    # Check if the main table 'car_inventory' already exists in the database. If not, create it.
    tables_result = con.execute("SHOW TABLES").fetchall()
    tables = [t[0] for t in tables_result]

    if 'car_inventory' not in tables:
        #QUALIFY uses to remove duplicate VINs inside the specific file.
        con.execute(f"""
                    CREATE TABLE car_inventory AS 
                    SELECT * FROM read_csv_auto('{file_path}')
                    QUALIFY ROW_NUMBER() OVER (PARTITION BY vin ORDER BY year DESC) = 1
                """)
        print("Created new car_inventory table.")

    else:
        # Create a temporary table for the new data and remove duplicates.
        con.execute(f"""
                    CREATE TEMP TABLE temp_cars AS 
                    SELECT * FROM read_csv_auto('{file_path}')
                    QUALIFY ROW_NUMBER() OVER (PARTITION BY vin ORDER BY year DESC) = 1
                """)
        # Get the list of columns from the main table and the new temp table 
        # to compare and add any missing columns to the main table.
        main_cols_info = con.execute("PRAGMA table_info(car_inventory)").fetchall()
        main_cols = [col[1] for col in main_cols_info]

        temp_cols_info = con.execute("PRAGMA table_info(temp_cars)").fetchall()
        
        # If the new CSV has a new column, we add it to the main table.
        for col in temp_cols_info:
            col_name = col[1]
            col_type = col[2]
            if col_name not in main_cols:
                con.execute(f"ALTER TABLE car_inventory ADD COLUMN {col_name} {col_type}")

        # Delete the old record from the main table if the same VIN appears in the new file.
        con.execute("DELETE FROM car_inventory WHERE vin IN (SELECT vin FROM temp_cars)")

        # 'BY NAME' ensures data goes to the right column even if the CSV column order is different.
        con.execute("INSERT INTO car_inventory BY NAME SELECT * FROM temp_cars")

        # Clean up memory by dropping the temporary table.
        con.execute("DROP TABLE temp_cars")
        print("Update completed.")


def main():
    # Connect to the DuckDB database (it creates the file if it's missing)
    con = duckdb.connect('vehicle_data.db')

    # Process all files sequentially.
    process_csv(con, 'data/cars_data_1.csv')
    process_csv(con, 'data/cars_data_2.csv')
    process_csv(con, 'data/cars_data_3.csv')

    # Close connection
    con.close()
    print("Finished data ingestion.")


if __name__ == "__main__":
    main()