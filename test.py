from tableauhyperapi import HyperProcess, Connection, Telemetry, TableName

hyper_path = "#TableauTemp_0vowqdj1wjcawm14d32sq0s9e46g.hyper"

# Use Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU directly
with HyperProcess(telemetry=Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU) as hyper:
    with Connection(endpoint=hyper.endpoint, database=hyper_path) as connection:
        schema_names = connection.catalog.get_schema_names()
        print("Schemas:", schema_names)

        for schema in schema_names:
            tables = connection.catalog.get_table_names(schema)
            print(f"\nTables in schema '{schema}':", tables)

            for table in tables:
                print(f"\n--- Columns in {table.name} ---")
                table_def = connection.catalog.get_table_definition(table)
                for col in table_def.columns:
                    print(f"{col.name} ({col.type})")

                # Optional: show first few rows
                result = connection.execute_query(f"SELECT * FROM {table.schema_name}.{table.name} LIMIT 5;")
                for row in result:
                    print(row)

with HyperProcess(telemetry=Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU) as hyper:
    with Connection(endpoint=hyper.endpoint, database=hyper_path) as conn:

        # Example: select all rows from orders table
        query = '''
        SELECT *
        FROM "Extract".
        LIMIT 10
        '''
        result = conn.execute_query(query)

        for row in result:
            print(row)