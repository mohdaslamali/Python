# Groq AI and Ollama Integration

## Description

This project demonstrates integrating Large Language Models (LLMs) using Python, Groq API, and Ollama.

## Day-01: Groq & Ollama Integration

### Project Structure

* `Day-01/1_groq_demo.py`: Basic Groq API query demonstration.
* `Day-01/2_groq_message_response.py`: System instructions and independent AI responses.
* `Day-01/3_groq_chat.py`: Multi-turn conversational context flow.
* `Day-01/request_api.py`: Direct REST API request using Python Requests library.
* `Day-01/venv_setup.txt`: Instructions for environment setup.
* `Day-01/ollama_windows_powershell_guide.md`: Guide for running local models via Ollama.
* `Day-01/day1_outputs.txt`: Execution outputs for Day-01 scripts.

### Setup & Execution

1. Create Virtual Environment: `python -m venv .venv`
2. Activate: `.\.venv\Scripts\Activate.ps1`
3. Install dependencies: `pip install requests llm llm-groq`
4. Set API key: `$env:GROQ_API_KEY="your_key"`

### Running Programs

* `python Day-01/1_groq_demo.py`
* `python Day-01/2_groq_message_response.py`
* `python Day-01/3_groq_chat.py`
* `python Day-01/request_api.py`

## Day-02: Support-Ticket Classifier

* `Day-02/ticket_classifier.py`: Zero-shot vs. few-shot classification comparison and strict JSON response validation test.
* `Day-02/day2_submission.md`: Final evaluation summary, prompts, routing scores (5/5), JSON score (5/5), and limitation.