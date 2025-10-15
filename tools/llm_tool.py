# tools/llm_tool.py
import os
import re
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

class GeminiTool:
    """
    LLM wrapper using LangChain + Gemini 2.0 (Flash)
    Cleans SQL output and converts some SQLite-style functions to Postgres.
    """

    def __init__(self, temperature=0):
        # Set API key from environment
        os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY")
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            temperature=temperature,
            client_options={"api_key": os.environ["GOOGLE_API_KEY"]}
        )

    def _clean_sql(self, sql_text: str) -> str:
        """Remove Markdown fences and adjust SQLite functions to Postgres."""
        # Remove ```sql or ``` fences
        sql_text = re.sub(r"```(sql)?", "", sql_text, flags=re.IGNORECASE).strip()
        # Replace SQLite strftime with Postgres EXTRACT
        sql_text = sql_text.replace("strftime('%m', order_date)", "EXTRACT(MONTH FROM order_date)")
        return sql_text

    def generate_sql(self, user_question: str, context: str) -> str:
        """Generate SQL from user question and context, cleaned for Postgres."""
        prompt = f"""
You are an expert in generating SQL queries for PostgreSQL from database metadata.

Context (including table columns, names exactly as they are in DB):
{context}

User Question:
{user_question}

Also one important thing always wrap schema and table name in double quotes like "Extract"."orders.csv_863823FC3E8F4A00BCCA28FE3F69EFA5"
ex query should be like:
SELECT *
FROM "Extract"."orders.csv_863823FC3E8F4A00BCCA28FE3F69EFA5"
LIMIT 10;

Return only a syntactically correct PostgreSQL SQL query. Use the exact column names from the schema provided. Do NOT include any Markdown formatting.
"""

        raw_sql = self.llm.predict(prompt)
        return self._clean_sql(raw_sql)

    def summarize_result(self, user_question: str, query_result: str) -> str:
        prompt = f"""
You are an expert in summarizing database query results.

User Question:
{user_question}

Query Result:
{query_result}

Return a short, human-readable summary.
"""
        return self.llm.predict(prompt)
