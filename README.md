# Assignment 39: GenAI App Deployment

## Project Overview

This project is a GenAI-powered Coding Assistant built using Python, Streamlit, and the Groq API.

The application helps users:

- Generate Python code.
- Explain existing code.
- Debug Python code.
- Optimize code.

**Model:** `openai/gpt-oss-20b`  
**Framework:** Streamlit  
**AI Provider:** Groq

## Project Structure

```text
Assignment-39/
│
├── app.py
├── requirements.txt
└── README.md
```

## Task 1: Deployment on Streamlit Community Cloud

**Status: Completed**

The application was successfully deployed on Streamlit Community Cloud.

**Live Application:**

https://assignment-39-genai-deployment-fmqefg7gl84pzgihaeen5e.streamlit.app/

The live application was tested successfully. It accepts user prompts and generates AI-powered responses using the Groq API.

## Task 2: Deployment on Hugging Face Spaces

**Status: Not completed as an interactive deployment**

Hugging Face Spaces was explored as an alternative deployment platform.

The available free account does not support the required interactive Docker-based Streamlit hosting. This deployment requires a PRO subscription.

To avoid additional costs, the interactive Hugging Face deployment was not pursued.

The working interactive application remains available through Streamlit Community Cloud.

## Task 3: Comparison of Deployment Platforms

### 1. Streamlit Community Cloud vs Hugging Face Spaces

| Feature                     | Streamlit Community Cloud     | Hugging Face Spaces                    |
| --------------------------- | ----------------------------- | -------------------------------------- |
| Main purpose                | Deploy Streamlit applications | Host and share ML/AI applications      |
| Streamlit support           | Direct support                | Docker-based setup                     |
| Free hosting                | Yes, with limits              | Depends on Space type and account plan |
| Interactive AI applications | Yes                           | Yes, with supported compute            |
| GitHub integration          | Yes                           | Yes                                    |

### 2. Pros and Cons

**Streamlit Community Cloud**

Pros:

- Easy deployment from GitHub.
- Direct support for Streamlit applications.
- Free hosting option.
- Simple secrets management.

Cons:

- Resource and usage limits.
- Applications may sleep when inactive.

**Hugging Face Spaces**

Pros:

- Useful platform for sharing AI and ML projects.
- GitHub integration.
- Supports different application types.
- Useful for showcasing machine learning models.

Cons:

- Hosting options depend on the selected SDK and account plan.
- Interactive Docker-based Streamlit hosting requires a paid plan for personal accounts.

### 3. When to Use Which Platform

- Use Streamlit Community Cloud for quickly deploying interactive Streamlit applications.
- Use Hugging Face Spaces for showcasing AI/ML applications, models, and demos.

## Conclusion

The GenAI Coding Assistant was successfully deployed and tested on Streamlit Community Cloud.

Hugging Face Spaces was evaluated, but interactive deployment was not completed because of the account's free-plan limitations.

The project demonstrates how a GenAI application can be deployed and made accessible online.
