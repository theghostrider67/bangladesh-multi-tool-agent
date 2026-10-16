# 🇧🇩 Multi-Tool AI Agent for Bangladesh

An intelligent AI Agent built with **LangChain** and **Google Gemini** that routes queries dynamically between domain-specific SQLite databases (Institutions, Hospitals, Restaurants) and a real-time Web Search engine for general knowledge and government policies.

---

## 🏗️ Architecture & Features
- **Task 1: Automated SQLite ETL Pipeline (`data_prep.py`)**  
  Ingests datasets from HuggingFace, normalizes schemas, and writes to:
  - `institutions.db` (Table: `institutions`)
  - `hospitals.db` (Table: `hospitals`)
  - `restaurants.db` (Table: `restaurants`)
- **Task 2: Database Tools (`tools.py`)**  
  - `InstitutionsDBTool`: Dynamic SQL queries on universities, colleges, and boards.
  - `HospitalsDBTool`: Retrieves hospitals, bed counts, and healthcare centers.
  - `RestaurantsDBTool`: Queries restaurants by cuisine, location, and rating.
- **Task 3: Web Search Tool (`tools.py`)**  
  - `WebSearchTool`: DuckDuckGo integration for definitions, context, and policies.
- **Task 4: Main LangChain Agent (`agent.py`)**  
  - Tool-calling agent powered by `gemini-2.5-flash` with automatic routing.

---

## 🚀 Setup & Execution

### 1. Install Dependencies
```bash
pip install langchain langchain-classic langchain-google-genai ddgs pandas datasets tabulate python-dotenv