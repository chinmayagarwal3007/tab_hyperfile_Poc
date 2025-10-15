# main_langgraph_flow.py
import asyncio
from tools.faiss_search_tool import FaissSearchTool
from tools.sql_executor_tool import SQLExecutorTool
from tools.llm_tool import GeminiTool
import os
#from dotenv import load_dotenv

# load_dotenv()
# DATABASE_URL = os.getenv("NEON_DB_URL")

# Initialize tools
brand_columns_tool = FaissSearchTool("brand_table_columns_index.faiss", "brand_table_columns_index.pkl")
calendar_columns_tool = FaissSearchTool("calendar_table_columns_index.faiss", "calendar_table_columns_index.pkl")
order_columns_tool = FaissSearchTool("order_table_columns_index.faiss", "order_table_columns_index.pkl")
sales_columns_tool = FaissSearchTool("sales_table_columns_index.faiss", "sales_table_columns_index.pkl")
relations_tool = FaissSearchTool("table_relations_index.faiss", "table_relations_index.pkl")
kpi_tool = FaissSearchTool("kpi_index.faiss", "kpi_index.pkl")
sql_tool = SQLExecutorTool()
llm_tool = GeminiTool(temperature=0)

async def run_query_flow(user_question):
    # 1️⃣ Retrieve context from FAISS indexes
    context_chunks = []
    context_chunks += brand_columns_tool.search(user_question, top_k=3)
    context_chunks += calendar_columns_tool.search(user_question, top_k=3)
    context_chunks += order_columns_tool.search(user_question, top_k=3)
    context_chunks += sales_columns_tool.search(user_question, top_k=3)
    context_chunks += relations_tool.search(user_question, top_k=5)
    context_chunks += kpi_tool.search(user_question, top_k=3)
    context = "\n".join(context_chunks)

    # print(context)
    # return

    # 2️⃣ Generate SQL using LLM
    sql_query = llm_tool.generate_sql(user_question, context)
    print("Generated SQL:", sql_query)

    # 3️⃣ Execute SQL on Neon
    query_result = await sql_tool.run_query(sql_query)
    print("Query Result:", query_result)

    # 4️⃣ Summarize results
    summary = llm_tool.summarize_result(user_question, query_result)
    print("Summary:", summary)


if __name__ == "__main__":
    question = "What is the total order value for brand_id 2 in September 2025?"
    asyncio.run(run_query_flow(question))
