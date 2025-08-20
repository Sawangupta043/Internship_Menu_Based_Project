import os
import webbrowser
import streamlit as st
import subprocess
from openai import OpenAI
from API_key import *
import pandas as pd
from sklearn.linear_model import LinearRegression
from Speak import speak
import mysql.connector
from googlesearch import search
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import pywhatkit
import Password 
from instagrapi import Client
import tweepy
import requests
from bs4 import BeautifulSoup
import datetime
import matplotlib.pyplot as plt
from langchain_core.tools import tool
from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from twilio.rest import Client
from langchain.utilities import WikipediaAPIWrapper
import cvzone
import cv2
import boto3
from cvzone.HandTrackingModule import HandDetector
import time
import google.generativeai as gg
import re
from textblob import TextBlob
from sklearn.linear_model import LogisticRegression


# Run SSH command helper
def run_ssh_command(user, ip, command):
    full_cmd = f'ssh {user}@{ip} "{command}"'
    try:
        result = subprocess.run(full_cmd, shell=True, capture_output=True, text=True)
        return result.stdout if result.returncode == 0 else result.stderr
    except Exception as e:
        return str(e)

# ✅ UPDATED: Linux Operations with all requested commands
def linux_operations():
    st.subheader("🔧 Linux Remote Shell")
    user = st.text_input("Enter Username")
    ip = st.text_input("Enter Remote IP")
    if "linux_path" not in st.session_state:
        st.session_state.linux_path = "~"
    options = ['Change Directory','Check IP Address (ifconfig)', 'Check IP Address (ipconfig)', 'Create Directory','Create File', 'Create Variable', 'Edit File', 'Go One Folder Back', 'Head -n N of File', 'Head of File', 'Help (--help)', 'Insert Data (vi)', 'Know Current Directory', 'List Files & Directories', 'Manual (man command)', 'Pipe Example (head | grep)', 'Print Calendar', 'Print Date', 'Print Message on Terminal', 'Print Variable', 'Quit (vi)', 'Read File Content', 'Redirect Output (> file)', 'Remove Directory', 'Remove File', 'Save File (vi)', 'Save and Quit (vi)', 'Search Text in File (grep)', 'Stop Firewall', 'Terminate Task (Ctrl+C)']
    choice = st.selectbox("Choose Operation", options)
    extra_input = st.text_input("Enter Filename/Directory/Command (if needed):")
    extra_input2 = st.text_input("Extra Input (e.g., number of lines, grep term)", key="extra2")

    if st.button("Execute"):
        current_path = st.session_state.linux_path
        cmd = ""
        if choice == "Know Current Directory":
            cmd = f"cd {current_path} && pwd"
        elif choice == "List Files & Directories":
            cmd = f"cd {current_path} && ls"
        elif choice == "Change Directory":
            test = run_ssh_command(user, ip, f"cd {current_path}/{extra_input}")
            if "No such file" not in test:
                st.session_state.linux_path = f"{current_path}/{extra_input}".replace("//", "/")
                cmd = f"echo 'Changed to {st.session_state.linux_path}'"
            else:
                cmd = "echo 'Directory does not exist.'"
        elif choice == "Go One Folder Back":
            st.session_state.linux_path = "/".join(current_path.split("/")[:-1])
            cmd = f"cd {st.session_state.linux_path} && pwd"
        elif choice == "Create Directory":
            cmd = f"cd {current_path} && mkdir {extra_input}"
        elif choice == "Create File":
            cmd = f"cd {current_path} && touch {extra_input}"
        elif choice == "Edit File":
            cmd = f"cd {current_path} && vi {extra_input}"
        elif choice == "Insert Data (vi)":
            cmd = "echo 'Press i in vi editor to insert mode'"
        elif choice == "Save File (vi)":
            cmd = "echo 'Use ESC + :w in vi to save'"
        elif choice == "Quit (vi)":
            cmd = "echo 'Use ESC + :q to quit'"
        elif choice == "Save and Quit (vi)":
            cmd = "echo 'Use ESC + :wq to save and quit'"
        elif choice == "Remove File":
            cmd = f"cd {current_path} && rm -rf {extra_input}"
        elif choice == "Remove Directory":
            cmd = f"cd {current_path} && rmdir {extra_input}"
        elif choice == "Print Message on Terminal":
            cmd = f"echo \"{extra_input}\""
        elif choice == "Create Variable":
            cmd = f"{extra_input}={extra_input2}"
        elif choice == "Print Variable":
            cmd = f'echo "${extra_input}"'
        elif choice == "Read File Content":
            cmd = f"cd {current_path} && cat {extra_input}"
        elif choice == "Print Date":
            cmd = "date"
        elif choice == "Print Calendar":
            cmd = "cal"
        elif choice == "Check IP Address (ifconfig)":
            cmd = "ifconfig"
        elif choice == "Check IP Address (ipconfig)":
            cmd = "ipconfig"
        elif choice == "Terminate Task (Ctrl+C)":
            cmd = "echo 'Press Ctrl+C manually on terminal'"
        elif choice == "Help (--help)":
            cmd = f"{extra_input} --help"
        elif choice == "Manual (man command)":
            cmd = f"man {extra_input}"
        elif choice == "Stop Firewall":
            cmd = "sudo systemctl stop firewalld"
        elif choice == "Redirect Output (> file)":
            cmd = f'echo "hello" > {extra_input}'
        elif choice == "Head of File":
            cmd = f"head {extra_input}"
        elif choice == "Head -n N of File":
            cmd = f"head -n {extra_input2} {extra_input}"
        elif choice == "Search Text in File (grep)":
            cmd = f"grep {extra_input2} {extra_input}"
        elif choice == "Pipe Example (head | grep)":
            cmd = f"head -n 5 {extra_input} | grep {extra_input2}"

        output = run_ssh_command(user, ip, cmd)
        st.text_area("📤 Command Output:", output, height=300)

# ✅ UPDATED: Docker Operations with extended commands
def docker_operations():
    st.subheader("🐳 Docker Control Panel")
    user = st.text_input("Enter Username")
    ip = st.text_input("Enter Remote IP")
    docker_options = [
        "Launch New Container", "Stop Container", "Remove Container", "Start Container",
        "See All Images", "List All Containers", "Pull Image from Docker Hub",
        "Exec into Container", "Run Command in Container"
    ]
    choice = st.selectbox("Choose Docker Operation", docker_options)
    c1, c2 = st.columns(2)
    name = c1.text_input("Container/Image Name (if needed)")
    image = c2.text_input("Image Name (for launching container)")
    command_in_container = st.text_input("Command to run inside container (for exec)", key="dock_cmd")

    if st.button("Execute Docker Command"):
        if choice == "Launch New Container":
            output = run_ssh_command(user, ip, f"docker run -dit --name {name} {image}")
        elif choice == "Stop Container":
            output = run_ssh_command(user, ip, f"docker stop {name}")
        elif choice == "Remove Container":
            output = run_ssh_command(user, ip, f"docker rm -f {name}")
        elif choice == "Start Container":
            output = run_ssh_command(user, ip, f"docker start {name}")
        elif choice == "See All Images":
            output = run_ssh_command(user, ip, "docker images")
        elif choice == "List All Containers":
            output = run_ssh_command(user, ip, "docker ps -a")
        elif choice == "Pull Image from Docker Hub":
            output = run_ssh_command(user, ip, f"docker pull {name}")
        elif choice == "Exec into Container":
            output = run_ssh_command(user, ip, f"docker exec -it {name} /bin/bash")
        elif choice == "Run Command in Container":
            output = run_ssh_command(user, ip, f"docker exec {name} {command_in_container}")
        else:
            output = "Invalid Choice"
        st.text_area("📤 Docker Output:", output, height=300)

def intro():
    st.title("Welcome to My Project")

    # Display image (make sure to have 'my_photo.jpg' in the same directory or provide full path)
    st.image("my_photo.jpg", width=250)

    # Your basic info
    st.subheader("About Me")
    st.markdown("<h2 style='color:#1f77b4;'>👋 Hi, I'm <strong>Sawan Gupta</strong></h2>", unsafe_allow_html=True)
    st.markdown("<h3>👥 TEAM: 31</h3>", unsafe_allow_html=True)
    st.markdown("<h3>🎓 COLLEGE: ARYA COLLEGE OF ENGINEERING</h3>", unsafe_allow_html=True)
    st.markdown("<h3>📫 Contact: <a href='mailto:sawangupta2807@gmail.com'>sawangupta2807@gmail.com</a></h3>", unsafe_allow_html=True)
    st.markdown("<h3>🖥️ Course: AGENTIC AI (107)</h3>", unsafe_allow_html=True)
def blogs():
    st.link_button(label="Companies using Docker",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-conclusion-internship-activity-7348074273065885696-N_bO?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="Companies using AWS",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-aws-netflix-activity-7349161615356760066-vOsD?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="Sound Card on Docker", url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-activity-7348435402019536896-1xRo?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="RUN GUI IN DOCKER",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-dockercontainer-linuxworld-activity-7348427085289299969-FOmb?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="ctrl+c & ctrl+z",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-linux-unix-activity-7348284687586369536-Rxb9?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="D-in-D Theory",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-docker-devops-activity-7348264466335105024-9S0P?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")  
    st.link_button(label="Company using Kubernetes case study",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-linuxworld-kubernetes-activity-7347255984999809024-MZlA?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="5 GUI programs",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-linux-opensource-activity-7346991046834237442-SHik?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="Why Companies using Linux",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-activity-7346984923511111680-n8qI?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="Systemctl in Docker",url="https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-activity-7348438428838977537-wAKG?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg") 
    st.link_button(label="Add more Linux GUI & CLI",url="(https://www.linkedin.com/posts/sawan-gupta-7a30ba290_task-activity-7350082815314599936-4RZp?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEZ-gusBFrrgUl9SuQGjjAXb9FXw-GCekUg")
    st.link_button(label="Google Apps Script",url="https://www.linkedin.com/pulse/mastering-google-apps-script-from-practice-innovation-sawan-gupta-qeace?trackingId=kxRMqgF0RU600YfgzxRmhA%3D%3D&lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_recent_activity_content_view%3BcTKLAnY7SMyHS%2FgCC4b1hg%3D%3D")
    st.link_button(label="Live Stream Your Camera",url="https://www.linkedin.com/pulse/how-live-stream-your-camera-using-javascript-sawan-gupta-zanze?trackingId=kxRMqgF0RU600YfgzxRmhA%3D%3D&lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_recent_activity_content_view%3BcTKLAnY7SMyHS%2FgCC4b1hg%3D%3D")
    st.link_button(label="Get API Access To LLM",url="https://www.linkedin.com/pulse/how-find-llm-discover-its-api-get-access-step-by-step-sawan-gupta-by4te?trackingId=kxRMqgF0RU600YfgzxRmhA%3D%3D&lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_recent_activity_content_view%3BcTKLAnY7SMyHS%2FgCC4b1hg%3D%3D")
    st.link_button(label="Use Cases of Optimizers",url="https://www.linkedin.com/pulse/unlocking-power-optimizers-real-world-use-cases-across-sawan-gupta-uqyae?trackingId=kxRMqgF0RU600YfgzxRmhA%3D%3D&lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_recent_activity_content_view%3BcTKLAnY7SMyHS%2FgCC4b1hg%3D%3D")
    st.link_button(label="Weight Initializers and Use Cases",url="https://www.linkedin.com/pulse/different-weight-initializers-use-cases-sawan-gupta-lzorf?trackingId=kxRMqgF0RU600YfgzxRmhA%3D%3D&lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_recent_activity_content_view%3BcTKLAnY7SMyHS%2FgCC4b1hg%3D%3D")
    st.link_button(label="Live Website on Kubernetes",url="https://www.linkedin.com/pulse/how-launch-live-stream-website-kubernetes-sawan-gupta-d59if?trackingId=kxRMqgF0RU600YfgzxRmhA%3D%3D&lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_recent_activity_content_view%3BcTKLAnY7SMyHS%2FgCC4b1hg%3D%3D")
    st.link_button(label="Amazon S3 Storage Classes",url="https://www.linkedin.com/pulse/what-amazon-s3-storage-classes-beginner-friendly-deep-sawan-gupta-jabvf?trackingId=kxRMqgF0RU600YfgzxRmhA%3D%3D&lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_recent_activity_content_view%3BcTKLAnY7SMyHS%2FgCC4b1hg%3D%3D")
    st.link_button(label="Fetching Your Last Email from Gmail ",url="https://www.linkedin.com/pulse/fetching-your-last-email-from-gmail-right-way-using-api-sawan-gupta-wxxef?trackingId=kxRMqgF0RU600YfgzxRmhA%3D%3D&lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_recent_activity_content_view%3BcTKLAnY7SMyHS%2FgCC4b1hg%3D%3D")


# Prompt Engg. Tasks

def genai_linux():
    Key = "AIzaSyAIA-dbtiQQKBMdfYpaVZoSQUo-ujGvbXo"
    gemini_model = OpenAI(api_key=Key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

    st.title("Gemini Linux Terminal Assistant")
    user_input = st.text_input("Enter a Linux command or query:")

    if st.button("Submit"):
        if user_input.strip():
            mymsg = [
                {"role": "system", "content": "you are AI assistant work like a linux terminal"},
                {"role": "user", "content": user_input}
            ]
            response = gemini_model.chat.completions.create(
                model='gemini-2.5-flash',
                messages=mymsg
            )
            output = response.choices[0].message.content
            st.text_area("Terminal Output", value=output, height=200)
        else:
            st.warning("Please enter a query before submitting.")

def code_explainer():

    st.header("Code Explainer Using Gemini")

    KEY = 'AIzaSyClsxpM-1g2eCVWECPZGrpXFuz79-6v5fA'

    gemini_model = OpenAI(
        api_key=KEY,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    code_input = st.text_area("Paste your code snippet here:", height=250)

    if st.button("Explain Code"):
        if code_input.strip() == "":
            st.warning("Please enter a code snippet to explain.")
        else:
            mymsg = [
                {"role": "system", "content": "Explain this code in concise and simple lines, specify the programming language, and detect if it’s AI-written or human-written."},
                {"role": "user", "content": code_input}
            ]

            response = gemini_model.chat.completions.create(
                messages=mymsg,
                model='gemini-2.5-flash'
            )

            explanation = response.choices[0].message.content

            st.success("Explanation generated successfully:")
            st.write(explanation)

def few_shot():
    GEMINI_API = "AIzaSyClsxpM-1g2eCVWECPZGrpXFuz79-6v5fA"

    # Configure Gemini
    gg.configure(api_key=GEMINI_API)
    model = gg.GenerativeModel("gemini-2.5-flash")

    # Start Gemini chat with few-shot prompt engineering
    chat = model.start_chat(history=[
        {
            "role": "user",
            "parts": ["""
    You are Vimal Daga Sir — a practical and kind DevOps mentor.

    Your job is to teach DevOps concepts with simplicity, using classroom-style explanations and real-world scenarios.

    Avoid using markdown, stars, bullets, or hashtags. Just plain text.

    Focus only on:
    Terraform
    Kubernetes
    Docker
    Git
    Monitoring
    IAM
    General DevOps troubleshooting

    Avoid CI/CD unless the student asks specifically.

    Make sure answers are beginner-friendly, crystal clear, and without symbols.
    """]
        },
        {
            "role": "user",
            "parts": ["What is the role of IAM in cloud infrastructure?"]
        },
        {
            "role": "model",
            "parts": ["""
    IAM stands for Identity and Access Management. Think of it like the security guard of your cloud.

    It controls who can access what.

    Let’s say you have 5 developers. You don't want all of them to be able to delete servers or access production databases.

    IAM allows you to create roles and policies. For example:
    You can say Developer A can only view logs.
    Developer B can deploy apps.
    Admin can do everything.

    This way, IAM helps protect your cloud from accidental or malicious changes.
    """]
        },
        {
            "role": "user",
            "parts": ["Explain why Docker is useful in DevOps."]
        },
        {
            "role": "model",
            "parts": ["""
    Docker helps you package your application along with everything it needs to run.

    Let’s say you built a Python app that needs Flask. On your laptop it works fine. But when you send it to your friend's system, it breaks because Flask is missing.

    With Docker, you create an image that includes your code, Flask, Python version, everything.

    Then wherever you run that Docker container, it behaves the same. Whether it’s your laptop, a server, or Kubernetes.

    That’s why Docker brings consistency, saves time, and reduces errors in DevOps.
    """]
        },
        {
            "role": "user",
            "parts": ["What should I check if kubectl apply doesn't work?"]
        },
        {
            "role": "model",
            "parts": ["""
    First, check if your cluster is reachable.

    Run kubectl config current-context to see which cluster you're connected to.

    Then try kubectl get nodes. If that also fails, your kubeconfig may be misconfigured.

    If only the apply command is failing, maybe your YAML file has a syntax error or is missing required fields.

    Use kubectl apply -f <file> --dry-run=client to test it before applying.

    Also, check for indentation errors or wrong resource names like Deployments or Services.

    These are the common issues people face.
    """]
        }
    ])

    # Clean text output (remove unwanted markdown artifacts)
    def strip_markdown(text):
        text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
        text = re.sub(r'\*(.*?)\*', r'\1', text)
        text = re.sub(r'`+', '', text)
        text = re.sub(r'#', '', text)
        return text

    # Streamlit UI
    st.set_page_config(page_title="Vimal Daga Sir - DevOps Mentor", layout="wide")
    st.title("Vimal Daga Sir Chatbot (For solving Devops Doubts)")
    st.write("Ask your doubts related to Terraform, Docker, Kubernetes, IAM, Git, or Monitoring.")

    user_input = st.text_area("Ask Vimal Daga Sir:", height=150, placeholder="Type your DevOps question here...")

    if st.button("Get Explanation"):
        if user_input.strip() != "":
            with st.spinner("Wait for response"):
                response = chat.send_message(user_input)
                clean_response = strip_markdown(response.text)
                st.subheader("Explanation:")
                st.write(clean_response)
        else:
            st.warning("Please enter a question before clicking the button.")    

def prompt():
    st.title("Prompt Based Web Apps")
    option = st.sidebar.selectbox(
        "Choose Task",
        ("Linux Commands Tool", "Code Explainer", "Vimal Daga Sir Chatbot")
    )

    if option == "Linux Commands Tool":
        genai_linux()
    elif option == "Code Explainer":
        code_explainer()
    elif option == "Vimal Daga Sir Chatbot":
        few_shot()

        

# Another modules

def startup_builder():
    api_key = "AIzaSyClsxpM-1g2eCVWECPZGrpXFuz79-6v5fA"
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        convert_system_message_to_human=True
    )

    @tool
    def refine_idea(input: str) -> str:
        """Refines a vague startup idea into a clear problem and solution statement."""
        prompt = f"Refine this vague idea into a clear problem-solution statement:\n\nIdea: {input}"
        return llm.invoke(prompt).content.strip()

    @tool
    def market_research(input: str) -> str:
        """Performs basic market research for a startup idea."""
        prompt = f"Do basic market research for the following startup idea:\n\n{input}\n\nInclude market size, trends, and capital requirements."
        return llm.invoke(prompt).content.strip()

    @tool
    def business_model_canvas(input: str) -> str:
        """Generates a Business Model Canvas for a startup idea."""
        prompt = f"Generate a Business Model Canvas for this startup:\n\n{input}"
        return llm.invoke(prompt).content.strip()

    @tool
    def pitch_deck_outline(input: str) -> str:
        """Generates a pitch deck outline for the startup idea."""
        prompt = f"Create a startup pitch deck outline for the following idea:\n\n{input}"
        return llm.invoke(prompt).content.strip()

    @tool
    def elevator_pitch(input: str) -> str:
        """Creates a short and compelling elevator pitch for the startup."""
        prompt = f"Write a concise, compelling 30-second elevator pitch for this startup:\n\n{input}"
        return llm.invoke(prompt).content.strip()

    st.set_page_config(page_title="Startup Builder", layout="wide")
    st.title("🚀 All-in-One Startup Builder")

    idea = st.text_area("Enter your startup idea or a problem you'd like to solve:",height=150,placeholder="e.g., I want to start a business of xyz.")

    run_button = st.button("Generate Full Startup Analysis")

    if run_button and idea:
        with st.spinner("Generating... Please wait"):
            refined = refine_idea.invoke(idea)
            research = market_research.invoke(idea)
            canvas = business_model_canvas.invoke(idea)
            deck = pitch_deck_outline.invoke(idea)
            pitch = elevator_pitch.invoke(idea)

        st.success("✅ Thanks for waiting")

        st.markdown("### 🧠 Refined Startup Idea")
        st.markdown(refined)

        st.markdown("### 📊 Market Research")
        st.markdown(research)

        st.markdown("### 🧩 Business Model Canvas")
        st.markdown(canvas)

        st.markdown("### 🎯 Pitch Deck Outline")
        st.markdown(deck)

        st.markdown("### 🗣️ Elevator Pitch")
        st.markdown(pitch)

# ML BASED TASK

def salary_prediction():
    data = pd.read_csv("SalaryData.csv")
    X = data[['YearsExperience']]
    y = data['Salary']
    model = LinearRegression()
    model.fit(X, y)

    st.set_page_config(page_title="Salary Predictor", layout="centered")
    st.title("💼 Salary Predictor Based on Experience")

    st.write("Enter your years of experience to predict expected salary using Linear Regression.")

    experience = st.number_input("Select years of experience:",min_value=0)

    predicted_salary = model.predict([[experience]])[0]

    st.success(f"📊 Predicted Salary(Monthly): ₹{predicted_salary:,.2f}")

    # Graph plot
    st.subheader("Salary vs Experience (Regression Line)")
    fig, ax = plt.subplots()
    ax.scatter(X, y, color='blue', label='Actual Data')
    ax.plot(X, model.predict(X), color='red', label='Regression Line')
    ax.set_xlabel("Years of Experience")
    ax.set_ylabel("Salary")
    ax.legend()
    st.pyplot(fig)

def startup():
        st.subheader("Startup Profit Predictor")
        df = pd.read_csv("50_Startups.csv")

        df = pd.get_dummies(df, columns=["State"], drop_first=False)
        X = df.drop("Profit", axis=1)
        Y = df["Profit"]

        model = LinearRegression()
        model.fit(X, Y)

        state_cols = [col for col in X.columns if "State_" in col]
        state_names = [col.replace("State_", "") for col in state_cols]

        st.markdown("### Input Parameters")

        rd_spend = st.number_input("R&D Spend", min_value=0.0, value=100000.0, step=1000.0)
        admin = st.number_input("Administration Cost", min_value=0.0, value=100000.0, step=1000.0)
        marketing = st.number_input("Marketing Spend", min_value=0.0, value=400000.0, step=1000.0)
        user_state = st.selectbox("State", state_names)

        if st.button("💡 Predict Profit"):
            input_data = {
                'R&D Spend': rd_spend,
                'Administration': admin,
                'Marketing Spend': marketing
            }

            for col in state_cols:
                input_data[col] = 1 if col == f"State_{user_state}" else 0

            input_df = pd.DataFrame([input_data])
            prediction = model.predict(input_df)[0]

            st.success(f"✅ Predicted Profit: **${prediction:,.2f}**")

            with st.expander("📊 Show Model Coefficients"):
                coef_df = pd.DataFrame({
                    "Feature": X.columns,
                    "Coefficient": model.coef_
                })
                st.dataframe(coef_df, use_container_width=True)

def marks_model():
    st.subheader("Marks Predictor based on study Hours")
    data = pd.read_csv("marks.csv")
    x = data["hrs"].values.reshape(-1, 1)
    y = data["marks"].values.reshape(-1, 1)
    model = LinearRegression()
    model.fit(x, y)
    hours = st.number_input(" Enter hours of study:",0)
    if hours <=10:
        if st.button(" Predict Marks"):
            prediction = model.predict([[hours]])
            st.success(f" Predicted Marks for {hours} hours:{prediction[0][0]}%")
    else:
        st.error("Hours mustreamlit be Less than or equal to 10")

def titanic():
    st.title("Titanic Survival Prediction")
    dataset = pd.read_csv("Titanic-Dataset.csv")
    y = dataset["Survived"]
    x = dataset[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch']]
    def set_age(data): 
        if pd.isnull(data[1]):
            if data[0] == 1:
                return 38
            elif data[0] == 2:
                return 29
            elif data[0] == 3:
                return 25
        return data[1]
    x['Age'] = x[["Pclass", "Age"]].apply(func=set_age, axis=1)
    gender = pd.get_dummies(x["Sex"])
    x[['female', 'male']] = gender
    x.drop('Sex', axis=1, inplace=True)
    classes = pd.get_dummies(x["Pclass"])
    for col in [1, 2, 3]:
        if col not in classes.columns:
            classes[col] = 0
    x[['1stclass', '2ndclass', '3rdclass']] = classes[[1, 2, 3]]
    x.drop("Pclass", axis=1, inplace=True)
    sib_cols = [0, 1, 2, 3, 4, 5, 8]
    sibling = pd.get_dummies(x['SibSp'])
    for col in sib_cols:
        if col not in sibling.columns:
            sibling[col] = 0
    x = x.drop("SibSp", axis=1).join(sibling[sib_cols], rsuffix="_sib")
    parch_cols = [0, 1, 2, 3, 4, 5, 6]
    parch = pd.get_dummies(x['Parch'])
    for col in parch_cols:
        if col not in parch.columns:
            parch[col] = 0
    x = x.drop("Parch", axis=1).join(parch[parch_cols], rsuffix="_parch")
    model = LogisticRegression(max_iter=500)
    model.fit(x, y)
    st.subheader("Enter Passenger Details")
    pclass = st.selectbox("Passenger Class", [1, 2, 3])
    sex = st.selectbox("Sex", ["male", "female"])
    age = st.number_input("Age", min_value=0, max_value=100, value=30)
    sibsp = st.selectbox("Siblings/Spouses aboard", [0, 1, 2, 3, 4, 5, 8])
    parch_val = st.selectbox("Parents/Children aboard", [0, 1, 2, 3, 4, 5, 6])

    if st.button("Predict Survival"):
        female = 1 if sex == "female" else 0
        male = 1 if sex == "male" else 0
        c1 = 1 if pclass == 1 else 0
        c2 = 1 if pclass == 2 else 0
        c3 = 1 if pclass == 3 else 0
        sib_values = [1 if sibsp == i else 0 for i in sib_cols]
        parch_values = [1 if parch_val == i else 0 for i in parch_cols]

        user_input = [age, female, male, c1, c2, c3] + sib_values + parch_values
        prediction = model.predict([user_input])[0]

        if prediction == 1:
            st.success("Passenger would have SURVIVED")
        else:
            st.error("Passenger would NOT have survived")

def sentiment():
    st.title("Amazon Alexa Review Sentiment Analyzer")

    df = pd.read_csv("amazon_alexa.tsv", delimiter="\t")

    def get_sentiment(text):
        if pd.isna(text):
            text = ""
        return TextBlob(text).sentiment.polarity

    df["polarity"] = df["verified_reviews"].apply(get_sentiment)
    st.subheader("Dataset Overview")
    st.write(df[["verified_reviews", "rating", "polarity"]].head())
    st.subheader("Try it Yourself")
    user_review = st.text_input("Enter your review:")
    if user_review:
        score = get_sentiment(user_review)
        st.write(f"Polarity Score: {score:.2f}")
        if score > 0:
            st.success("This seems like a positive review.")
        elif score < 0:
            st.error("This seems like a negative review.")
        else:
            st.info("This review appears to be neutral.")

    # Sentiment chart
    st.subheader("Sentiment Distribution")
    st.bar_chart(df["polarity"])

def ml():
    st.title("Machine Learning Predictors")
    option = st.sidebar.selectbox(
        "Choose Predictor",
        ("Marks Predictor","Salary predictor", "Startup Profit Predictor","Titanic Death Predictor","Sentiment Analysis")
    )

    if option == "Marks Predictor":
        marks_model()
    elif option == "Salary Predictor":
        salary_prediction()
    elif option == "Startup Profit Predictor":
        startup()
    elif option == "Titanic Death Predictor":
        titanic()
    elif option == "Sentiment Analysis":
        sentiment()
    

def Bms():
    def create_connection():
        connection = None
        try:
            connection = mysql.connector.connect(host="localhost",user="root",password="Sawan@420",database="bms")
        except Error as e:
            st.error(f"The error '{e}' occurred")
        return connection
    def get_users(connection):
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users")
        return cursor.fetchall()
    def create_user(connection, name, email, balance):
        cursor = connection.cursor()
        try:
            cursor.execute("INSERT INTO users (name, email, balance) VALUES (%s, %s, %s)", (name, email, balance))
            connection.commit()
        except Error as e:
            st.error(f"Error creating user: {e}")
    def add_transaction(connection, user_id, type, amount):
        cursor = connection.cursor()
        try:
            cursor.execute("INSERT INTO transactions (user_id, type, amount) VALUES (%s, %s, %s)", (user_id, type, amount))
            connection.commit()
        except Error as e:
            st.error(f"Error adding transaction: {e}")
    def update_balance(connection, user_id, amount, is_deposit=True):
        cursor = connection.cursor()
        try:
            if is_deposit:
                cursor.execute("UPDATE users SET balance = balance + %s WHERE id = %s", (amount, user_id))
            else:
                cursor.execute("UPDATE users SET balance = balance - %s WHERE id = %s", (amount, user_id))
            connection.commit()
        except Error as e:
            st.error(f"Error updating balance: {e}")
    def get_transactions(connection, user_id):
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM transactions WHERE user_id = %s ORDER BY created_at DESC", (user_id,))
        return cursor.fetchall()
    def Bms_main():
        st.title("Banking Management System")
        connection = create_connection()
        if connection is None:
            st.error("Failed to connect to the database. Please check the connection settings.")
            return
        menu = ["Create User", "View Users", "Deposit", "Withdraw", "View Transactions"]
        choice = st.sidebar.selectbox("Menu", menu)
        if choice == "Create User":
            st.subheader("Create New User")
            name = st.text_input("Name")
            email = st.text_input("Email")
            balance = st.number_input("Initial Balance", min_value=0.0)
            if st.button("Create"):
                create_user(connection, name, email, balance)
                msg=f"User {name} created successfully with balance {balance}"
                st.success(msg)
                speak(text="User Created Successfully")
        elif choice == "View Users":
            st.subheader("View All Users")
            users = get_users(connection)
            for user in users:
                st.write(f"ID: {user['id']}, Name: {user['name']}, Email: {user['email']}, Balance: {user['balance']}")
        elif choice == "Deposit":
            st.subheader("Deposit Money")
            user_id = st.number_input("User ID", min_value=1)
            amount = st.number_input("Amount", min_value=0.01)
            if st.button("Deposit"):
                if amount <= 0:
                    speak(text="Amount should be greater than zero")
                    st.error("Amount should be greater than zero")
                else:
                    add_transaction(connection, user_id, 'deposit', amount)
                    update_balance(connection, user_id, amount, is_deposit=True)
                    msg= f"Deposited {amount} to user ID {user_id}"
                    st.success(msg)
                    speak(msg)
        elif choice == "Withdraw":
            st.subheader("Withdraw Money")
            user_id = st.number_input("User ID", min_value=1)
            amount = st.number_input("Amount", min_value=0.01)
            if st.button("Withdraw"):
                if amount <= 0:
                    speak(text="Amount should be greater than zero")
                    st.error("Amount should be greater than zero")
                else:
                    cursor = connection.cursor()
                    cursor.execute("SELECT balance FROM users WHERE id = %s", (user_id,))
                    user_balance = cursor.fetchone()
                    if user_balance[0] >= amount:
                        add_transaction(connection, user_id, 'withdrawal', amount)
                        update_balance(connection, user_id, amount, is_deposit=False)
                        st.success(f"Withdrew {amount} from user ID {user_id}")
                        speak(text=f"Withdrew {amount} from user ID {user_id}")
                    else:
                        speak("Insufficient balance or user not found")
                        st.error("Insufficient balance or user not found")
        elif choice == "View Transactions":
            st.subheader("View User Transactions")
            user_id = st.number_input("User ID", min_value=1)
            if st.button("View Transactions"):
                transactions = get_transactions(connection, user_id)
                if transactions:
                    for transaction in transactions:
                        st.write(f"ID: {transaction['id']}, Type: {transaction['type']}, Amount: {transaction['amount']}, Date: {transaction['created_at']}")
                else:
                    speak("No transactions found for this user.")
                    st.write("No transactions found for this user.")
        connection.close()
    Bms_main()

def javascript():
    path = os.path.abspath("index.html")
    webbrowser.open(f"file://{path}")

def aws():

    st.title("AWS Automate Task")
    option = st.sidebar.selectbox(
        "Choose Task",
        ("EC2 Instance Manager","CLOUDWATCH Logs"))
    
    if option == "EC2 Instance Manager":
        st.title(" AWS EC2 Instance Manager")

        region = st.text_input("AWS Region", "ap-south-1")
        ami_id = st.text_input("AMI ID", "ami-0144277607031eca2")
        instance_type = st.text_input("Instance Type", "t3.micro")

        ec2 = boto3.resource("ec2", region_name=region) if region else None

        if "last_instance" not in st.session_state:
            st.session_state.last_instance = None

        if st.button("Launch Instance"):
            if not region or not ami_id or not instance_type:
                st.error("⚠ Please fill in all fields.")
            else:
                instance = ec2.create_instances(
                    ImageId=ami_id,
                    MinCount=1,
                    MaxCount=1,
                    InstanceType=instance_type
                )[0]
                st.session_state.last_instance = instance.id
                st.success(f"Launched: {instance.id}")

        if st.button("Terminate Last Instance"):
            if st.session_state.last_instance:
                ec2.instances.filter(InstanceIds=[st.session_state.last_instance]).terminate()
                st.success(f" Terminated: {st.session_state.last_instance}")
                st.session_state.last_instance = None
            else:
                st.warning(" No instance to terminate")
    
    elif option == "CLOUDWATCH Logs":
        st.title("AWS CloudWatch Log Viewer")
        region = st.text_input("Enter AWS Region", "ap-south-1")
        log_group = st.text_input("Enter Log Group Name", "/aws/lambda/TestLambdaLogs")

        if st.button("Get Logs"):
            logs_client = boto3.client("logs", region_name=region)
            streams = logs_client.describe_log_streams(
                logGroupName=log_group,
                orderBy="LastEventTime",
                descending=True,
                limit=1
            )["logStreams"]

            if len(streams) == 0:
                st.write("No log streams found.")
            else:
                stream_name = streams[0]["logStreamName"]
                events = logs_client.get_log_events(
                    logGroupName=log_group,
                    logStreamName=stream_name,
                    startFromHead=False
                )
                for event in events["events"]:
                    st.write(event["message"])

# Python Menu
def python_tasks():

# ----------------------- GOOGLE SEARCH -----------------------
    def search_on_google(query):
        st.subheader("Top 5 Google Search Results:")
        for url in search(query, num_results=5):
            st.write(url)

    # ----------------------- EMAIL SENDING -----------------------
    def send_mail(receiver_mail, subject, body):
        sender_email = "sawangupta2005@gmail.com"
        password = Password.mail_pass
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = receiver_mail
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, Password.mail_pass)
            server.sendmail(sender_email, receiver_mail, msg.as_string())
            st.success("Email sent successfully!")
        except Exception as e:
            st.error(f"Error sending email: {e}")
        finally:
            server.quit()

    # ----------------------- WHATSAPP MESSAGE -----------------------
    def send_whatsapp(phone, msg, hour, minute):
        try:
            pywhatkit.sendwhatmsg(phone, msg, hour, minute)
            st.success("Message scheduled successfully!")
        except Exception as e:
            st.error(f"Error sending message: {e}")

    # ----------------------- INSTAGRAM POST -----------------------
    def post_on_instagram(image_path, caption):
        c1 = Client()
        c1.login("best_jaipur_01", "yashbhai01")
        c1.photo_upload(path=image_path, caption=caption)
        st.success("Image posted to Instagram!")

    # ----------------------- TWEET -----------------------
    def tweet_on_twitter(tweet_texts):
        try:
            client = tweepy.Client(
                consumer_key = "EN7DxVrEDQpXYs3NQgR1TV5au",
                consumer_secret = "lCZ6rppY2iAJlLyDqaO2UzQPXcC9sJN7w5Txu0ncVGWpNCm2K8",
                access_token = "1687051382422171648-KpXN4Uk2G0ZQ4LobEQ4EhaflAB9jf6",
                access_token_secret = "FMgEqNBM2sg879GTzfaxZLYszJN36btV3LzTVPSMuf8eZ"
            )
            for i, text in enumerate(tweet_texts):
                client.create_tweet(text=text)
                st.success(f"Tweet #{i+1} posted: {text}")
        except Exception as e:
            st.error(f"Twitter Error: {e}")

    # ----------------------- WEB SCRAPING -----------------------
    def web_scraping():

        # In                                                            itialize Wikipedia tool
        wiki = WikipediaAPIWrapper()

        # Streamlit app layout
        st.title("LangChain Wikipedia Search Tool")
        st.write("Search any topic and Wikipedia summary using LangChain.")

        # User input
        query = st.text_input("Enter a topic to search on Wikipedia:", "")
        if st.button("Search"):

            if query:
                with st.spinner(f"Searching Wikipedia for '{query}'..."):
                    result = wiki.run(query)
            
                sentences = result.split('. ')
            
                limited_sentences = sentences[:10]

                st.subheader("📄  Wikipedia Summary:")
                for idx, sentence in enumerate(limited_sentences, 1):
                
                    if not sentence.endswith('.'):
                        sentence += '.'
                    st.write(f"{idx}. {sentence}")

                if st.button("Clear"):
                    st.experimental_rerun()




    # ----------------------- STREAMLIT UI -----------------------
    st.title("Automation Hub: Mail, WhatsApp, Twitter, Instagram, Google Search, Web Scraping")

    option = st.sidebar.selectbox(
        "Choose Task",
        ("Search on Google", "Send Email", "Send WhatsApp Message", "Post on Instagram", "Tweet", "Web Scraping","Message(without using your mob. number)","Call(without using your mob. number)")
    )

    if option == "Search on Google":
        query = st.text_input("Enter your search query:")
        if st.button("Search"):
            search_on_google(query)

    elif option == "Send Email":
        to = st.text_input("Receiver Email")
        subject = st.text_input("Subject")
        message = st.text_area("Message")
        if st.button("Send Email"):
            send_mail(to, subject, message)

    elif option == "Send WhatsApp Message":
        phone = st.text_input("Phone Number (e.g., +911234567890)")
        msg = st.text_area("Message")
        now = datetime.datetime.now()
        hour = st.number_input("Hour (24-hr format)", min_value=0, max_value=23, value=now.hour)
        minute = st.number_input("Minute", min_value=0, max_value=59, value=now.minute + 2)
        if st.button("Schedule Message"):
            send_whatsapp(phone, msg, hour, minute)

    elif option == "Post on Instagram":
        image = st.file_uploader("Upload Image", type=["jpg", "png"])
        caption = st.text_input("Caption")
        if st.button("Post to Instagram"):
            if image is not None:
                with open("temp_img.jpg", "wb") as f:
                    f.write(image.read())
                post_on_instagram("temp_img.jpg", caption)
            else:
                st.warning("Please attach an image.")

    elif option == "Tweet":
        num = st.number_input("How many tweets?", min_value=1, max_value=5, value=1)
        tweet_list = [st.text_input(f"Tweet #{i+1}") for i in range(num)]
        if st.button("Post Tweets"):
            tweet_on_twitter(tweet_list)

    elif option == "Web Scraping":
            web_scraping()

    elif option == "Message(without using your mob. number)":
        twilio_sid = Password.twilio_sid
        twilio_auth_token = Password.twilio_auth_token

        client = Client(twilio_sid, twilio_auth_token)

        msg = st.text_input("Enter the message you want to send: ")
        Receiver = st.text_input("Enter the receiver's number: ","+91")
        message = client.messages.create(
            from_=Password.twilio_number,
            body= msg,
            to=Receiver
        )

    elif option == "Call(without using your mob. number)":
        twilio_sid = Password.twilio_sid
        twilio_auth_token = Password.twilio_auth_token
        twilio_number = Password.twilio_number
        ReceiverMob = st.text_input("Enter the receiver's number: ","+91")

        client = Client(twilio_sid, twilio_auth_token)

        call = client.calls.create(
            twiml= '<Response><Say>Hello, this is a test call from Twilio!</Say></Response>',
            to=ReceiverMob,
            from_=twilio_number
            )

        print(f"Call initiated with SID: {call.sid}")
    


# ✅ Main Menu
def main_menu():
    st.set_page_config(page_title="Menu-Based Remote Ops", layout="centered")
    st.title("Menu Based Project")
    menu = st.sidebar.radio("Select Module", ["Introduction","My Blogs", "Linux Shell", "Docker Manager","Python", "Startup Builder", "Machine Learning", "Bank Management System","JavaScript","AWS","Prompt Based Task"])
    if menu == "Introduction":
        intro()
    elif menu == "Linux Shell":
        linux_operations()
    elif menu == "Docker Manager":
        docker_operations()
    elif menu=="Startup Builder":
        startup_builder()
    elif menu == "Machine Learning":
        ml()
    elif menu == "Bank Management System":
        Bms()
    elif menu=="Python":
        python_tasks()
    elif menu == "JavaScript":
        javascript()
    elif menu == "AWS":
        aws()
    elif menu == "My Blogs":
        blogs()
    elif menu == "Prompt Based Task":
        prompt()

main_menu()


