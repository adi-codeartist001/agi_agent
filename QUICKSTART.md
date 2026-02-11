# Quick Start Guide

## Get Started in 3 Steps

### 1. Download and Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/agi-desktop-agent.git
cd agi-desktop-agent

# No installation needed - uses Python standard library only!
```

### 2. Run the Application

```bash
python agent.py
```

You should see:
```
============================================================
AGI-Inspired Desktop Intelligence Agent
============================================================
Server running at: http://localhost:8000
Database location: /path/to/agent_data.db

Press Ctrl+C to stop the server
============================================================
```

### 3. Open in Browser

Navigate to: `http://localhost:8000`

## First Steps

### Dashboard
- View your email, event, and task statistics
- See privacy information

### Email Inbox
1. Click "Check Emails" to load messages
2. Click "Summarize All with Company Research"
3. See intelligent summaries with company background

### Calendar
1. View multi-month calendar
2. Click on highlighted days to see tasks
3. View detailed to-do lists

### Natural Language Commands
Try typing in the command bar:
- "Summarize my emails and research the companies"
- "Show me my calendar"
- "What tasks do I have upcoming?"

## Sample Data

The application comes pre-loaded with sample data:

- 4 sample emails from different companies
- Calendar events for the next 2 months
- Company research data

## Customizing Data

Edit `agent.py` and modify the `seed_sample_data()` method to:
- Add your own emails
- Update calendar events
- Add company information

## Features to Explore

1. **Email Management**: View and summarize emails
2. **Company Research**: Automatic company background lookup
3. **Calendar View**: Multi-month view with event highlighting
4. **Task Lists**: Click calendar days to see detailed tasks
5. **Natural Language**: Command bar for conversational interaction

## Next Steps

- Integrate Linkup API for live web search
- Connect to your actual email via IMAP
- Add document processing capabilities
- Set up Ollama for local LLM processing

## Troubleshooting

**Port already in use?**
```bash
# Change the port in agent.py:
# run_server(port=8080)  # Use a different port
```

**Database issues?**
```bash
# Delete and recreate:
rm agent_data.db
python agent.py  # Will recreate with sample data
```

**Browser not loading?**
- Make sure you're using `http://localhost:8000` not `https://`
- Try a different browser
- Check firewall settings

## Support

Questions? Open an issue on GitHub or check the full README.md
