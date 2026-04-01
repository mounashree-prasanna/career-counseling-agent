# Example Queries for Career Counseling Agent

This document contains example queries you can try with the Career Counseling Agent to demonstrate its functionality.

## Skills Gap Analysis

1. **Basic Skills Gap Query:**
   ```
   I have skills in Python, SQL, and Excel. What skills do I need for a data scientist role?
   ```

2. **Detailed Skills Gap Query:**
   ```
   Analyze my skills gap for a software engineer position. My current skills are: JavaScript, React, Node.js, HTML, CSS
   ```

3. **Alternative Format:**
   ```
   Compare my skills [Python, Machine Learning, Statistics] with the requirements for a machine learning engineer role
   ```

## Resume Scoring

1. **Simple Resume Score:**
   ```
   Score my resume: 
   John Doe
   Email: john@example.com
   Phone: 555-1234
   
   Professional Summary:
   Experienced data analyst with 3 years of experience in data analysis and visualization.
   
   Experience:
   Data Analyst at ABC Company (2021-2024)
   - Analyzed customer data using Python and SQL
   - Created dashboards in Tableau
   - Improved reporting efficiency by 20%
   
   Skills: Python, SQL, Tableau, Excel, Statistics
   
   Education:
   BS in Computer Science, XYZ University (2021)
   ```

2. **Resume Feedback Request:**
   ```
   Evaluate this resume and give me feedback:
   [Paste your resume text here]
   ```

## Salary Estimation

1. **Basic Salary Query:**
   ```
   What's the salary range for a data scientist in San Francisco with 3 years of experience?
   ```

2. **Different Location:**
   ```
   Estimate salary for a software engineer in New York with 5 years of experience
   ```

3. **Entry Level:**
   ```
   What salary can I expect as a data analyst in Seattle with 1 year of experience?
   ```

4. **Senior Level:**
   ```
   Salary estimate for a machine learning engineer in Boston with 8 years of experience
   ```

## Interview Question Generation

1. **Technical Questions Only:**
   ```
   Generate technical interview questions for a data scientist role at intermediate level
   ```

2. **Behavioral Questions Only:**
   ```
   Give me behavioral interview questions for a software engineer position
   ```

3. **Both Types:**
   ```
   Create both technical and behavioral questions for a data analyst role, advanced difficulty
   ```

4. **Beginner Level:**
   ```
   Generate beginner-level technical interview questions for a web developer role
   ```

5. **Specific Role:**
   ```
   I'm interviewing for a product manager position. Give me interview questions at intermediate level, both technical and behavioral
   ```

## Combined Queries (Testing Context Memory)

1. **Multi-step Conversation:**
   ```
   User: What skills do I need for a data scientist role?
   Agent: [Provides skills gap analysis]
   
   User: What's the salary range for that role in San Francisco with 2 years of experience?
   Agent: [Provides salary estimate]
   
   User: Can you generate interview questions for that role?
   Agent: [Generates interview questions]
   ```

2. **Resume and Skills:**
   ```
   User: Score my resume: [resume text]
   Agent: [Provides resume score]
   
   User: Based on my resume, what skills am I missing for a data scientist role?
   Agent: [Uses context from resume to analyze skills gap]
   ```

## Tips for Testing

- Try natural language queries - the agent should understand and route to the appropriate tool
- Test the conversation memory by asking follow-up questions
- Try queries that might require multiple tools
- Test edge cases like missing information or unclear requests
- Verify that the agent automatically selects the right tool based on your query

## Expected Behaviors

1. **Automatic Tool Selection:** The agent should automatically choose the right tool based on your query without you specifying it
2. **Context Memory:** The agent should remember previous messages in the conversation
3. **Natural Language:** You should be able to ask questions in natural language, not just JSON format
4. **Helpful Responses:** The agent should provide detailed, actionable feedback and information

