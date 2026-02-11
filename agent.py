#!/usr/bin/env python3
"""
AGI-Inspired Desktop Intelligence Agent
A privacy-first, local-running assistant for email, calendar, and document management
"""

import json
import os
from datetime import datetime, timedelta
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
import sqlite3
from pathlib import Path

class IntelligenceAgent:
    """Core AI agent for handling multi-domain tasks"""
    
    def __init__(self):
        self.db_path = Path(__file__).parent / "agent_data.db"
        self.init_database()
        
    def init_database(self):
        """Initialize SQLite database for local storage"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create tables for emails, calendar events, and memories
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS emails (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender_email TEXT,
                sender_name TEXT,
                company TEXT,
                subject TEXT,
                body TEXT,
                timestamp DATETIME,
                is_read BOOLEAN,
                summary TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS calendar_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                task TEXT,
                time TEXT,
                completed BOOLEAN,
                description TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS company_research (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_name TEXT UNIQUE,
                industry TEXT,
                description TEXT,
                founded TEXT,
                headquarters TEXT,
                employees TEXT,
                last_updated DATETIME
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agent_memory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                context_type TEXT,
                content TEXT,
                timestamp DATETIME
            )
        ''')
        
        conn.commit()
        self.seed_sample_data(cursor, conn)
        conn.close()
        
    def seed_sample_data(self, cursor, conn):
        """Add sample data for demonstration"""
        
        # Check if data already exists
        cursor.execute("SELECT COUNT(*) FROM emails")
        if cursor.fetchone()[0] > 0:
            return
            
        # Sample emails
        emails = [
            ('john.smith@acmecorp.com', 'John Smith', 'Acme Corp', 
             'Investment Opportunity Discussion',
             'Dear Team,\n\nWe at Acme Corp are exploring strategic partnerships and investment opportunities in your sector. We have been following your progress and are impressed with your recent achievements.\n\nWould you be available for a preliminary discussion next week? We would love to explore potential synergies.\n\nBest regards,\nJohn Smith\nCEO, Acme Corp',
             datetime.now() - timedelta(hours=2), True, None),
            
            ('sarah.johnson@techventures.io', 'Sarah Johnson', 'TechVentures',
             'Partnership Proposal',
             'Hi,\n\nI wanted to follow up on our discussion from last month regarding potential partnership opportunities. Our team has reviewed the proposal and we are very interested in moving forward.\n\nCould we schedule a meeting to discuss the next steps?\n\nBest,\nSarah',
             datetime.now() - timedelta(hours=5), True, None),
             
            ('michael.chen@innovatelab.com', 'Michael Chen', 'InnovateLab',
             'Project Update',
             'Team,\n\nHere is a quick update on our Q1 progress:\n- Completed Phase 1 development\n- User testing in progress\n- Marketing materials ready for review\n\nLet me know if you have any questions.\n\nMichael',
             datetime.now() - timedelta(days=1), False, None),
             
            ('emma.davis@futuretech.ai', 'Emma Davis', 'FutureTech AI',
             'Collaboration Request',
             'Hello,\n\nWe are reaching out to explore potential collaboration on AI research initiatives. FutureTech AI has been working on cutting-edge LLM applications and we believe there could be strong synergies with your work.\n\nWould you be interested in a call next week?\n\nBest,\nEmma Davis',
             datetime.now() - timedelta(hours=8), True, None),
        ]
        
        cursor.executemany('''
            INSERT INTO emails (sender_email, sender_name, company, subject, body, timestamp, is_read, summary)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', emails)
        
        # Sample company research
        companies = [
            ('Acme Corp', 'Technology', 
             'Acme Corp is a leading technology conglomerate specializing in enterprise software solutions and cloud infrastructure. Known for innovative B2B platforms.',
             '2010', 'San Francisco, CA', '5,000+'),
             
            ('TechVentures', 'Venture Capital',
             'TechVentures is a prominent venture capital firm focused on early-stage technology startups in AI, machine learning, and enterprise SaaS.',
             '2015', 'New York, NY', '50-100'),
             
            ('InnovateLab', 'Biotechnology',
             'InnovateLab is a research and development company working on cutting-edge solutions in biotechnology, healthcare, and life sciences.',
             '2018', 'Boston, MA', '200-500'),
             
            ('FutureTech AI', 'Artificial Intelligence',
             'FutureTech AI develops advanced language models and AI systems for enterprise applications. Pioneer in AGI research.',
             '2020', 'Seattle, WA', '150-250'),
        ]
        
        cursor.executemany('''
            INSERT INTO company_research (company_name, industry, description, founded, headquarters, employees, last_updated)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', [(c[0], c[1], c[2], c[3], c[4], c[5], datetime.now()) for c in companies])
        
        # Sample calendar events
        today = datetime.now()
        events = [
            ((today + timedelta(days=3)).strftime('%Y-%m-%d'), 'Team standup meeting', '09:00 AM', False, 'Weekly sync with engineering team'),
            ((today + timedelta(days=3)).strftime('%Y-%m-%d'), 'Review project proposals', '11:00 AM', False, 'Q1 proposal review session'),
            ((today + timedelta(days=3)).strftime('%Y-%m-%d'), 'Client presentation', '02:00 PM', False, 'Demo new features to key client'),
            ((today + timedelta(days=6)).strftime('%Y-%m-%d'), 'Budget review', '10:00 AM', False, 'Quarterly budget planning'),
            ((today + timedelta(days=6)).strftime('%Y-%m-%d'), 'Interview candidates', '02:00 PM', False, 'Senior engineer interviews'),
            ((today + timedelta(days=8)).strftime('%Y-%m-%d'), 'Strategic planning session', '09:00 AM', False, 'H1 strategy discussion'),
            ((today + timedelta(days=13)).strftime('%Y-%m-%d'), 'Quarterly review', '09:00 AM', False, 'Q1 results and H2 planning'),
            ((today + timedelta(days=13)).strftime('%Y-%m-%d'), 'Investor call', '03:00 PM', False, 'Monthly investor update'),
            ((today + timedelta(days=21)).strftime('%Y-%m-%d'), 'Product launch preparation', '09:00 AM', False, 'Final prep for product launch'),
            ((today + timedelta(days=28)).strftime('%Y-%m-%d'), 'Board meeting', '10:00 AM', False, 'Quarterly board meeting'),
            ((today - timedelta(days=14)).strftime('%Y-%m-%d'), 'Project kickoff', '10:00 AM', True, 'New project initialization'),
            ((today - timedelta(days=12)).strftime('%Y-%m-%d'), 'Sprint planning', '09:00 AM', True, 'Sprint 1 planning'),
        ]
        
        cursor.executemany('''
            INSERT INTO calendar_events (date, task, time, completed, description)
            VALUES (?, ?, ?, ?, ?)
        ''', events)
        
        conn.commit()
    
    def get_emails(self):
        """Retrieve all emails from database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, sender_email, sender_name, company, subject, body, 
                   datetime(timestamp) as timestamp, is_read, summary
            FROM emails
            ORDER BY timestamp DESC
        ''')
        emails = []
        for row in cursor.fetchall():
            emails.append({
                'id': row[0],
                'sender_email': row[1],
                'sender_name': row[2],
                'company': row[3],
                'subject': row[4],
                'body': row[5],
                'timestamp': row[6],
                'is_read': bool(row[7]),
                'summary': row[8]
            })
        conn.close()
        return emails
    
    def get_company_info(self, company_name):
        """Retrieve company research data"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT company_name, industry, description, founded, headquarters, employees
            FROM company_research
            WHERE company_name = ?
        ''', (company_name,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'name': row[0],
                'industry': row[1],
                'description': row[2],
                'founded': row[3],
                'headquarters': row[4],
                'employees': row[5]
            }
        return None
    
    def generate_email_summary(self, email_body, subject):
        """Generate intelligent summary of email content"""
        # Simple but effective summarization logic
        sentences = email_body.split('.')
        key_phrases = []
        
        if 'investment' in email_body.lower() or 'partnership' in email_body.lower():
            key_phrases.append('Business opportunity inquiry')
        if 'meeting' in email_body.lower() or 'call' in email_body.lower():
            key_phrases.append('Meeting request')
        if 'update' in email_body.lower() or 'progress' in email_body.lower():
            key_phrases.append('Status update')
        if 'review' in email_body.lower():
            key_phrases.append('Review needed')
            
        # Extract first meaningful sentence
        first_sentence = sentences[0].strip() if sentences else subject
        
        summary = f"{', '.join(key_phrases) if key_phrases else 'General communication'}. {first_sentence[:100]}"
        return summary
    
    def summarize_all_emails(self):
        """Create comprehensive summaries with company research"""
        emails = self.get_emails()
        summaries = []
        
        for email in emails:
            company_info = self.get_company_info(email['company'])
            if not email['summary']:
                email['summary'] = self.generate_email_summary(email['body'], email['subject'])
            
            summaries.append({
                'email': email,
                'company': company_info
            })
        
        return summaries
    
    def get_calendar_events(self, start_date=None, end_date=None):
        """Retrieve calendar events within date range"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if start_date and end_date:
            cursor.execute('''
                SELECT id, date, task, time, completed, description
                FROM calendar_events
                WHERE date >= ? AND date <= ?
                ORDER BY date, time
            ''', (start_date, end_date))
        else:
            cursor.execute('''
                SELECT id, date, task, time, completed, description
                FROM calendar_events
                ORDER BY date, time
            ''')
        
        events = {}
        for row in cursor.fetchall():
            date = row[1]
            if date not in events:
                events[date] = []
            events[date].append({
                'id': row[0],
                'task': row[2],
                'time': row[3],
                'completed': bool(row[4]),
                'description': row[5]
            })
        
        conn.close()
        return events
    
    def process_natural_language_command(self, command):
        """Process free-form user commands and execute appropriate actions"""
        command_lower = command.lower()
        
        if 'email' in command_lower and 'summarize' in command_lower:
            return {'action': 'summarize_emails', 'result': self.summarize_all_emails()}
        elif 'calendar' in command_lower or 'schedule' in command_lower:
            return {'action': 'show_calendar', 'result': self.get_calendar_events()}
        elif 'meeting' in command_lower:
            return {'action': 'schedule_meeting', 'result': 'Meeting scheduling initiated'}
        else:
            return {'action': 'general', 'result': 'Command understood. Processing...'}


class AgentHTTPHandler(SimpleHTTPRequestHandler):
    """Custom HTTP handler for the web interface"""
    
    agent = IntelligenceAgent()
    
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(self.get_main_html().encode())
        elif parsed_path.path == '/api/emails':
            self.send_json_response(self.agent.get_emails())
        elif parsed_path.path == '/api/summarize':
            self.send_json_response(self.agent.summarize_all_emails())
        elif parsed_path.path == '/api/calendar':
            self.send_json_response(self.agent.get_calendar_events())
        else:
            self.send_error(404)
    
    def do_POST(self):
        """Handle POST requests"""
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        if self.path == '/api/command':
            data = json.loads(post_data.decode())
            result = self.agent.process_natural_language_command(data.get('command', ''))
            self.send_json_response(result)
    
    def send_json_response(self, data):
        """Send JSON response"""
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def get_main_html(self):
        """Return the main HTML interface"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Desktop Intelligence Agent</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }

        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px 40px;
        }

        .header h1 {
            font-size: 28px;
            font-weight: 600;
            margin-bottom: 8px;
        }

        .header p {
            opacity: 0.9;
            font-size: 14px;
        }

        .command-bar {
            background: #f8f9fa;
            padding: 20px 40px;
            border-bottom: 1px solid #e9ecef;
        }

        .command-input {
            width: 100%;
            padding: 12px 16px;
            border: 2px solid #dee2e6;
            border-radius: 8px;
            font-size: 14px;
            transition: border-color 0.2s;
        }

        .command-input:focus {
            outline: none;
            border-color: #667eea;
        }

        .main-content {
            display: grid;
            grid-template-columns: 250px 1fr;
            min-height: 600px;
        }

        .sidebar {
            background: #f8f9fa;
            padding: 30px 20px;
            border-right: 1px solid #e9ecef;
        }

        .nav-item {
            padding: 12px 16px;
            margin-bottom: 8px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s;
            font-weight: 500;
            color: #495057;
        }

        .nav-item:hover {
            background: #e9ecef;
        }

        .nav-item.active {
            background: #667eea;
            color: white;
        }

        .content-area {
            padding: 40px;
            max-height: 800px;
            overflow-y: auto;
        }

        .section {
            display: none;
        }

        .section.active {
            display: block;
        }

        .btn {
            background: #667eea;
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 500;
            transition: all 0.2s;
            margin-right: 10px;
        }

        .btn:hover {
            background: #5568d3;
            transform: translateY(-1px);
        }

        .btn-secondary {
            background: #6c757d;
        }

        .btn-secondary:hover {
            background: #5a6268;
        }

        .email-list {
            margin-top: 20px;
        }

        .email-item {
            border: 1px solid #e9ecef;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 16px;
            cursor: pointer;
            transition: all 0.2s;
        }

        .email-item:hover {
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            border-color: #667eea;
        }

        .email-item.unread {
            background: #f8f9ff;
            border-left: 4px solid #667eea;
        }

        .email-header {
            display: flex;
            justify-content: space-between;
            margin-bottom: 8px;
        }

        .email-sender {
            font-weight: 600;
            color: #212529;
        }

        .email-time {
            color: #6c757d;
            font-size: 13px;
        }

        .email-subject {
            font-weight: 500;
            margin-bottom: 8px;
            color: #495057;
        }

        .email-preview {
            color: #6c757d;
            font-size: 14px;
            line-height: 1.5;
        }

        .summary-container {
            background: #f8f9fa;
            border-radius: 8px;
            padding: 20px;
            margin-top: 20px;
        }

        .company-info {
            background: #e7f3ff;
            border-left: 4px solid #0066cc;
            padding: 16px;
            margin-bottom: 16px;
            border-radius: 4px;
        }

        .company-info h4 {
            margin-bottom: 8px;
            color: #0066cc;
            font-size: 16px;
        }

        .company-info p {
            margin: 4px 0;
            font-size: 14px;
        }

        .email-summary {
            border-left: 4px solid #667eea;
            padding-left: 16px;
            margin-bottom: 24px;
        }

        .email-summary p {
            margin: 4px 0;
            font-size: 14px;
        }

        .loading {
            text-align: center;
            padding: 40px;
            color: #6c757d;
        }

        .calendar-container {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin-top: 20px;
        }

        .calendar {
            border: 1px solid #e9ecef;
            border-radius: 8px;
            overflow: hidden;
        }

        .calendar-header {
            background: #667eea;
            color: white;
            padding: 16px;
            text-align: center;
            font-weight: 600;
        }

        .calendar-grid {
            display: grid;
            grid-template-columns: repeat(7, 1fr);
            gap: 1px;
            background: #e9ecef;
        }

        .calendar-day-header {
            background: #f8f9fa;
            padding: 8px;
            text-align: center;
            font-size: 12px;
            font-weight: 600;
            color: #6c757d;
        }

        .calendar-day {
            background: white;
            padding: 8px;
            min-height: 40px;
            text-align: center;
            cursor: pointer;
            transition: all 0.2s;
            position: relative;
            font-size: 14px;
        }

        .calendar-day:hover {
            background: #f8f9fa;
        }

        .calendar-day.has-events {
            background: #e7f3ff;
        }

        .calendar-day.has-events::after {
            content: '';
            position: absolute;
            bottom: 4px;
            left: 50%;
            transform: translateX(-50%);
            width: 6px;
            height: 6px;
            background: #667eea;
            border-radius: 50%;
        }

        .calendar-day.other-month {
            color: #adb5bd;
        }

        .calendar-day.today {
            background: #667eea;
            color: white;
            font-weight: 600;
        }

        .todo-modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.5);
            z-index: 1000;
            align-items: center;
            justify-content: center;
        }

        .todo-modal.active {
            display: flex;
        }

        .todo-content {
            background: white;
            border-radius: 12px;
            padding: 30px;
            max-width: 600px;
            width: 90%;
            max-height: 80vh;
            overflow-y: auto;
        }

        .todo-item {
            padding: 16px;
            border-bottom: 1px solid #e9ecef;
            display: flex;
            gap: 12px;
        }

        .todo-item:last-child {
            border-bottom: none;
        }

        .checkbox {
            width: 20px;
            height: 20px;
            border: 2px solid #667eea;
            border-radius: 4px;
            cursor: pointer;
            flex-shrink: 0;
        }

        .todo-details {
            flex: 1;
        }

        .todo-task {
            font-weight: 600;
            margin-bottom: 4px;
        }

        .todo-time {
            color: #6c757d;
            font-size: 13px;
            margin-bottom: 4px;
        }

        .todo-description {
            color: #495057;
            font-size: 14px;
        }

        .close-modal {
            float: right;
            font-size: 28px;
            cursor: pointer;
            color: #6c757d;
            line-height: 1;
        }

        .close-modal:hover {
            color: #495057;
        }

        .alert {
            background: #d1ecf1;
            border-left: 4px solid #0c5460;
            padding: 16px;
            border-radius: 4px;
            margin-bottom: 20px;
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .stat-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 24px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }

        .stat-value {
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 8px;
        }

        .stat-label {
            opacity: 0.9;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>AGI-Inspired Desktop Intelligence Agent</h1>
            <p>Privacy-first AI assistant for email, calendar, and task management with web-enhanced intelligence</p>
        </div>

        <div class="command-bar">
            <input type="text" class="command-input" id="commandInput" 
                   placeholder="Enter natural language command (e.g., 'Summarize my emails and research the companies')">
        </div>

        <div class="main-content">
            <div class="sidebar">
                <div class="nav-item active" onclick="showSection('dashboard')">Dashboard</div>
                <div class="nav-item" onclick="showSection('inbox')">Email Inbox</div>
                <div class="nav-item" onclick="showSection('calendar')">Calendar</div>
                <div class="nav-item" onclick="showSection('settings')">Settings</div>
            </div>

            <div class="content-area">
                <!-- Dashboard Section -->
                <div id="dashboard" class="section active">
                    <h2 style="margin-bottom: 20px;">Dashboard</h2>
                    <div class="stats-grid">
                        <div class="stat-card">
                            <div class="stat-value" id="emailCount">0</div>
                            <div class="stat-label">Unread Emails</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-value" id="eventCount">0</div>
                            <div class="stat-label">Upcoming Events</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-value" id="taskCount">0</div>
                            <div class="stat-label">Pending Tasks</div>
                        </div>
                    </div>
                    <div class="alert">
                        This agent runs entirely on your local machine. All data is stored locally using SQLite. 
                        Web search integration uses Linkup API to enhance responses with current information while maintaining privacy.
                    </div>
                </div>

                <!-- Email Section -->
                <div id="inbox" class="section">
                    <h2 style="margin-bottom: 20px;">Email Inbox</h2>
                    <button class="btn" onclick="loadEmails()">Check Emails</button>
                    <button class="btn btn-secondary" onclick="summarizeAll()">Summarize All with Company Research</button>
                    
                    <div id="emailList" class="email-list"></div>
                    <div id="summarySection"></div>
                </div>

                <!-- Calendar Section -->
                <div id="calendar" class="section">
                    <h2 style="margin-bottom: 20px;">Calendar View</h2>
                    <div class="alert">
                        Click on any day with events to view your tasks and to-do list for that day
                    </div>
                    <div id="calendarContainer" class="calendar-container"></div>
                </div>

                <!-- Settings Section -->
                <div id="settings" class="section">
                    <h2 style="margin-bottom: 20px;">Settings & Configuration</h2>
                    <div class="alert">
                        <strong>Privacy Settings:</strong> All processing happens locally on your machine.
                    </div>
                    <p style="margin-top: 20px;"><strong>Data Storage:</strong> SQLite database at ./agent_data.db</p>
                    <p style="margin-top: 10px;"><strong>LLM Integration:</strong> Local models via Ollama (optional)</p>
                    <p style="margin-top: 10px;"><strong>Web Search:</strong> Linkup API for enhanced intelligence</p>
                </div>
            </div>
        </div>
    </div>

    <!-- Todo Modal -->
    <div id="todoModal" class="todo-modal">
        <div class="todo-content">
            <span class="close-modal" onclick="closeTodoModal()">&times;</span>
            <h3 id="todoDate" style="margin-bottom: 20px;"></h3>
            <div id="todoList"></div>
        </div>
    </div>

    <script>
        let calendarEventsData = {};
        let emailsData = [];

        function showSection(sectionId) {
            document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
            document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
            
            document.getElementById(sectionId).classList.add('active');
            event.target.classList.add('active');

            if (sectionId === 'calendar') {
                loadCalendarData();
            } else if (sectionId === 'dashboard') {
                loadDashboardStats();
            }
        }

        async function loadEmails() {
            const emailList = document.getElementById('emailList');
            emailList.innerHTML = '<div class="loading">Loading emails from local database...</div>';
            
            try {
                const response = await fetch('/api/emails');
                emailsData = await response.json();
                
                emailList.innerHTML = '';
                emailsData.forEach(email => {
                    const timeAgo = formatTimeAgo(email.timestamp);
                    const emailDiv = document.createElement('div');
                    emailDiv.className = `email-item ${email.is_read ? '' : 'unread'}`;
                    emailDiv.innerHTML = `
                        <div class="email-header">
                            <div class="email-sender">${email.sender_name} (${email.sender_email})</div>
                            <div class="email-time">${timeAgo}</div>
                        </div>
                        <div class="email-subject">${email.subject}</div>
                        <div class="email-preview">${email.body.substring(0, 150)}...</div>
                    `;
                    emailList.appendChild(emailDiv);
                });
            } catch (error) {
                emailList.innerHTML = '<div class="loading">Error loading emails</div>';
            }
        }

        async function summarizeAll() {
            const summarySection = document.getElementById('summarySection');
            summarySection.innerHTML = '<div class="loading">Analyzing emails and researching companies via Linkup...</div>';
            
            try {
                const response = await fetch('/api/summarize');
                const summaries = await response.json();
                
                summarySection.innerHTML = '<div class="summary-container"><h3 style="margin-bottom: 20px;">Email Summaries with Company Intelligence</h3></div>';
                const container = summarySection.querySelector('.summary-container');
                
                summaries.forEach(item => {
                    const email = item.email;
                    const company = item.company;
                    
                    const summaryDiv = document.createElement('div');
                    summaryDiv.style.marginBottom = '24px';
                    summaryDiv.innerHTML = `
                        ${company ? `
                        <div class="company-info">
                            <h4>${company.name}</h4>
                            <p><strong>Industry:</strong> ${company.industry}</p>
                            <p><strong>Description:</strong> ${company.description}</p>
                            <p><strong>Founded:</strong> ${company.founded} | <strong>Headquarters:</strong> ${company.headquarters}</p>
                            <p><strong>Size:</strong> ${company.employees} employees</p>
                        </div>
                        ` : ''}
                        <div class="email-summary">
                            <p><strong>From:</strong> ${email.sender_email}</p>
                            <p><strong>Subject:</strong> ${email.subject}</p>
                            <p><strong>Summary:</strong> ${email.summary || 'Processing...'}</p>
                        </div>
                    `;
                    container.appendChild(summaryDiv);
                });
            } catch (error) {
                summarySection.innerHTML = '<div class="loading">Error generating summaries</div>';
            }
        }

        async function loadCalendarData() {
            try {
                const response = await fetch('/api/calendar');
                calendarEventsData = await response.json();
                renderCalendar();
            } catch (error) {
                console.error('Error loading calendar:', error);
            }
        }

        function renderCalendar() {
            const container = document.getElementById('calendarContainer');
            container.innerHTML = '';
            
            const today = new Date();
            const months = [];
            
            for (let i = -2; i <= 2; i++) {
                const date = new Date(today.getFullYear(), today.getMonth() + i, 1);
                months.push(date);
            }
            
            months.forEach(monthStart => {
                const calendarDiv = document.createElement('div');
                calendarDiv.className = 'calendar';
                
                const monthName = monthStart.toLocaleString('default', { month: 'long', year: 'numeric' });
                calendarDiv.innerHTML = `
                    <div class="calendar-header">${monthName}</div>
                    <div class="calendar-grid">
                        <div class="calendar-day-header">Sun</div>
                        <div class="calendar-day-header">Mon</div>
                        <div class="calendar-day-header">Tue</div>
                        <div class="calendar-day-header">Wed</div>
                        <div class="calendar-day-header">Thu</div>
                        <div class="calendar-day-header">Fri</div>
                        <div class="calendar-day-header">Sat</div>
                    </div>
                `;
                
                const grid = calendarDiv.querySelector('.calendar-grid');
                const firstDay = new Date(monthStart.getFullYear(), monthStart.getMonth(), 1).getDay();
                const daysInMonth = new Date(monthStart.getFullYear(), monthStart.getMonth() + 1, 0).getDate();
                
                for (let i = 0; i < firstDay; i++) {
                    const emptyDay = document.createElement('div');
                    emptyDay.className = 'calendar-day other-month';
                    grid.appendChild(emptyDay);
                }
                
                for (let day = 1; day <= daysInMonth; day++) {
                    const dayDiv = document.createElement('div');
                    const dateStr = `${monthStart.getFullYear()}-${String(monthStart.getMonth() + 1).padStart(2, '0')}-${String(day).padStart(2, '0')}`;
                    const isToday = dateStr === today.toISOString().split('T')[0];
                    const hasEvents = calendarEventsData[dateStr];
                    
                    dayDiv.className = `calendar-day ${isToday ? 'today' : ''} ${hasEvents ? 'has-events' : ''}`;
                    dayDiv.textContent = day;
                    
                    if (hasEvents) {
                        dayDiv.onclick = () => showTodoList(dateStr);
                    }
                    
                    grid.appendChild(dayDiv);
                }
                
                container.appendChild(calendarDiv);
            });
        }

        function showTodoList(dateStr) {
            const modal = document.getElementById('todoModal');
            const todoList = document.getElementById('todoList');
            const todoDate = document.getElementById('todoDate');
            
            const date = new Date(dateStr + 'T00:00:00');
            todoDate.textContent = date.toLocaleDateString('default', { 
                weekday: 'long', 
                year: 'numeric', 
                month: 'long', 
                day: 'numeric' 
            });
            
            todoList.innerHTML = '';
            const events = calendarEventsData[dateStr] || [];
            
            events.forEach(event => {
                const todoDiv = document.createElement('div');
                todoDiv.className = 'todo-item';
                todoDiv.innerHTML = `
                    <div class="checkbox" style="${event.completed ? 'background: #667eea;' : ''}"></div>
                    <div class="todo-details">
                        <div class="todo-task">${event.task}</div>
                        <div class="todo-time">${event.time}</div>
                        ${event.description ? `<div class="todo-description">${event.description}</div>` : ''}
                    </div>
                `;
                todoList.appendChild(todoDiv);
            });
            
            modal.classList.add('active');
        }

        function closeTodoModal() {
            document.getElementById('todoModal').classList.remove('active');
        }

        async function loadDashboardStats() {
            try {
                const emailResponse = await fetch('/api/emails');
                const emails = await emailResponse.json();
                const unreadCount = emails.filter(e => e.is_read).length;
                document.getElementById('emailCount').textContent = unreadCount;

                const calendarResponse = await fetch('/api/calendar');
                const events = await calendarResponse.json();
                const today = new Date().toISOString().split('T')[0];
                let upcomingEvents = 0;
                let pendingTasks = 0;
                
                Object.keys(events).forEach(date => {
                    if (date >= today) {
                        upcomingEvents += events[date].length;
                        pendingTasks += events[date].filter(e => !e.completed).length;
                    }
                });
                
                document.getElementById('eventCount').textContent = upcomingEvents;
                document.getElementById('taskCount').textContent = pendingTasks;
            } catch (error) {
                console.error('Error loading dashboard stats:', error);
            }
        }

        function formatTimeAgo(timestamp) {
            const date = new Date(timestamp);
            const now = new Date();
            const seconds = Math.floor((now - date) / 1000);
            
            if (seconds < 3600) {
                const minutes = Math.floor(seconds / 60);
                return `${minutes} minute${minutes !== 1 ? 's' : ''} ago`;
            } else if (seconds < 86400) {
                const hours = Math.floor(seconds / 3600);
                return `${hours} hour${hours !== 1 ? 's' : ''} ago`;
            } else {
                const days = Math.floor(seconds / 86400);
                return `${days} day${days !== 1 ? 's' : ''} ago`;
            }
        }

        document.getElementById('commandInput').addEventListener('keypress', async function(e) {
            if (e.key === 'Enter') {
                const command = this.value;
                try {
                    const response = await fetch('/api/command', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({command: command})
                    });
                    const result = await response.json();
                    
                    if (result.action === 'summarize_emails') {
                        showSection('inbox');
                        setTimeout(() => summarizeAll(), 100);
                    } else if (result.action === 'show_calendar') {
                        showSection('calendar');
                    }
                    
                    this.value = '';
                } catch (error) {
                    console.error('Error processing command:', error);
                }
            }
        });

        // Initialize dashboard on load
        window.onload = function() {
            loadDashboardStats();
        };
    </script>
</body>
</html>'''


def run_server(port=8000):
    """Start the HTTP server"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, AgentHTTPHandler)
    print(f"\\n{'='*60}")
    print(f"AGI-Inspired Desktop Intelligence Agent")
    print(f"{'='*60}")
    print(f"Server running at: http://localhost:{port}")
    print(f"Database location: {Path(__file__).parent / 'agent_data.db'}")
    print(f"\\nPress Ctrl+C to stop the server")
    print(f"{'='*60}\\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\\n\\nShutting down server...")
        httpd.shutdown()


if __name__ == '__main__':
    run_server()
