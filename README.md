# 🎯 Customer Call Transcript Analyzer

A Python-based web application that uses AI to analyze customer service call transcripts, providing automated summaries and sentiment analysis. Built with Flask and powered by Groq's AI API

## 🌟 What It Does

This application takes customer call transcripts as input and automatically:

- **📝 Generates Summaries**: Creates concise 2-3 sentence summaries of customer interactions
- **😊 Analyzes Sentiment**: Classifies customer sentiment as Positive, Neutral, or Negative
- **💾 Stores Results**: Saves all analysis results to CSV files with timestamps
- **🌐 Provides Web Interface**: Clean, user-friendly web interface for easy interaction
- **💻 Supports CLI**: Command-line interface for automation and batch processing

### Example Workflow
```
Input: "Hi, I was trying to book a slot yesterday but the payment failed. 
I tried multiple cards but none worked. This is really frustrating..."

Output:
├── Summary: "Customer experienced payment failure while booking appointment, 
│            tried multiple cards unsuccessfully, expressing frustration 
│            about urgent need for appointment resolution."
├── Sentiment: "Negative"
└── Saved to: call_analysis.csv with timestamp
```

## 🏗️ Technology Stack

### Core Technologies
- **Backend**: Python 3.7+ with Flask 2.3.3
- **AI Processing**: Groq API with Llama 3.1-8B-Instant model
- **Frontend**: HTML5, CSS3, vanilla JavaScript
- **Data Storage**: CSV files with UTF-8 encoding
- **Configuration**: Environment variables via python-dotenv

### Architecture Components

```
Application Structure
├── CallAnalyzer Class          # Core AI analysis logic
│   ├── analyze_transcript()    # Groq API integration
│   ├── save_to_csv()          # Data persistence layer
│   └── process_transcript()    # Main workflow orchestration
├── Flask Web Server           # HTTP interface
│   ├── / route                # Main HTML interface
│   ├── /analyze route         # REST API endpoint
│   └── /view-csv route        # Data visualization
└── CLI Interface              # Command-line version
```

### AI Processing Pipeline

**1. Summary Generation**
- Uses Groq's Llama 3.1-8B-Instant model
- Temperature: 0.3 (balanced creativity/consistency)
- Max tokens: 150 words
- System prompt: Acts as professional customer service analyst

**2. Sentiment Classification** 
- Same AI model for consistency
- Temperature: 0.1 (maximum precision)
- Max tokens: 10 (single word output)
- Returns: Positive, Neutral, or Negative

### Data Flow

```
User Input → Flask Web/CLI Interface → CallAnalyzer Class → Groq AI API → 
Results Processing → CSV Storage → Response to User
```

## 🔧 Key Features

### Dual Interface Design
- **Web Interface**: Interactive HTML form with real-time results
- **CLI Interface**: Command-line tool for automation and scripting

### Intelligent Processing
- **Context-Aware Summaries**: Focuses on key issues and outcomes
- **Consistent Sentiment Analysis**: Reliable classification across calls
- **Error Handling**: Graceful handling of API failures and edge cases

### Data Management
- **Persistent Storage**: All results saved to timestamped CSV files
- **UTF-8 Support**: Handles special characters and international text
- **Structured Output**: Easy integration with Excel, databases, or analytics tools

### Configuration Management
- **Environment Variables**: Secure API key storage
- **Flexible Settings**: Configurable models, token limits, and file paths
- **Production Ready**: Debug modes, error logging, and deployment options

## 📊 Output Format

### CSV Structure
```csv
Timestamp,Transcript,Summary,Sentiment
2024-09-15 23:57:45,"Customer call text...","AI summary","Negative"
2024-09-15 23:58:12,"Thank you for help...","Positive feedback","Positive"
```

### API Response Format
```json
{
  "transcript": "Original customer call text",
  "summary": "AI-generated 2-3 sentence summary", 
  "sentiment": "Positive|Neutral|Negative"
}
```

## 🎯 Use Cases

### Customer Service Teams
- **Call Analysis**: Quickly understand customer issues and outcomes
- **Quality Assurance**: Consistent sentiment tracking across agents
- **Reporting**: Generate summaries for management reviews

### Business Intelligence
- **Trend Analysis**: Track sentiment patterns over time
- **Issue Identification**: Spot recurring customer problems
- **Performance Metrics**: Measure customer satisfaction levels

### Operations
- **Batch Processing**: Analyze multiple transcripts via CLI
- **Integration**: CSV output works with existing business systems
- **Automation**: Incorporate into customer service workflows

## ⚡ Performance Characteristics

- **Response Time**: 2-5 seconds per analysis (Groq API dependent)
- **Accuracy**: High-quality summaries and reliable sentiment classification
- **Scalability**: Handles transcripts from short exchanges to long conversations
- **Reliability**: Robust error handling and graceful failure modes

## 🔒 Security & Best Practices

- **API Key Management**: Secure environment variable storage
- **Input Validation**: Sanitized user input processing
- **Error Handling**: No sensitive data exposure in error messages
- **Production Ready**: Configurable debug modes and logging

---

**Built for efficient, AI-powered customer service analysis**
