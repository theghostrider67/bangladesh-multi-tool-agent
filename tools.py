import sqlite3
import pandas as pd
from langchain.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

def query_sqlite(db_path: str, query: str) -> str:
    """Safely executes SQL query against an SQLite database and formats results."""
    clean_q = query.strip().strip("`").replace("sql", "").strip()
    try:
        conn = sqlite3.connect(db_path)
        df = pd.read_sql_query(clean_q, conn)
        conn.close()
        if df.empty:
            return "No matching records found in the database."
        return df.head(15).to_markdown(index=False)
    except Exception as e:
        return f"Database query error: {str(e)}. Check table schema or SQL syntax."

# ----------------- DB TOOLS -----------------

@tool
def InstitutionsDBTool(sql_query: str) -> str:
    """Useful to query universities, colleges, schools, education boards,
    and government institutions in Bangladesh.
    Table name: institutions.
    Input must be a valid SQL query (e.g., SELECT * FROM institutions WHERE institute_name LIKE '%Dhaka%')."""
    return query_sqlite("institutions.db", sql_query)

@tool
def HospitalsDBTool(sql_query: str) -> str:
    """Useful to query hospitals, clinics, beds, doctors, facilities,
    and healthcare contact details across Bangladesh.
    Table name: hospitals.
    Input must be a valid SQL query (e.g., SELECT * FROM hospitals WHERE location LIKE '%Dhaka%')."""
    return query_sqlite("hospitals.db", sql_query)

@tool
def RestaurantsDBTool(sql_query: str) -> str:
    """Useful to query restaurant info in Bangladesh including names, cuisine, ratings,
    locations, and price ranges.
    Table name: restaurants.
    Input must be a valid SQL query (e.g., SELECT * FROM restaurants WHERE location LIKE '%Chittagong%')."""
    return query_sqlite("restaurants.db", sql_query)

# ----------------- WEB SEARCH TOOL -----------------

search_engine = DuckDuckGoSearchRun()

@tool
def WebSearchTool(query: str) -> str:
    """Useful for general knowledge, definitions, government policies,
    DGHS/UGC roles, and cultural context in Bangladesh."""
    try:
        return search_engine.run(query)
    except Exception as e:
        return f"Web search error: {str(e)}"