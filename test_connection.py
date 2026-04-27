"""
Test script to verify Azure OpenAI connection
"""
import os
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables
load_dotenv()

def test_azure_openai():
    """Test Azure OpenAI connection"""
    print("🔍 Testing Azure OpenAI connection...\n")
    
    # Get credentials from environment
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    api_version = os.getenv("OPENAI_API_VERSION")
    
    print(f"Endpoint: {endpoint}")
    print(f"Deployment: {deployment}")
    print(f"API Version: {api_version}")
    print(f"API Key: {'*' * 20}{api_key[-10:] if api_key else 'NOT SET'}\n")
    
    try:
        # Initialize client
        client = AzureOpenAI(
            api_version=api_version,
            azure_endpoint=endpoint,
            api_key=api_key,
        )
        
        print("✅ Client initialized successfully\n")
        
        # Test completion
        print("📤 Sending test message...")
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant.",
                },
                {
                    "role": "user",
                    "content": "Say 'Hello! Connection successful!' in a friendly way.",
                }
            ],
            max_tokens=100,
            temperature=0.7,
            model=deployment
        )
        
        print("✅ Response received!\n")
        print("🤖 AI Response:")
        print("-" * 50)
        print(response.choices[0].message.content)
        print("-" * 50)
        print("\n✅ Azure OpenAI connection test PASSED!")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("\n❌ Azure OpenAI connection test FAILED!")
        return False
    
    return True

if __name__ == "__main__":
    test_azure_openai()
