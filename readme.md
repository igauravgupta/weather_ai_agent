# WeatherAgent

An AI-powered weather assistant that uses OpenAI's GPT-4 to provide weather information through natural language conversations. The agent uses structured output and function calling to fetch real-time weather data.

## Features

- Natural language weather queries
- Real-time weather data from wttr.in API
- Structured multi-step processing (Thinking → Retrieving → Answer)
- Scoped AI assistant (only answers weather-related queries)
- Structured output validation using Pydantic

## Project Structure

```
WeatherAgent/
├── src/
│   ├── __init__.py
│   ├── main.py           # Main application logic
│   └── weather.py        # Weather API integration
├── validators/
│   ├── __init__.py
│   └── output_format.py  # Pydantic response models
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.8+
- OpenAI API key

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd WeatherAgent
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your OpenAI API key:

```
OPENAI_API_KEY=your-api-key-here
```

## Usage

Run the application from the project root:

```bash
python -m src.main
```

### Example Interactions

**Weather Query:**

```
Enter your prompt: What's the weather in Paris?
Final Answer: The weather in Paris is Sunny 25°C.
```

**Out-of-Scope Query:**

```
Enter your prompt: Can you write code for me?
Final Answer: I'm sorry, I can only provide weather information.
```

## How It Works

1. **User Input**: The user asks a question
2. **Thinking Step**: The AI analyzes the request
3. **Retrieving Step**: If weather data is needed, the AI calls the weather function
4. **Function Execution**: The weather API is queried
5. **Answer Step**: The AI provides the final response

The application uses OpenAI's structured output feature with Pydantic models to ensure consistent response formatting across all steps.

## Dependencies

- `openai` - OpenAI API client
- `pydantic` - Data validation using Python type annotations
- `python-dotenv` - Environment variable management
- `requests` - HTTP library for weather API calls

## Response Format

The AI responds in structured JSON format:

```json
{
  "step": "THINKING|RETRIEVING|FUNCTION|ANSWER",
  "message": "string",
  "function": "function_name (optional)",
  "city": "city_name (optional)",
  "name": "function_name (optional)",
  "content": "function_result (optional)"
}
```

## License

MIT

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
