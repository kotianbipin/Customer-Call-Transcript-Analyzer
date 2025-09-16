# API Key Test Script
# Run this to test your Groq API connection

import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

def test_groq_api():
    """Test Groq API connection and functionality"""
    
    # Check if API key exists
    api_key = os.getenv('GROQ_API_KEY')
    
    if not api_key:
        print("❌ No API key found!")
        print("Please check your .env file contains:")
        print("GROQ_API_KEY=your-actual-api-key")
        return False
    
    if api_key == 'your-actual-groq-api-key-here':
        print("❌ API key not updated!")
        print("Please replace 'your-actual-groq-api-key-here' with your real key")
        return False
    
    print(f"✅ API key found: {api_key[:10]}...")
    
    try:
        # Initialize client
        client = Groq(api_key=api_key)
        print("✅ Groq client initialized")
        
        # Test API call with simple text
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": "Say hello!"
                }
            ],
            model="llama-3.1-8b-instant",
            max_tokens=50
        )
        
        result = response.choices[0].message.content
        print(f"✅ API test successful!")
        print(f"Response: {result}")
        return True
        
    except Exception as e:
        print(f"❌ API Error: {str(e)}")
        
        # Common error messages and solutions
        error_str = str(e).lower()
        if "authentication" in error_str or "api key" in error_str:
            print("\n💡 This looks like an API key issue:")
            print("1. Check your API key is correct")
            print("2. Get a new key from https://console.groq.com/keys")
            print("3. Make sure your Groq account is active")
        
        elif "rate limit" in error_str:
            print("\n💡 Rate limit exceeded:")
            print("1. Wait a few minutes and try again")
            print("2. Check your Groq usage limits")
        
        elif "connection" in error_str or "network" in error_str:
            print("\n💡 Network issue:")
            print("1. Check your internet connection")
            print("2. Try disabling VPN if using one")
            print("3. Check firewall settings")
        
        else:
            print(f"\n💡 General error troubleshooting:")
            print("1. Try upgrading groq: pip install --upgrade groq")
            print("2. Check Groq service status")
            
        return False

if __name__ == "__main__":
    print("🔍 Testing Groq API Connection...")
    print("=" * 40)
    
    success = test_groq_api()
    
    if success:
        print("\n🎉 Everything looks good! Your API should work in the main app.")
    else:
        print("\n🔧 Fix the issues above, then test again.")