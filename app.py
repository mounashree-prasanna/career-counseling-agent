import streamlit as st
from langchain_community.llms import Ollama
from langchain.memory import ConversationBufferMemory
from langchain.agents import initialize_agent, AgentType
try:
    from langchain_core.tools import Tool
except ImportError:
    from langchain.tools import Tool
from langchain.prompts import MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
import json
from datetime import datetime



from tools.skills_gap_analyzer import analyze_skills_gap
from tools.resume_scorer import score_resume
from tools.salary_estimator import estimate_salary
from tools.interview_question_generator import generate_interview_questions


st.set_page_config(
    page_title="Career Counseling Agent",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
    <style>
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Header styling */
    h1 {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* Input styling */
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 2px solid #e0e0e0;
    }
    
    .stSelectbox > div > div > select {
        border-radius: 8px;
        border: 2px solid #e0e0e0;
    }
    
    /* Chat message styling */
    .stChatMessage {
        padding: 1rem;
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    
    .stChatMessage[data-testid="user"] {
        background-color: #f0f4ff;
    }
    
    .stChatMessage[data-testid="assistant"] {
        background-color: #f8f9fa;
    }
    
    /* Card styling for tools */
    .tool-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
    }
    
    /* Info box styling */
    .info-box {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border: 1px solid #667eea30;
    }
    
    /* Status indicator */
    .status-indicator {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 8px;
    }
    
    .status-active {
        background-color: #10b981;
        box-shadow: 0 0 8px #10b981;
    }
    
    .status-inactive {
        background-color: #ef4444;
    }
    
    /* Divider styling */
    hr {
        margin: 1.5rem 0;
        border: none;
        border-top: 2px solid #e0e0e0;
    }
    
    /* Sidebar title */
    .sidebar .sidebar-content h1 {
        font-size: 1.5rem;
        color: #667eea;
    }
    </style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )
if "agent" not in st.session_state:
    st.session_state.agent = None


with st.sidebar:
    st.markdown("""
        <div style='text-align: center; padding: 1rem 0;'>
            <h1 style='font-size: 1.8rem; color: #667eea; margin-bottom: 0.5rem;'>⚙️ Settings</h1>
            <p style='color: #6b7280; font-size: 0.9rem;'>Configure your AI agent</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Agent Status
    agent_status = "🟢 Active" if st.session_state.agent is not None else "🔴 Inactive"
    st.markdown(f"""
        <div style='background: white; padding: 0.75rem; border-radius: 8px; margin-bottom: 1.5rem; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <strong>Agent Status:</strong> {agent_status}
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🤖 Model Configuration")
    
    # Model selection
    model_name = st.selectbox(
        "**Select Model**",
        ["llama3.2", "llama3", "mistral", "codellama"],
        index=0,
        help="Choose the Ollama model to use"
    )
    
    ollama_base_url = st.text_input(
        "**Ollama Base URL**",
        value="http://localhost:11434",
        help="URL where Ollama is running"
    )
    
    temperature = st.slider(
        "**Temperature**",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Controls randomness in responses (0 = deterministic, 1 = creative)"
    )
    
    st.markdown("---")
    
    if st.button("🚀 Initialize Agent", type="primary", use_container_width=True):
        try:
            with st.spinner("Initializing agent..."):
                # Initialize Ollama LLM
                llm = Ollama(
                    model=model_name,
                    base_url=ollama_base_url,
                    temperature=temperature
                )
                
         
                tools = [
                    Tool(
                        name="SkillsGapAnalyzer",
                        func=analyze_skills_gap,
                        description=(
                            "Analyzes the gap between user's current skills and target job requirements. "
                            "Input should be a JSON string with 'user_skills' (list) and 'target_job' (string). "
                            "Returns learning path suggestions and skill gap analysis."
                        )
                    ),
                    Tool(
                        name="ResumeScorer",
                        func=score_resume,
                        description=(
                            "Evaluates resume content and provides feedback with a score out of 10. "
                            "Input should be a JSON string with 'resume_text' (string). "
                            "Returns detailed feedback and a numerical score."
                        )
                    ),
                    Tool(
                        name="SalaryEstimator",
                        func=estimate_salary,
                        description=(
                            "Provides realistic salary ranges based on job title, location, and experience. "
                            "Input should be a JSON string with 'job_title' (string), 'location' (string), "
                            "and 'years_experience' (number). Returns salary range information."
                        )
                    ),
                    Tool(
                        name="InterviewQuestionGenerator",
                        func=generate_interview_questions,
                        description=(
                            "Generates technical and behavioral interview questions for different roles. "
                            "Input should be a JSON string with 'job_role' (string), 'difficulty' (string: 'beginner', 'intermediate', 'advanced'), "
                            "and 'question_type' (string: 'technical', 'behavioral', 'both'). "
                            "Returns a list of relevant interview questions."
                        )
                    )
                ]
                
           
                st.session_state.agent = initialize_agent(
                    tools=tools,
                    llm=llm,
                    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
                    memory=st.session_state.memory,
                    verbose=True,
                    handle_parsing_errors=True
                )
                
                st.success("✅ Agent initialized successfully!")
                st.balloons()
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.info("💡 Make sure Ollama is running and the model is downloaded.")
    
    st.markdown("---")
    
    st.markdown("### 🛠️ Available Tools")
    
    tools_info = [
        ("🎯", "Skills Gap Analyzer", "Compare your skills with job requirements"),
        ("📄", "Resume Scorer", "Get feedback on your resume"),
        ("💰", "Salary Estimator", "Estimate salary ranges"),
        ("❓", "Interview Questions", "Practice interview questions")
    ]
    
    for icon, name, desc in tools_info:
        st.markdown(f"""
            <div style='background: white; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; 
                        box-shadow: 0 2px 8px rgba(0,0,0,0.1); border-left: 4px solid #667eea;'>
                <div style='font-weight: 600; color: #1f2937; margin-bottom: 0.25rem;'>
                    {icon} {name}
                </div>
                <div style='color: #6b7280; font-size: 0.85rem;'>
                    {desc}
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.memory.clear()
        st.rerun()
    
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #6b7280; font-size: 0.8rem; padding: 1rem 0;'>
            💼 Career Counseling Agent<br>
            Powered by Ollama & LangChain
        </div>
    """, unsafe_allow_html=True)


# Main header with gradient
st.markdown("""
    <div style='text-align: center; padding: 2rem 0; margin-bottom: 2rem;'>
        <h1 style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                   -webkit-background-clip: text;
                   -webkit-text-fill-color: transparent;
                   background-clip: text;
                   font-size: 3.5rem;
                   font-weight: 800;
                   margin-bottom: 0.5rem;'>
            💼 Career Counseling Agent
        </h1>
        <p style='color: #6b7280; font-size: 1.1rem; max-width: 700px; margin: 0 auto;'>
            Your AI-powered career advisor. Get personalized guidance on skills, resumes, salaries, and interviews.
        </p>
    </div>
""", unsafe_allow_html=True)

# Info box
if st.session_state.agent is None:
    st.markdown("""
        <div style='background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
                    padding: 1.5rem;
                    border-radius: 12px;
                    margin: 1rem 0;
                    border-left: 4px solid #f59e0b;'>
            <div style='display: flex; align-items: center; gap: 1rem;'>
                <span style='font-size: 2rem;'>⚠️</span>
                <div>
                    <strong style='color: #92400e; font-size: 1.1rem;'>Agent Not Initialized</strong>
                    <p style='color: #78350f; margin: 0.5rem 0 0 0;'>
                        Please initialize the agent using the sidebar settings to start chatting.
                    </p>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <div style='background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
                    padding: 1rem 1.5rem;
                    border-radius: 12px;
                    margin: 1rem 0;
                    border-left: 4px solid #10b981;'>
            <div style='display: flex; align-items: center; gap: 1rem;'>
                <span style='font-size: 1.5rem;'>✅</span>
                <strong style='color: #065f46;'>Agent Ready - Start your conversation below!</strong>
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Chat container
chat_container = st.container()

with chat_container:
    if len(st.session_state.messages) == 0:
        st.markdown("""
            <div style='text-align: center; padding: 3rem 1rem; color: #9ca3af;'>
                <div style='font-size: 4rem; margin-bottom: 1rem;'>👋</div>
                <h3 style='color: #4b5563; margin-bottom: 0.5rem;'>Welcome! How can I help you today?</h3>
                <p style='color: #6b7280;'>Try asking about:</p>
                <div style='display: flex; flex-wrap: wrap; gap: 0.5rem; justify-content: center; margin-top: 1rem;'>
                    <span style='background: #f3f4f6; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.9rem;'>Skills Analysis</span>
                    <span style='background: #f3f4f6; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.9rem;'>Resume Feedback</span>
                    <span style='background: #f3f4f6; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.9rem;'>Salary Estimates</span>
                    <span style='background: #f3f4f6; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.9rem;'>Interview Prep</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


if prompt := st.chat_input("💬 Ask me anything about your career..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    if st.session_state.agent is None:
        with st.chat_message("assistant"):
            st.markdown("""
                <div style='background: #fef3c7; padding: 1rem; border-radius: 8px; border-left: 4px solid #f59e0b;'>
                    <strong>⚠️ Agent Not Initialized</strong><br>
                    Please initialize the agent first using the sidebar configuration settings.
                </div>
            """, unsafe_allow_html=True)
            st.session_state.messages.append({
                "role": "assistant",
                "content": "Please initialize the agent first using the sidebar configuration."
            })
    else:
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                try:
                    response = st.session_state.agent.run(prompt)
                    st.markdown(response)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })
                except Exception as e:
                    error_msg = f"Error: {str(e)}"
                    st.markdown(f"""
                        <div style='background: #fee2e2; padding: 1rem; border-radius: 8px; border-left: 4px solid #ef4444;'>
                            <strong>❌ Error:</strong> {error_msg}
                        </div>
                    """, unsafe_allow_html=True)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_msg
                    })

