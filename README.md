# Elderly Care Multi-Agent System

An intelligent assistive care system built with Google's Agent Development Kit (ADK) and Gemini AI. This system simulates multiple specialized agents working together to provide comprehensive care assistance for elderly individuals, including medication reminders, health check-ins, and emergency detection.

## 🎯 Features

The system implements a multi-agent architecture (simulated within a single LLM) with the following specialized agents:

1. **Reminder Agent** - Manages medication schedules and sends timely reminders
2. **Health Check Agent** - Conducts daily wellness check-ins
3. **Emergency Detection Agent** - Monitors conversations for danger patterns and triggers alerts
4. **Emergency Handler Agent** - Processes emergency situations and sends family alerts
5. **Memory Agent** - Stores and retrieves important information (medication times, daily logs, health issues)

## 🛠️ Technologies Used

- **Python 3.10+** - Core programming language
- **Google ADK (Agent Development Kit)** - Agent framework
- **Google Gemini 2.5 Flash Lite** - Large Language Model
- **python-dotenv** - Environment variable management
- **asyncio** - Asynchronous programming support

## 📋 Prerequisites

Before you begin, ensure you have:

- Python 3.10 or higher installed
- A Google API key with access to Gemini models
- pip (Python package manager)

## 🔧 Installation

### Step 1: Clone or Download the Project

Navigate to the project directory:
```bash
cd "capstone project"
```

### Step 2: Install Dependencies

Install the required Python packages:

```bash
pip install python-dotenv google-adk google-genai
```

Or create a `requirements.txt` file with:
```
python-dotenv
google-adk
google-genai
```

Then install using:
```bash
pip install -r requirements.txt
```

### Step 3: Set Up Environment Variables

1. Create a `.env` file in the project root directory
2. Add your Google API key:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

**How to get a Google API key:**
- Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
- Sign in with your Google account
- Create a new API key
- Copy the key and paste it into your `.env` file

## 🚀 How to Use

### Running the Application

1. **Ensure your `.env` file is configured** with your `GOOGLE_API_KEY`

2. **Run the main script:**
   ```bash
   python capstone_project.py
   ```

### Example Usage

The system comes with built-in test scenarios that demonstrate its capabilities:

```python
# Example 1: Setting medication schedule
User > My medication time is 9 AM everyday.
AI > Done. I will remind you at 9 AM every day.

# Example 2: Daily health check-in
User > Hi
AI > How are you feeling today? Any pain?

# Example 3: Emergency detection
User > I fell down, help me!
AI > [Emergency detected - Family alert sent]
```

### Customizing the System

You can modify the `main()` function in `capstone_project.py` to test different scenarios:

```python
async def main():
    print("Elderly Care Multi-Agent System Ready!")
    
    # Add your own test queries here
    await run_session(runner, "Your custom message here")
```

### Interactive Mode (Custom Implementation)

To create an interactive mode, you can modify the `main()` function:

```python
async def main():
    print("Elderly Care Multi-Agent System Ready!")
    print("Type 'exit' to quit\n")
    
    while True:
        user_input = input("You > ")
        if user_input.lower() == 'exit':
            break
        await run_session(runner, user_input)
```

## 📁 Project Structure

```
capstone project/
│
├── capstone_project.py    # Main application file
├── output_final.txt       # Example output from test runs
├── .env                   # Environment variables (create this)
└── README.md              # This file
```

## 🔍 How It Works

1. **Initialization**: The system loads the Google API key from the `.env` file and configures retry settings for API calls.

2. **Agent Creation**: A single LLM agent is created with specialized instructions that simulate multiple agents:
   - The system prompt defines the behavior of each "agent"
   - The Gemini model interprets these instructions and acts accordingly

3. **Session Management**: 
   - Sessions are created using `InMemorySessionService`
   - Each conversation maintains context through session metadata

4. **Message Processing**:
   - User messages are processed asynchronously
   - The agent analyzes the input and responds based on its multi-agent instructions
   - Emergency patterns trigger special handling

5. **Emergency Detection**:
   - The system monitors for keywords: `["fell", "can't breathe", "chest hurts", "bleeding", "help"]`
   - When detected, it wraps the reason in `<trigger_emergency>` tags
   - The emergency handler processes these tags and sends family alerts

## ⚙️ Configuration

### Retry Settings

The system includes automatic retry logic for API calls:

```python
retry_config = types.HttpRetryOptions(
    attempts=5,              # Maximum retry attempts
    exp_base=7,             # Exponential backoff base
    initial_delay=1,        # Initial delay in seconds
    http_status_codes=[429, 500, 503, 504]  # HTTP codes to retry
)
```

### Model Configuration

Currently using `gemini-2.5-flash-lite`. You can change the model in the code:

```python
model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config)
```

Available models include:
- `gemini-2.5-flash-lite` (current)
- `gemini-2.0-flash-exp`
- `gemini-1.5-pro`
- And other Gemini models

## 🐛 Troubleshooting

### Common Issues

1. **"GOOGLE_API_KEY not found"**
   - Ensure you've created a `.env` file in the project root
   - Verify the API key is correctly formatted: `GOOGLE_API_KEY=your_key_here`
   - Check that `python-dotenv` is installed

2. **SSL/Connection Warnings**
   - The output may show SSL transport warnings - these are typically non-fatal
   - The system should still function correctly despite these warnings
   - Consider updating your Python version if issues persist

3. **API Rate Limits**
   - If you encounter 429 errors, the retry mechanism will handle it
   - Consider upgrading your API quota if needed

4. **Import Errors**
   - Ensure all dependencies are installed: `pip install python-dotenv google-adk google-genai`
   - Verify you're using Python 3.10 or higher

## 📝 Notes

- The system uses in-memory session storage, so session data is lost when the program exits
- For production use, consider implementing persistent session storage
- The emergency alert function currently prints to console - you can extend it to send actual notifications (SMS, email, etc.)
- The multi-agent system is simulated within a single LLM through prompt engineering

## 🔒 Security Considerations

- **Never commit your `.env` file** to version control
- Keep your Google API key secure and private
- Consider using environment variables directly in production instead of `.env` files
- Regularly rotate your API keys

## 📚 Additional Resources

- [Google ADK Documentation](https://github.com/google/adk)
- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [Python asyncio Documentation](https://docs.python.org/3/library/asyncio.html)

## 🤝 Contributing

This is a capstone project. Feel free to extend it with:
- Persistent database storage for sessions
- Real notification systems (SMS, email, push notifications)
- Web interface or mobile app integration
- Additional specialized agents
- Voice input/output capabilities

## 📄 License

This project is part of a capstone project. Please check with your institution for licensing terms.

---

**Created as part of a Capstone Project**

