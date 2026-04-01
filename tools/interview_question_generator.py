import json
from typing import Dict, List

def generate_interview_questions(input_str: str) -> str:
    """
    Generates technical and behavioral interview questions for different roles.
    
    Args:
        input_str: JSON string with 'job_role' (string), 'difficulty' (string), and 'question_type' (string)
    
    Returns:
        Formatted string with interview questions
    """
    try:
        data = json.loads(input_str)
        job_role = data.get('job_role', '')
        difficulty = data.get('difficulty', 'intermediate').lower()
        question_type = data.get('question_type', 'both').lower()
        
        if not job_role:
            return "Error: Job role is required for generating interview questions."
        
        # Question banks by role and type
        questions_db = {
            'data scientist': {
                'technical': {
                    'beginner': [
                        'What is the difference between supervised and unsupervised learning?',
                        'Explain what overfitting is and how to prevent it.',
                        'What is cross-validation and why is it important?',
                        'Describe the bias-variance tradeoff.',
                        'What is the difference between classification and regression?'
                    ],
                    'intermediate': [
                        'How would you handle missing data in a dataset?',
                        'Explain the difference between L1 and L2 regularization.',
                        'What is the ROC curve and AUC? How do you interpret them?',
                        'How would you evaluate a machine learning model?',
                        'Explain feature engineering and its importance.',
                        'What is the curse of dimensionality?',
                        'How do you handle imbalanced datasets?'
                    ],
                    'advanced': [
                        'Explain how gradient boosting works (XGBoost, LightGBM).',
                        'How would you design an A/B testing framework?',
                        'Explain the difference between bagging and boosting.',
                        'How do you handle time series data differently from regular data?',
                        'Explain deep learning architectures for NLP (RNN, LSTM, Transformer).',
                        'How would you deploy a machine learning model in production?'
                    ]
                },
                'behavioral': [
                    'Tell me about a time you had to explain a complex technical concept to a non-technical stakeholder.',
                    'Describe a project where you had to work with incomplete or messy data.',
                    'How do you stay updated with the latest developments in data science?',
                    'Tell me about a time you had to make a decision with incomplete information.',
                    'Describe a situation where you had to learn a new tool or technology quickly.'
                ]
            },
            'software engineer': {
                'technical': {
                    'beginner': [
                        'What is the difference between a stack and a queue?',
                        'Explain object-oriented programming principles.',
                        'What is the difference between an array and a linked list?',
                        'Explain what a REST API is.',
                        'What is version control and why is it important?'
                    ],
                    'intermediate': [
                        'Explain the difference between SQL and NoSQL databases.',
                        'How would you optimize a slow database query?',
                        'What is the difference between synchronous and asynchronous programming?',
                        'Explain microservices architecture and its benefits.',
                        'How do you handle errors and exceptions in your code?',
                        'What is caching and when would you use it?'
                    ],
                    'advanced': [
                        'Design a distributed system for handling millions of requests.',
                        'Explain how load balancing works.',
                        'How would you implement a rate limiter?',
                        'Explain CAP theorem and its implications.',
                        'How would you design a scalable caching strategy?',
                        'Explain database sharding and partitioning strategies.'
                    ]
                },
                'behavioral': [
                    'Tell me about a challenging bug you had to debug.',
                    'Describe a time you had to work under pressure to meet a deadline.',
                    'How do you handle code reviews and feedback?',
                    'Tell me about a time you had to learn a new technology quickly.',
                    'Describe a situation where you had to collaborate with a difficult team member.'
                ]
            },
            'data analyst': {
                'technical': {
                    'beginner': [
                        'What is the difference between WHERE and HAVING in SQL?',
                        'Explain what a JOIN is in SQL.',
                        'What is the difference between a pivot table and a regular table?',
                        'How would you handle duplicate data?',
                        'What is data normalization?'
                    ],
                    'intermediate': [
                        'How would you identify outliers in a dataset?',
                        'Explain the difference between correlation and causation.',
                        'How would you create a dashboard to track KPIs?',
                        'What is the difference between descriptive and inferential statistics?',
                        'How do you ensure data quality in your analysis?'
                    ],
                    'advanced': [
                        'How would you design a data warehouse?',
                        'Explain ETL processes and their importance.',
                        'How would you handle real-time data analysis?',
                        'Describe how you would implement data governance.',
                        'How would you optimize a slow SQL query on a large dataset?'
                    ]
                },
                'behavioral': [
                    'Tell me about a time you discovered an important insight from data.',
                    'Describe a project where you had to work with stakeholders from different departments.',
                    'How do you ensure your analysis is accurate and reliable?',
                    'Tell me about a time you had to present complex data to non-technical audiences.',
                    'Describe a situation where your analysis led to a business decision.'
                ]
            }
        }
        
        # Find matching role
        job_role_lower = job_role.lower()
        matched_role = None
        for role_key in questions_db.keys():
            if role_key in job_role_lower:
                matched_role = role_key
                break
        
        if not matched_role:
            # Use data scientist as default
            matched_role = 'data scientist'
        
        # Get questions based on type
        result_questions = []
        
        if question_type in ['technical', 'both']:
            if difficulty in questions_db[matched_role]['technical']:
                result_questions.extend(questions_db[matched_role]['technical'][difficulty])
            else:
                # Default to intermediate if difficulty not found
                result_questions.extend(questions_db[matched_role]['technical']['intermediate'])
        
        if question_type in ['behavioral', 'both']:
            result_questions.extend(questions_db[matched_role]['behavioral'])
        
        # Limit number of questions
        if len(result_questions) > 10:
            result_questions = result_questions[:10]
        
        # Format response
        tech_count = len([q for q in result_questions if q in questions_db[matched_role].get('technical', {}).get(difficulty, [])])
        behavioral_count = len([q for q in result_questions if q in questions_db[matched_role].get('behavioral', [])])
        
        result = f"""
## Interview Questions for {job_role.title()}

### Difficulty Level: {difficulty.title()}
### Question Type: {question_type.title()}

### 📋 Questions ({len(result_questions)} total):
"""
        
        question_num = 1
        if question_type in ['technical', 'both']:
            result += f"\n### 🔧 Technical Questions ({tech_count}):\n\n"
            for q in result_questions:
                if q in questions_db[matched_role].get('technical', {}).get(difficulty, []):
                    result += f"{question_num}. {q}\n"
                    question_num += 1
        
        if question_type in ['behavioral', 'both']:
            result += f"\n### 💼 Behavioral Questions ({behavioral_count}):\n\n"
            for q in result_questions:
                if q in questions_db[matched_role].get('behavioral', []):
                    result += f"{question_num}. {q}\n"
                    question_num += 1
        
        result += f"""

### 💡 Tips for Answering:
1. **Technical Questions**: 
   - Explain your thought process step-by-step
   - Discuss trade-offs and alternatives
   - Ask clarifying questions if needed
   - Write clean, readable code if coding is involved

2. **Behavioral Questions**:
   - Use the STAR method (Situation, Task, Action, Result)
   - Be specific with examples
   - Highlight your contributions and learnings
   - Show how you handle challenges

3. **General Tips**:
   - Practice explaining concepts out loud
   - Prepare questions to ask the interviewer
   - Research the company and role beforehand
   - Be honest about what you don't know
"""
        
        return result.strip()
        
    except json.JSONDecodeError:
        return "Error: Invalid JSON format. Please provide input as JSON with 'job_role', 'difficulty', and 'question_type' fields."
    except Exception as e:
        return f"Error generating interview questions: {str(e)}"

