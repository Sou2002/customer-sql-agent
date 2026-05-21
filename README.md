# Customer SQL Agent

A FastAPI service that uses a Groq-powered language model plus a SQL tool to answer customer-related queries from a PostgreSQL database.

## Features

- `POST /chat` endpoint for conversational customer queries
- Uses a language model (`openai/gpt-oss-20b` via `langchain-groq`)
- Executes SQL queries through a tool when customer data is requested
- Loads database and Groq credentials from environment variables

## Requirements

- Python 3.12 or later
- PostgreSQL database for customer data
- Groq API key

## Project layout

- `main.py` — FastAPI application entry point
- `src/api/routes.py` — `/chat` route definition
- `src/sql_agent/` — agent graph, prompts, tool and model wiring
- `src/utils/secrets.py` — loads `.env` variables
- `db/customer.sql` — sample schema and seed data

## Setup

1. Clone the repository and navigate into it:

   ```bash
   cd customer-sql-agent
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Upgrade `pip` and install dependencies:

   ```bash
   python3 -m pip install --upgrade pip
   python3 -m pip install .
   ```

4. Create a `.env` file in the project root with the required settings or rename the `.env.example` to `.env`:

   ```env
   DATABASE_URL=postgresql://USER:PASSWORD@HOST:PORT/DATABASE
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. Prepare the PostgreSQL database.
   - Use `db/customer.sql` to create the `customer` table and insert sample data.

## Running the service

Run the FastAPI application with Python:

#### For Windows:
```bash
python main.py
```

#### For Linux/MacOS:
```bash
python3 main.py
```

The app will start on `http://localhost:8000`.

## API usage

### POST /chat

Send a JSON request with a user message.

Example:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Find customers in Mumbai"}'
```

Example response:

```json
{
  "response": "..."
}
```

## Built-in documentation

Once the server is running, open:

- `http://localhost:8000/docs` — interactive Swagger UI
- `http://localhost:8000/redoc` — Redoc API docs

## Notes

- The model is configured in `src/sql_agent/chat_model_service.py`.
- The SQL tool is defined in `src/sql_agent/tools.py` and uses `DATABASE_URL`.
- The conversation route uses `src/api/routes.py` and returns the final agent response.

## Troubleshooting

- If the service cannot connect to Postgres, verify `DATABASE_URL` is correct.
- If the model fails, verify `GROQ_API_KEY` is set and valid.
- If `uvicorn` is not installed, ensure dependencies are installed in the active virtual environment.

