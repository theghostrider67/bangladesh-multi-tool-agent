# 🇧🇩 Multi-Tool AI Agent for Bangladesh

An intelligent AI Agent built with **LangChain** and **Google Gemini** that routes queries dynamically between domain-specific SQLite databases (Institutions, Hospitals, Restaurants) and a real-time Web Search engine for general knowledge and government policies.

---

## 🏗️ Architecture & Features

- **Task 1: Automated SQLite ETL Pipeline (`data_prep.py`)**  
  Ingests datasets from HuggingFace, cleans and normalizes schemas, and writes to:
  - `institutions.db` (Table: `institutions`)
  - `hospitals.db` (Table: `hospitals`)
  - `restaurants.db` (Table: `restaurants`)

- **Task 2: Database Tools (`tools.py`)**  
  - `InstitutionsDBTool`: Dynamic SQL queries on universities, colleges, schools, and education boards.
  - `HospitalsDBTool`: Retrieves hospitals, bed counts, medical staff, and healthcare facilities.
  - `RestaurantsDBTool`: Queries restaurants by cuisine, location, and rating.

- **Task 3: Web Search Tool (`tools.py`)**  
  - `WebSearchTool`: DuckDuckGo search integration for national policies, definitions, government mandates, and broader context.

- **Task 4: Main LangChain Agent (`agent.py`)**  
  - Tool-calling agent powered by `gemini-2.5-flash` with dynamic query inspection and zero-shot tool routing.

---

## 🚀 Setup & Execution

### 1. Install Dependencies
```bash
pip install langchain langchain-classic langchain-google-genai ddgs pandas datasets tabulate python-dotenv
## Run in Colab

[Open the notebook](https://colab.research.google.com/github/theghostrider67/bangladesh-multi-tool-agent/blob/main/project.ipynb) in a fresh runtime and run the cells in order. Enter your own Google API key at the masked prompt. API usage may incur charges. Clear outputs before sharing.
