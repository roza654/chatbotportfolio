# Chatbot Portfolio

Simple Flask-based portfolio chatbot app.

## Prerequisites
- Python 3.x
- `pip` or `pip3`

## Setup
1. Clone repository
2. Navigate into project folder:
   ```bash
   cd chatbotportfolio
   ```
3. Install dependencies:
   ```bash
   pip3 install -r requirements.txt
   ```

## Run
```bash
python3 app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Notes
- If `requirements.txt` contains `openai`, make sure your OpenAI API key is set in environment:
  ```bash
  export OPENAI_API_KEY="your_api_key"
  ```
- If `pip` command is missing, use `pip3` or install Python/pip via Homebrew or package manager.
