# Customer Call Transcript Analyzer
# Requirements: pip install flask groq python-dotenv

import os
import csv
from datetime import datetime
from flask import Flask, render_template_string, request, jsonify
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class CallAnalyzer:
    def __init__(self, groq_api_key):
        """Initialize the CallAnalyzer with Groq API key"""
        try:
            self.client = Groq(api_key=groq_api_key)
            self.csv_filename = os.getenv('CSV_FILENAME', 'call_analysis.csv')
            self.model = os.getenv('GROQ_MODEL', 'llama3-8b-8192')
            self.summary_max_tokens = int(os.getenv('SUMMARY_MAX_TOKENS', '150'))
            self.sentiment_max_tokens = int(os.getenv('SENTIMENT_MAX_TOKENS', '10'))
        except Exception as e:
            print(f"❌ Error initializing Groq client: {str(e)}")
            print("💡 This might be due to:")
            print("   - Invalid API key")
            print("   - Network connectivity issues") 
            print("   - Groq library version mismatch")
            print(f"\n🔧 Try upgrading Groq: pip install --upgrade groq")
            raise
        
    def analyze_transcript(self, transcript):
        """
        Analyze transcript using Groq API to get summary and sentiment
        """
        try:
            # Get summary
            summary_response = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a customer service analyst. Summarize the following customer call transcript in 2-3 clear, concise sentences. Focus on the key issue and outcome."
                    },
                    {
                        "role": "user", 
                        "content": f"Transcript: {transcript}"
                    }
                ],
                model=self.model,
                temperature=0.3,
                max_tokens=self.summary_max_tokens
            )
            
            summary = summary_response.choices[0].message.content.strip()
            
            # Get sentiment
            sentiment_response = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a sentiment analyzer. Analyze the customer's sentiment in the following transcript and respond with exactly one word: 'Positive', 'Neutral', or 'Negative'. Consider the overall tone and customer satisfaction."
                    },
                    {
                        "role": "user",
                        "content": f"Transcript: {transcript}"
                    }
                ],
                model=self.model,
                temperature=0.1,
                max_tokens=self.sentiment_max_tokens
            )
            
            sentiment = sentiment_response.choices[0].message.content.strip()
            
            return summary, sentiment
            
        except Exception as e:
            print(f"Error analyzing transcript: {str(e)}")
            return "Error generating summary", "Error"
    
    def save_to_csv(self, transcript, summary, sentiment):
        """Save the analysis results to CSV file"""
        # Check if file exists to determine if we need headers
        file_exists = os.path.exists(self.csv_filename)
        
        with open(self.csv_filename, 'a', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Timestamp', 'Transcript', 'Summary', 'Sentiment']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            # Write header if file is new
            if not file_exists:
                writer.writeheader()
            
            # Write the data
            writer.writerow({
                'Timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'Transcript': transcript,
                'Summary': summary,
                'Sentiment': sentiment
            })
        
        print(f"✅ Results saved to {self.csv_filename}")
    
    def process_transcript(self, transcript):
        """Main processing function"""
        print("="*80)
        print("CUSTOMER CALL TRANSCRIPT ANALYSIS")
        print("="*80)
        
        print(f"\n📞 ORIGINAL TRANSCRIPT:")
        print("-" * 50)
        print(transcript)
        
        print(f"\n🔄 Analyzing with Groq AI...")
        summary, sentiment = self.analyze_transcript(transcript)
        
        print(f"\n📋 SUMMARY:")
        print("-" * 50)
        print(summary)
        
        print(f"\n😊 SENTIMENT:")
        print("-" * 50)
        print(sentiment)
        
        # Save to CSV
        self.save_to_csv(transcript, summary, sentiment)
        
        return {
            'transcript': transcript,
            'summary': summary,
            'sentiment': sentiment
        }

# Flask Web App
app = Flask(__name__)

# Load configuration from environment variables
app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'

# Initialize analyzer with API key from environment
GROQ_API_KEY = os.getenv('GROQ_API_KEY')

# Validate API key
if not GROQ_API_KEY or GROQ_API_KEY == 'your-actual-groq-api-key-here':
    print("❌ Error: GROQ_API_KEY not found or not set properly!")
    print("\n📝 Please follow these steps:")
    print("1. Copy the .env file to your project directory")
    print("2. Edit the .env file and replace 'your-actual-groq-api-key-here' with your real API key")
    print("3. Get your API key from: https://console.groq.com/keys")
    print("\n💡 Alternative: Set environment variable directly:")
    print("   export GROQ_API_KEY='your-actual-api-key'")
    exit(1)

analyzer = CallAnalyzer(GROQ_API_KEY)

# HTML Template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Customer Call Transcript Analyzer</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 1200px; margin: 0 auto; padding: 20px; background: #f5f5f5; }
        .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #333; text-align: center; margin-bottom: 30px; }
        .form-group { margin-bottom: 20px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #555; }
        textarea { width: 100%; min-height: 150px; padding: 12px; border: 2px solid #ddd; border-radius: 5px; font-size: 14px; }
        button { background: #007bff; color: white; padding: 12px 30px; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; }
        button:hover { background: #0056b3; }
        .result { margin-top: 30px; padding: 20px; background: #f8f9fa; border-radius: 5px; border-left: 4px solid #007bff; }
        .result h3 { margin-top: 0; color: #333; }
        .result p { margin: 10px 0; line-height: 1.5; }
        .transcript { background: #e9ecef; padding: 15px; border-radius: 5px; font-style: italic; }
        .summary { background: #d4edda; padding: 15px; border-radius: 5px; }
        .sentiment { background: #d1ecf1; padding: 15px; border-radius: 5px; font-weight: bold; text-align: center; }
        .sample-transcripts { margin: 20px 0; }
        .sample { background: #fff3cd; padding: 10px; margin: 10px 0; border-radius: 5px; cursor: pointer; border: 1px solid #ffeaa7; }
        .sample:hover { background: #fff8dc; }
        .loading { display: none; text-align: center; color: #666; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎯 Customer Call Transcript Analyzer</h1>
        
        <form id="transcriptForm">
            <div class="form-group">
                <label for="transcript">Enter Customer Call Transcript:</label>
                <textarea id="transcript" name="transcript" placeholder="Paste or type the customer call transcript here..." required></textarea>
            </div>
            
            <div class="sample-transcripts">
                <label>Quick Examples (click to use):</label>
                <div class="sample" onclick="loadSample(this)">
                    "Hi, I was trying to book a slot yesterday but the payment failed. I tried multiple cards but none worked. This is really frustrating because I need this appointment urgently. Can you help me resolve this issue?"
                </div>
                <div class="sample" onclick="loadSample(this)">
                    "Thank you so much for the quick resolution! The refund was processed immediately and your customer service was excellent. I really appreciate how professional and helpful everyone was. I'll definitely recommend your service to others."
                </div>
                <div class="sample" onclick="loadSample(this)">
                    "I'm calling to check the status of my order #12345. I placed it last week and haven't received any updates. Could you please let me know when it will be delivered?"
                </div>
            </div>
            
            <button type="submit">Analyze Transcript</button>
        </form>
        
        <div class="loading" id="loading">
            🔄 Analyzing transcript with Groq AI... Please wait.
        </div>
        
        <div id="result"></div>
    </div>

    <script>
        function loadSample(element) {
            document.getElementById('transcript').value = element.innerText.trim().replace(/"/g, '');
        }
        
        document.getElementById('transcriptForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const transcript = document.getElementById('transcript').value;
            const loading = document.getElementById('loading');
            const result = document.getElementById('result');
            
            // Show loading
            loading.style.display = 'block';
            result.innerHTML = '';
            
            // Send request
            fetch('/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({transcript: transcript})
            })
            .then(response => response.json())
            .then(data => {
                loading.style.display = 'none';
                
                if (data.error) {
                    result.innerHTML = '<div class="result"><h3>❌ Error</h3><p>' + data.error + '</p></div>';
                } else {
                    result.innerHTML = `
                        <div class="result">
                            <h3>📞 Analysis Results</h3>
                            
                            <h4>Original Transcript:</h4>
                            <div class="transcript">${data.transcript}</div>
                            
                            <h4>Summary:</h4>
                            <div class="summary">${data.summary}</div>
                            
                            <h4>Sentiment:</h4>
                            <div class="sentiment">${data.sentiment}</div>
                            
                            <p><strong>✅ Results saved to call_analysis.csv</strong></p>
                        </div>
                    `;
                }
            })
            .catch(error => {
                loading.style.display = 'none';
                result.innerHTML = '<div class="result"><h3>❌ Error</h3><p>Failed to analyze transcript: ' + error + '</p></div>';
            });
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    """Main page with the form"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze', methods=['POST'])
def analyze():
    """API endpoint to analyze transcript"""
    try:
        data = request.get_json()
        transcript = data.get('transcript', '').strip()
        
        if not transcript:
            return jsonify({'error': 'No transcript provided'}), 400
        
        # Analyze the transcript
        result = analyzer.process_transcript(transcript)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/view-csv')
def view_csv():
    """Endpoint to view the CSV contents"""
    try:
        if os.path.exists(analyzer.csv_filename):
            # Read CSV manually since we're not using pandas
            html_content = """
            <html>
            <head>
                <title>CSV Analysis Results</title>
                <style>
                    body { font-family: Arial, sans-serif; margin: 20px; }
                    table { border-collapse: collapse; width: 100%; }
                    th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
                    th { background-color: #f2f2f2; }
                    .transcript { max-width: 300px; word-wrap: break-word; }
                </style>
            </head>
            <body>
                <h1>Call Analysis Results</h1>
                <table>
                    <thead>
                        <tr><th>Timestamp</th><th>Transcript</th><th>Summary</th><th>Sentiment</th></tr>
                    </thead>
                    <tbody>
            """
            
            with open(analyzer.csv_filename, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    html_content += f"""
                        <tr>
                            <td>{row.get('Timestamp', '')}</td>
                            <td class="transcript">{row.get('Transcript', '')}</td>
                            <td>{row.get('Summary', '')}</td>
                            <td><strong>{row.get('Sentiment', '')}</strong></td>
                        </tr>
                    """
            
            html_content += """
                    </tbody>
                </table>
            </body>
            </html>
            """
            return html_content
        else:
            return "<p>No CSV file found yet. Process some transcripts first!</p>"
    except Exception as e:
        return f"<p>Error reading CSV: {str(e)}</p>"

# CLI Version
def run_cli():
    """Command line interface version"""
    print("🎯 Customer Call Transcript Analyzer - CLI Mode")
    print("=" * 60)
    
    # Sample transcripts for testing
    sample_transcripts = [
        "Hi, I was trying to book a slot yesterday but the payment failed. I tried multiple cards but none worked. This is really frustrating because I need this appointment urgently. Can you help me resolve this issue?",
        
        "Thank you so much for the quick resolution! The refund was processed immediately and your customer service was excellent. I really appreciate how professional and helpful everyone was. I'll definitely recommend your service to others.",
        
        "I'm calling to check the status of my order #12345. I placed it last week and haven't received any updates. Could you please let me know when it will be delivered? I'm not upset, just want to know the timeline.",
        
        "This is absolutely ridiculous! I've been on hold for 45 minutes and no one can give me a straight answer about my cancelled flight. I need to be at an important meeting tomorrow and your airline has completely ruined my plans. I demand a full refund immediately!"
    ]
    
    print(f"Available sample transcripts:")
    for i, sample in enumerate(sample_transcripts, 1):
        print(f"{i}. {sample[:80]}...")
    
    print(f"\nOptions:")
    print("1. Enter a number (1-{}) to use a sample transcript".format(len(sample_transcripts)))
    print("2. Type 'custom' to enter your own transcript")
    print("3. Type 'quit' to exit")
    
    choice = input("\nYour choice: ").strip()
    
    if choice.lower() == 'quit':
        return
    elif choice.lower() == 'custom':
        transcript = input("\nEnter your transcript: ").strip()
    elif choice.isdigit() and 1 <= int(choice) <= len(sample_transcripts):
        transcript = sample_transcripts[int(choice) - 1]
    else:
        print("Invalid choice. Using first sample transcript.")
        transcript = sample_transcripts[0]
    
    if transcript:
        analyzer.process_transcript(transcript)
        
        # Show CSV contents
        print(f"\n📁 Current CSV contents:")
        print("-" * 50)
        try:
            if os.path.exists(analyzer.csv_filename):
                with open(analyzer.csv_filename, 'r', encoding='utf-8') as csvfile:
                    reader = csv.reader(csvfile)
                    for i, row in enumerate(reader):
                        if i == 0:  # Header
                            print(" | ".join(row))
                            print("-" * 80)
                        else:  # Data rows
                            # Truncate long text for display
                            display_row = []
                            for j, cell in enumerate(row):
                                if j == 1 and len(cell) > 50:  # Transcript column
                                    display_row.append(cell[:47] + "...")
                                elif len(cell) > 30:
                                    display_row.append(cell[:27] + "...")
                                else:
                                    display_row.append(cell)
                            print(" | ".join(display_row))
            else:
                print("No CSV file found yet.")
        except Exception as e:
            print(f"Error reading CSV: {e}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'cli':
        # Run CLI version
        run_cli()
    else:
        # Get Flask configuration from environment
        host = os.getenv('FLASK_HOST', '0.0.0.0')
        port = int(os.getenv('FLASK_PORT', '5000'))
        debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
        
        # Run Flask web server
        print("🚀 Starting Flask web server...")
        print(f"📱 Open http://localhost:{port} in your browser")
        print("💡 Or run with 'python call_analyzer.py cli' for command-line version")
        print(f"🔧 Debug mode: {debug}")
        print("="*60)
        app.run(debug=debug, host=host, port=port)