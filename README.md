# SQL Chatbot with LangChain RAG

An intelligent SQL database chatbot powered by LangChain and OpenAI GPT-4o-mini that reads from SQLite databases to answer complex data queries with natural language processing. Features conversational memory, real-time chat interface built with Streamlit, and integrated data visualization dashboard.

## Features

- 💬 **Conversational AI**: Natural language queries to your database
- 🗄️ **SQL Agent**: Automatic SQL query generation using LangChain
- 🧠 **Memory**: Maintains conversation history for contextual responses
- 📊 **Data Visualization**: Interactive Plotly dashboards with Dash
- 🔐 **Secure**: Environment-based API key management
- ⚡ **Fast**: Real-time responses with streaming support

## Technologies

- **Python** - Core language
- **Streamlit** - Interactive web interface for chatbot
- **LangChain** - Agent framework and orchestration
- **OpenAI GPT-4o-mini** - LLM backbone
- **SQLAlchemy** - ORM and database abstraction
- **Dash + Plotly** - Data visualization dashboard
- **SQLite** - Database backend

## Project Structure

```
.
├── app.py                 # Main Streamlit chatbot application
├── dashboard.py           # Dash-based visualization dashboard
├── data.csv              # Main dataset (add from source)
├── dataset/              # Additional masked datasets
│   ├── Home_Issues_MASKED.csv
│   ├── Inventory_Data_STA_MASKED.csv
│   └── STA_Quality_Assessment_MASKED.csv
├── Task1.ipynb           # Exploratory data analysis notebook
├── Task2.ipynb           # Analysis notebook
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (git-ignored)
└── README.md             # This file
```

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/HebaYasin/ZainDatabaseAgentChatbot.git
cd ZainDatabaseAgentChatbot
```

### 2. Create a virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the project root:
```
OPENAI_API_KEY=your_openai_api_key_here
```

Get your OpenAI API key from: https://platform.openai.com/api-keys

### 5. Prepare your data
Place your CSV data files in the project root or `dataset/` folder.

## Data Setup

The project requires CSV data files that are too large for GitHub. These files are excluded from the repository:
- `data.csv` (150.64 MB)
- `dataset/Inventory_Data_STA_MASKED.csv` (188.02 MB)
- `dataset/Home_Issues_MASKED.csv`
- `dataset/STA_Quality_Assessment_MASKED.csv`

### Getting the Data

You need to obtain the CSV files separately and place them in the project directory:

1. **Option A: Use your own data**
   - Prepare your own CSV file and name it `data.csv`
   - Place it in the project root directory
   - (Optional) Place additional CSVs in the `dataset/` folder

2. **Option B: Request the masked datasets**
   - Contact the repository owner for the original data files
   - Place them in the appropriate directories
   - Ensure the main dataset is named `data.csv` in the root

Once files are in place:
```
.
├── data.csv                           # Required - main dataset
├── dataset/
│   ├── Home_Issues_MASKED.csv        # Optional
│   ├── Inventory_Data_STA_MASKED.csv # Optional
│   └── STA_Quality_Assessment_MASKED.csv # Optional
└── ... (other project files)
```



### Run the Chatbot
```bash
streamlit run app.py
```
Then open your browser to `http://localhost:8501`

### Run the Dashboard
```bash
python dashboard.py
```
Then open your browser to `http://localhost:8050`

## How It Works

1. **Data Loading**: Your CSV data is automatically converted to SQLite database
2. **Agent Initialization**: LangChain SQL Agent is created with database toolkit
3. **Query Processing**: User questions are processed by GPT-4o-mini
4. **SQL Generation**: Agent generates and executes appropriate SQL queries
5. **Response**: Results are formatted and displayed with conversation history

## Example Queries

- "Show me the total number of devices by status"
- "What is the average uplink rate for each severity level?"
- "List all issues from the last 7 days"
- "Compare Wi-Fi usage between different access modes"

## Configuration

### LangChain Agent Settings (in `app.py`)
- **Model**: GPT-4o-mini
- **Temperature**: 0 (deterministic responses)
- **Agent Type**: openai-tools
- **Memory**: ConversationBufferMemory

### Database
- **Type**: SQLite
- **File**: `devices.db` (auto-generated)
- **Auto-refresh**: On each app reload

## Troubleshooting

### API Key Issues
- Ensure `.env` file exists in project root
- Check OpenAI API key is valid and has sufficient credits
- Verify `python-dotenv` is installed

### Database Errors
- Ensure CSV files are in the working directory
- Check CSV file format and encoding
- Clear `devices.db` and restart app

### Streamlit Issues
- Clear browser cache
- Run: `streamlit run app.py --logger.level=debug`

## Dependencies

Key packages:
- `streamlit` - Web UI
- `langchain` - Agent framework
- `langchain-openai` - OpenAI integration
- `langchain-community` - SQL tools
- `sqlalchemy` - Database abstraction
- `pandas` - Data processing
- `plotly` - Visualization
- `dash` - Dashboard framework

See `requirements.txt` for full list.

## Performance Notes

- Initial load creates SQLite database from CSV (~30-60s depending on file size)
- LLM calls may take 5-15s depending on OpenAI API response time
- Large datasets (>500MB) may need query optimization

## Future Improvements

- [ ] Add support for multiple database backends (PostgreSQL, MySQL)
- [ ] Implement result caching for common queries
- [ ] Add query explanation feature
- [ ] Support for data export/reporting
- [ ] Advanced analytics with statistical models

## License

MIT License - See LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Contact

For questions or support, please open an issue on GitHub.

---

**Built with ❤️ for intelligent data exploration**
