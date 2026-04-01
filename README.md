# Career Counseling Agent - DATA 236

## Overview
This project implements an intelligent career counseling agent powered by Ollama LLM and LangChain. It features a Streamlit web interface with multiple specialized AI-powered tools including skill gap analysis, resume evaluation, salary estimation, and interview question generation. The system uses conversational memory to maintain context across interactions and integrates multiple domain-specific tools to provide comprehensive career guidance and professional development recommendations.

## Files
- `app.py` - Main Streamlit application with agent orchestration
- `tools/` - Specialized tool implementations
  - `skills_gap_analyzer.py` - Analyzes skills gaps and recommends learning paths
  - `resume_scorer.py` - Evaluates resume quality and provides feedback
  - `salary_estimator.py` - Estimates salary based on role and experience
  - `interview_question_generator.py` - Generates practice interview questions
- `requirements.txt` - Python dependencies
- `example_queries.md` - Sample queries and use cases
- `Prasanna_HW11.pdf` - Submitted assignment with screenshots and results

## Features
- **Multi-Tool Agent**: LangChain agent with 4 specialized tools
- **Conversational Memory**: Maintains context across interactions
- **Ollama Integration**: Uses local LLM for processing and analysis
- **Streamlit UI**: Modern, responsive web interface
- **Career Guidance**: Comprehensive professional development support

## Course
DATA 236 | Semester 3 | Distributed Systems for Data Engineering
