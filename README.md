# LangChain Basics

A collection of LangChain learning projects demonstrating basic AI agent, RAG, and tool calling capabilities. 

## 📚 Projects

### 1. Research Assistant 

An intelligent research assistant AI agent that can search the web, query Wikipedia, and save research findings. Built using LangChain's tool calling agents with structured output parsing.

**Features:**
- 🔍 **Web Search**: Uses DuckDuckGo to search the internet for real-time information
- 📖 **Wikipedia Integration**: Queries Wikipedia for authoritative information
- 💾 **Save Functionality**: Saves research findings to text files with timestamps
- 📊 **Structured Output**: Uses Pydantic models to ensure consistent, structured responses
- 🔧 **Tool Calling Agent**: Demonstrates LangChain's agent framework with multiple tools


### 2. Restaurant Reviews Q&A 

A RAG (Retrieval Augmented Generation) application that answers questions about restaurant reviews using vector embeddings and semantic search.

**Features:**
- 🔎 **Semantic Search**: Uses vector embeddings to find relevant reviews based on question meaning
- 💾 **Vector Database**: Stores restaurant reviews in ChromaDB for efficient retrieval
- 🤖 **Local LLM**: Uses Ollama with Llama 3.2 for answering questions
- 📊 **Metadata Filtering**: Reviews include ratings and dates for enhanced context
- 🔗 **LangChain Chains**: Demonstrates RAG pipeline with retrieval and generation

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- [Ollama](https://ollama.ai/) installed and running (for Restaurant Reviews project)
- API keys for OpenAI or Anthropic (for Research Assistant)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd langchain_turorials
   ```

2. **Install dependencies**
   
   Using `uv` (recommended):
   ```bash
   uv sync
   ```
   
   Or using `pip`:
   ```bash
   pip install -e .
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   # For Research Assistant (choose one)
   OPENAI_API_KEY=your_openai_api_key
   ANTHROPIC_API_KEY=your_anthropic_api_key
   ```

4. **Set up Ollama models** (for Restaurant Reviews)
   ```bash
   # Install required models
   ollama pull llama3.2
   ollama pull mxbai-embed-large
   ```

## 📖 Usage

### Research Assistant

Navigate to the research assistant directory and run:

```bash
cd research_assistant
python ai_agent.py
```

The agent will prompt you for a research query. It will:
1. Search the web and Wikipedia for information
2. Compile findings into a structured response
3. Optionally save results to a text file

**Example Query:**
```
What can i help you with? Tell me about quantum computing
```

### Restaurant Reviews Q&A

Navigate to the restaurant reviews directory and run:

```bash
cd restaurant_reviews
python main.py
```

The application will:
1. Load and index restaurant reviews (first run only)
2. Prompt you for questions about the reviews
3. Retrieve relevant reviews using semantic search
4. Generate answers based on the retrieved context

**Example Questions:**
```
Ask your question (q to quit): What are customers saying about the pizza?
Ask your question (q to quit): Which reviews mention good service?
Ask your question (q to quit): What are common complaints?
```
