# Assignment 39: GenAI App Deployment

## Project Overview

A GenAI-powered Coding Assistant built using Python, Streamlit, and the Groq API.

The application helps users generate, explain, debug, and optimize Python code using AI.

### Technology Stack

- Python
- Streamlit
- Groq API
- GitHub
- Hugging Face Spaces

**AI Model:** `openai/gpt-oss-20b`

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

The GenAI Coding Assistant was successfully deployed on Streamlit Community Cloud.

**Live Application:**

https://assignment-39-genai-deployment-7ozvbubfmbgpf2fahhporb.streamlit.app/

### Features

- Generate Python Code
- Explain Existing Code
- Debug Python Programs
- Optimize Code

The live application was tested successfully. It accepts user prompts and generates AI responses using the Groq API.

## Task 2: Deployment on Hugging Face Spaces

**Status: Static Space Published**

The project was published on Hugging Face Spaces using the Static SDK.

**Hugging Face Space:**

[https://huggingface.co/spaces/shravansm24/genai-coding-assistant]

The Space contains:

- Project title and description.
- Application features.
- Technology stack.
- Link to the interactive Streamlit application.

The Static Space serves as a project showcase. Interactive AI generation is provided through the Streamlit Cloud deployment.

## Task 3: Comparison of Deployment Platforms

### 1. Streamlit Community Cloud vs Hugging Face Spaces

| Feature                     | Streamlit Community Cloud     | Hugging Face Spaces                  |
| --------------------------- | ----------------------------- | ------------------------------------ |
| Main purpose                | Deploy Streamlit applications | Host and showcase AI/ML applications |
| GitHub integration          | Yes                           | Yes                                  |
| Streamlit support           | Direct support                | Docker-based setup                   |
| Static hosting              | Not its main purpose          | Yes                                  |
| Interactive AI applications | Yes                           | Yes, with supported compute          |

### 2. Pros and Cons

**Streamlit Community Cloud**

Pros:

- Easy deployment using GitHub.
- Direct support for Streamlit applications.
- Free hosting option.
- Simple secrets management.

Cons:

- Resource and usage limits.
- Applications may sleep when inactive.

**Hugging Face Spaces**

Pros:

- Useful for sharing AI and ML projects.
- Supports different application types.
- GitHub integration.
- Good platform for showcasing AI projects.

Cons:

- Hosting options depend on the selected SDK and account plan.
- Interactive Docker-based Streamlit hosting requires a paid plan for personal accounts.

### 3. When to Use Which Platform

- Use Streamlit Community Cloud for deploying interactive Streamlit applications.
- Use Hugging Face Spaces for showcasing AI/ML projects, models, and application demos.

## Conclusion

The GenAI Coding Assistant was successfully deployed and tested on Streamlit Community Cloud.

The project was also published on Hugging Face Spaces as a Static Space showcase, linking users to the interactive application.

This assignment demonstrates the deployment and presentation of a GenAI application using cloud platforms.
