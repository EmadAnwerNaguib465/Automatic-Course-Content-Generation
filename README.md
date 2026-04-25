# 🎓 AI Course Content Generation Pipeline

An advanced agentic pipeline built with **LangGraph** and **LangChain** to automatically generate comprehensive course materials (Syllabus, Notes, Slides, Quizzes, and Labs) with a conversational AI assistant.

## 🚀 Features
- **Multi-Agent Orchestration**: Specialized agents for curriculum design, content writing, assessment, and review.
- **Conversational Memory**: A built-in Chat Assistant that remembers generated content and session history.
- **Local & Cloud LLMs**: Seamlessly toggle between **Google Gemini** and local models via **Ollama** (e.g., Qwen, Llama).
- **Interactive UI**: Modern Gradio interface with real-time streaming and session management.
- **Visual Workflow**: Visualize the agentic graph structure directly from the code.

## 🛠️ Technology Stack
- **Framework**: LangGraph, LangChain
- **LLMs**: Google Gemini Flash / Ollama (Local)
- **UI**: Gradio
- **Tracing**: LangSmith (Optional)
- **Environment**: Python 3.10+

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/course-ai-pipeline.git
   cd course-ai-pipeline
   ```

2. **Set up Virtual Environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**:
   - Copy the example file: `cp .env.example .env` (On Windows: `copy .env.example .env`)
   - Edit `.env` and add your `GOOGLE_API_KEY` or configure your local `OLLAMA` settings.

## 🎮 Usage

### Running the Web Interface
```bash
python main.py
```
Open your browser and navigate to `http://127.0.0.1:7860`.

### Visualizing the Agent Graph
To see how the agents interact:
```bash
python visualize_graph.py
```

## 🏗️ Architecture
The pipeline follows a sequential graph with a conditional router:
```mermaid
graph TD
    START((Start)) --> router{Router}
    router -- "New Course" --> syllabus[Syllabus Agent]
    router -- "Chat Message" --> chat[Chat Agent]
    
    syllabus --> notes[Notes Agent]
    notes --> slides[Slides Agent]
    slides --> quizzes[Quiz Agent]
    quizzes --> labs[Lab Agent]
    labs --> reviewer[Reviewer Agent]
    
    reviewer --> END((End))
    chat --> END((End))
```

## 🛡️ Security
This project uses `.env` files for security. **Never** commit your `.env` file to version control. Use `.env.example` as a template for others.

## 📜 License
MIT License. Feel free to use and contribute!
