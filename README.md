# Groq AI and Ollama Integration

## Description

This project demonstrates integrating Large Language Models (LLMs) using Python, Groq API, and Ollama.

## Day-01: Groq & Ollama Integration

### Project Structure

* `Day-01/groq/1_groq_demo.py` & `Day-01/groq/1_output.txt`: Basic Groq API query demonstration and output log.
* `Day-01/groq/2_groq_message_response.py` & `Day-01/groq/2_output.txt`: System instructions and independent AI responses with output log.
* `Day-01/groq/3_groq_chat.py` & `Day-01/groq/3_output.txt`: Multi-turn conversational context flow and output log.
* `Day-01/groq/request_api.py` & `Day-01/groq/requestoutput.txt`: Direct REST API request using Python Requests library and output log.
* `Day-01/ollama/ollama_windows_powershell_guide.md` & `Day-01/ollama/ollama_output.txt`: Guide and execution output for running local models via Ollama.
* `Day-01/venv_setup.txt`: Instructions for virtual environment setup.

### Setup & Execution

1. Create Virtual Environment: `python -m venv .venv`
2. Activate: `.\.venv\Scripts\Activate.ps1`
3. Install dependencies: `pip install groq requests`
4. Set API key: `$env:GROQ_API_KEY="your_key"`

### Running Programs

* `python Day-01/groq/1_groq_demo.py`
* `python Day-01/groq/2_groq_message_response.py`
* `python Day-01/groq/3_groq_chat.py`
* `python Day-01/groq/request_api.py`

## Day-02: Support-Ticket Classifier

### Project Structure

* `Day-02/tickets.json`: Sample support tickets dataset across `Billing`, `Technical`, and `Account` categories.
* `Day-02/compare.py` & `Day-02/compare_output.txt`: Zero-shot vs. few-shot classification comparison (5/5 routing score) and output log.
* `Day-02/json_test.py` & `Day-02/jsonTest_output.txt`: Strict JSON response validation test (5/5 valid JSON score) and output log.
* `Day-02/submission.txt`: Final evaluation summary, scores, and limitation notes.

### Running Programs

* `python Day-02/compare.py`
* `python Day-02/json_test.py`
