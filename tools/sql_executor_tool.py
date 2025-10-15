# tools/sql_executor_tool.py
from tableauhyperapi import HyperProcess, Connection, Telemetry, TableName

hyper_path = "#TableauTemp_0vowqdj1wjcawm14d32sq0s9e46g.hyper"


class SQLExecutorTool:
    async def run_query(self, query):
        with HyperProcess(telemetry=Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU) as hyper:
            with Connection(endpoint=hyper.endpoint, database=hyper_path) as conn:

                # Example: select all rows from orders table
                query = f'''
                {query}
                '''
                result = conn.execute_query(query)

        return [row for row in result]





