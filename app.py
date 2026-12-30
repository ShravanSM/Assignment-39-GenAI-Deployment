
import streamlit as st
import os
from groq import Groq


# ==========================================
# CONFIGURATION
# ==========================================

MODEL_NAME = "openai/gpt-oss-20b"

st.set_page_config(
    page_title="GenAI Coding Assistant",
    page_icon="💻",
    layout="wide"
)


# ==========================================
# GROQ API CONNECTION
# ==========================================

def get_groq_client():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets["GROQ_API_KEY"]
        except Exception:
            api_key = None

    if not api_key:
        st.error(
            "Groq API key not found. "
            "Please configure GROQ_API_KEY in Streamlit Secrets."
        )
        return None

    return Groq(api_key=api_key)


# ==========================================
# MODEL RESPONSE
# ==========================================

def get_model_response(prompt):

    client = get_groq_client()

    if client is None:
        return None

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


# ==========================================
# CODE ASSISTANT FEATURES
# ==========================================

def generate_code(user_input):

    prompt = f"""
You are an expert Python programmer.

Generate Python code for this request:

{user_input}

Instructions:
1. Write correct and readable Python code.
2. Use meaningful variable names.
3. Include comments where necessary.
4. Explain the solution briefly.
"""

    return get_model_response(prompt)


def explain_code(user_input):

    prompt = f"""
You are a Python programming teacher.

Explain the following code in simple words:

{user_input}

Instructions:
1. Explain what the code does.
2. Explain the important lines.
3. Describe the expected output.
4. Use a clear structure.
"""

    return get_model_response(prompt)


def debug_code(user_input):

    prompt = f"""
You are an expert Python debugging assistant.

Find and fix errors in this code:

{user_input}

Instructions:
1. Identify the actual error.
2. Explain why it occurs.
3. Provide corrected Python code.
4. Explain the correction.
"""

    return get_model_response(prompt)


def optimize_code(user_input):

    prompt = f"""
You are a Python code optimization assistant.

Review this code:

{user_input}

Instructions:
1. Identify areas for improvement.
2. Suggest better coding practices.
3. Provide an optimized version.
4. Explain the improvements.
5. Preserve the original output and behavior.
"""

    return get_model_response(prompt)


# ==========================================
# STREAMLIT APPLICATION
# ==========================================

st.title("💻 GenAI Coding Assistant")

st.write(
    "An AI-powered coding assistant for "
    "generating, explaining, debugging "
    "and optimizing Python code."
)

st.info(f"Model: {MODEL_NAME} | Provider: Groq")


task_type = st.selectbox(
    "Select Task Type",
    [
        "Generate Code",
        "Explain Code",
        "Debug Code",
        "Optimize Code"
    ]
)


user_input = st.text_area(
    "Enter your prompt or Python code:",
    height=220,
    placeholder="Enter your coding request or paste Python code here..."
)


if st.button("Submit", type="primary"):

    if not user_input.strip():

        st.warning("Please enter a prompt or Python code.")

    else:

        try:

            with st.spinner("AI assistant is processing your request..."):

                if task_type == "Generate Code":
                    result = generate_code(user_input)

                elif task_type == "Explain Code":
                    result = explain_code(user_input)

                elif task_type == "Debug Code":
                    result = debug_code(user_input)

                else:
                    result = optimize_code(user_input)

            if result:
                st.subheader("AI Assistant Response")
                st.markdown(result)

        except Exception as e:

            st.error(f"Error while processing request: {e}")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Assignment 39 | GenAI App Deployment"
)
