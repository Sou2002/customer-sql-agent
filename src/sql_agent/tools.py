import psycopg2

from langchain.tools import tool

from src.utils.logger import get_logger
from src.utils.secrets import DATABASE_URL


logger = get_logger(__name__)


@tool
def execute_database_query(query: str, params=None) -> list[tuple]:
    """
    Execute a sql query against the `customer` database.
    Use this function for fetching customer records.

    Database Schema:

    Table: customer
    Columns:
    - customer_id (INTEGER, PRIMARY KEY)
    - name (TEXT)
    - gender (TEXT) (The values are in capitalize format)
    - location (TEXT) (The values are in capitalize format)
    
    Args:
        query (str):
            A valid sql query string.

        params (tuple | None, optional):
            A optional tuple of values to safely inject into the query.
            Provide this even for a single value, wrap it in a tuple: ("Value",)

    Returns:
        A list of matching customer records.

    Examples:
        ```
        {
            "query": "SELECT * FROM customers WHERE location=%s", 
            "params":("Kolkata",)
        }
        ```
    """
    logger.info(f"Query: {query}, Params: {params}")

    try:
        with psycopg2.connect(DATABASE_URL) as conn:
            with conn.cursor() as curr:
                curr.execute(query, params)

                if curr.description:
                    results = curr.fetchall()
                    return results

                return []

    except psycopg2.Error as e:
        logger.error(f"Database error: {e}")
        return []


all_tools = [
    execute_database_query
]

all_tools_by_name = {
    tool.name: tool for tool in all_tools
}
