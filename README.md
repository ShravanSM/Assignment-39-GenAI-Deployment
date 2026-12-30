# Assignment 38: CodeLlama with Ollama

## Project Overview

This project builds a local AI Coding Assistant using CodeLlama, Ollama, Python and Streamlit.

The application supports:
- Python code generation
- Code explanation
- Debugging assistance
- Code optimization suggestions

## Technologies Used

- Python
- Ollama
- CodeLlama 7B
- Streamlit
- Ollama Python Library

## Project Structure

```text
Assignment-38/
│
├── app.py
├── requirements.txt
└── README.md
```

# PART 1 – Working with CodeLlama and Ollama

## Task 1 – Setup Verification

- Installed Ollama.
- Downloaded the CodeLlama 7B model using:

```powershell
ollama pull codellama:7b
```

- Verified the downloaded model using:

```powershell
ollama list
```

- Successfully executed CodeLlama using:

```powershell
ollama run codellama:7b
```

- Tested the model by asking it to generate a Python function to check prime numbers.

The model successfully generated the function and provided test cases.

## Task 2 – Basic CodeLlama Interaction

- Connected Python with Ollama using the Ollama Python package.
- Sent prompts to the CodeLlama model.
- Generated Python code.
- Explained existing Python code.
- Printed model responses.

## Task 3 – Code Assistant Features

Created four Python functions:

1. `generate_code()` – Generates Python code from user requests.
2. `explain_code()` – Explains Python code in simple words.
3. `debug_code()` – Identifies errors and suggests corrections.
4. `optimize_code()` – Suggests improvements to existing code.

# PART 2 – Building CodeLlama Application

## Task 4 – Streamlit Code Assistant Application

Built a Streamlit application with:

- Text area for entering prompts or Python code.
- Dropdown for selecting the task type.
- Submit button for processing requests.
- Display area for CodeLlama responses.
- Error handling for connection issues.

Tested the four features:
- Generate Code
- Explain Code
- Debug Code
- Optimize Code

## Task 5 – Prompt Engineering

Created separate prompt templates for all four assistant features.

The prompts instruct CodeLlama to provide:
- Clear responses
- Structured explanations
- Readable Python code
- Error identification and corrections
- Code improvement suggestions

## Observations

### 1. Why is Ollama useful for running CodeLlama locally?

Ollama allows us to download and run language models on our local computer. It provides a simple way to interact with models without depending on a cloud-based API.

### 2. What is the role of prompt engineering?

Prompt engineering helps guide the model to perform specific tasks. Clear instructions improve the structure, readability and relevance of generated responses.

### 3. What are the advantages of a coding assistant?

A coding assistant helps developers generate code, understand existing code, identify possible errors and improve code quality.

## How to Run the Application

### Step 1 – Install Dependencies

```powershell
py -3.14 -m pip install -r requirements.txt
```

### Step 2 – Start Ollama

Make sure Ollama is running.

### Step 3 – Verify the Model

```powershell
ollama list
```

Ensure that `codellama:7b` is available.

### Step 4 – Run Streamlit

```powershell
py -3.14 -m streamlit run app.py
```

### Step 5 – Use the Application

1. Select the required task.
2. Enter a prompt or Python code.
3. Click Submit.
4. View the CodeLlama response.

## Conclusion

This assignment demonstrates how to build a local AI Coding Assistant using CodeLlama and Ollama. It combines Python, prompt engineering and Streamlit to provide code generation, explanation, debugging and optimization features.