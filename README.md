# AGI-Inspired Desktop Intelligence Agent

A privacy-first, local-running AI assistant that handles email management, calendar scheduling, and task automation with web-enhanced intelligence.

## Problem Statement

Modern professionals interact daily with emails, documents, calendars, and messages across multiple platforms. While current AI tools can automate individual tasks, they often fail to:

- Work across different apps (email, calendar, documents)
- Retain context over time
- Learn from one task and apply it to another
- Plan and execute complex tasks autonomously
- Maintain user privacy

This project addresses these gaps by providing a privacy-first, AGI-inspired desktop intelligence agent that operates locally, understands natural language intent, reasons across multiple domains, and autonomously executes real-world desktop tasks.

## Core Capabilities

### Multi-Domain Intelligence

The system operates across multiple distinct domains:

- **Email and message understanding** (reading, summarization, reply drafting)
- **Document analysis** (PDF, DOCX, images, scanned files via OCR)
- **Scheduling and calendar management**
- **Multi-step workflow automation**

The same agent handles all domains without task-specific retraining.

### Natural Language to Autonomous Action

The system interprets free-form user commands such as:

> "Summarize this email and its attachments, extract deadlines, and draft a reply."

The agent will:

1. Infer user intent
2. Decompose goals into executable steps
3. Select and invoke appropriate tools
4. Execute actions autonomously
5. Provide clear feedback and results

### Knowledge Transfer and Generalization

The system reuses learned strategies across tasks:

- Applying deadline extraction logic from emails to contracts
- Reusing document summarization techniques for meeting notes
- Maintaining consistent communication style across platforms

### Contextual Memory and Continuity

The agent maintains:

- Short-term and optional long-term memory
- Understanding of contextual references ("it", "that email")
- Recall of recent documents, conversations, and actions
- Ability to modify or extend previously completed tasks intelligently

### Autonomous Planning and Execution

The system demonstrates:

- Goal planning
- Step-by-step execution
- Self-evaluation and error handling
- Graceful recovery from partial failures

**Example:** "Schedule a meeting and notify everyone on WhatsApp."

### Privacy-First Local Intelligence

By default, the system:

- Processes emails, documents, and messages locally
- Uses local language models (e.g., via Ollama)
- Stores embeddings and memory in local storage (SQLite, FAISS)
- Optional cloud services only with explicit user consent

### Web-Enhanced Intelligence with Linkup

**MAIN FEATURE:** The system leverages Linkup's agentic search API to enhance intelligence with real-time web knowledge.

**Intelligent Search Behavior:**

- Automatically detects when external knowledge is needed (e.g., unfamiliar company names, recent events, verification needs)
- Formulates effective search queries based on task context
- Chains multiple Linkup queries for comprehensive research
- Synthesizes information from multiple sources
- Maintains privacy by never sending sensitive personal data in search queries

**Example Use Cases:**

1. **"Draft a reply to this investor inquiry from Acme Corp"**
   - Agent uses Linkup to research Acme Corp's background, recent funding, and key personnel before drafting an informed response

2. **"Verify the statistics in this market report"**
   - Agent uses Linkup to fact-check claims and find authoritative sources

3. **"Prepare me for tomorrow's meeting with the XYZ team"**
   - Agent uses Linkup to research attendees and gather recent company news

## System Architecture

### Technology Stack

- **Backend:** Python with built-in HTTP server
- **Database:** SQLite for local data storage
- **LLM Integration:** Support for local models (Ollama) and Claude API
- **Web Search:** Linkup API integration
- **Frontend:** Pure HTML/CSS/JavaScript (no frameworks)

### Key Components

1. **IntelligenceAgent Class**
   - Core AI logic
   - Multi-domain reasoning
   - Natural language processing
   - Memory management

2. **Database Layer**
   - Email storage and retrieval
   - Calendar event management
   - Company research cache
   - Agent memory persistence

3. **Web Interface**
   - Clean, professional UI
   - Real-time updates
   - Natural language command input
   - Interactive calendar and email views

## Features

### Email Management

- Check and view all emails from local database
- Automatic email summarization
- Company research integration (via Linkup)
- Contextual email understanding
- Reply drafting assistance

### Calendar & Task Management

- Multi-month calendar view (2 months before and after current)
- Event highlighting
- Click-to-view task details
- To-do list integration
- Meeting scheduling

### Intelligence Features

- Natural language command processing
- Multi-domain task execution
- Contextual awareness
- Knowledge transfer across tasks
- Autonomous planning and execution

### Privacy & Security

- 100% local data processing
- SQLite database storage
- No cloud dependencies (optional)
- User-controlled data
- Privacy-preserving web search

## Installation

### Prerequisites

- Python 3.8 or higher
- No external dependencies required (uses Python standard library)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/agi-desktop-agent.git
cd agi-desktop-agent
```

2. Run the agent:
```bash
python agent.py
```

3. Open your browser and navigate to:
```
http://localhost:8000
```

### Optional: Linkup Integration

To enable web-enhanced intelligence:

1. Sign up for a Linkup API key at https://linkup.so
2. Set your API key as an environment variable:
```bash
export LINKUP_API_KEY="your-api-key-here"
```

### Optional: Local LLM Setup

For complete offline operation with local LLMs:

1. Install Ollama: https://ollama.ai
2. Pull a model:
```bash
ollama pull llama2
```

## Usage

### Dashboard

View summary statistics:
- Unread email count
- Upcoming events
- Pending tasks

### Email Inbox

1. Click "Check Emails" to load messages
2. Click "Summarize All with Company Research" to generate intelligent summaries
3. Each summary includes:
   - Company background (researched via Linkup)
   - Email summary
   - Key action items

### Calendar

1. Navigate through multiple months
2. Click on days with events to view tasks
3. See detailed task information with timing

### Natural Language Commands

Type commands in the command bar:

- "Summarize my emails and research the companies"
- "Show me my calendar for next week"
- "What tasks do I have tomorrow?"

## Evaluation Criteria

| Criteria | Description |
|----------|-------------|
| **Generality** | Effective performance across multiple domains |
| **Autonomy** | Minimal hard-coded task flows |
| **Reasoning Quality** | Logical, coherent, and explainable decisions |
| **Context Awareness** | Accurate use of memory and continuity |
| **Information Synthesis** | Effective use of Linkup to augment local knowledge with current web data |
| **Privacy and Security** | Local-first, user-controlled data |
| **Usability** | Practical, intuitive desktop experience |

## Project Structure

```
agi-desktop-agent/
├── agent.py                 # Main application file
├── agent_data.db           # SQLite database (auto-created)
├── README.md               # This file
├── requirements.txt        # Python dependencies
└── LICENSE                 # MIT License
```

## Development

### Adding New Capabilities

The modular design allows easy extension:

1. Add new database tables in `init_database()`
2. Create new API endpoints in `AgentHTTPHandler`
3. Implement business logic in `IntelligenceAgent` class
4. Update UI in the embedded HTML

### Database Schema

- **emails**: Email storage with metadata
- **calendar_events**: Task and event management
- **company_research**: Cached company information
- **agent_memory**: Contextual memory storage

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

MIT License - see LICENSE file for details

## Roadmap

- [ ] Linkup API integration for real-time web search
- [ ] Ollama integration for local LLM processing
- [ ] Document processing (PDF, DOCX, images)
- [ ] Multi-platform messaging integration
- [ ] Advanced workflow automation
- [ ] Voice command support
- [ ] Mobile companion app

## Support

For issues, questions, or suggestions:

- Open an issue on GitHub
- Contact: [your-email@example.com]

## Acknowledgments

Built with privacy and user control as core principles. Inspired by the goal of creating truly useful AI assistants that respect user data and operate transparently.

---

**Note:** This is a demonstration project showcasing AGI-inspired capabilities. For production use, additional security hardening and testing is recommended.
"# agi_desktop_agent" 
