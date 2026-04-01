import json
from typing import Dict, List

def analyze_skills_gap(input_str: str) -> str:
    """
    Analyzes the gap between user's current skills and target job requirements.
    
    Args:
        input_str: JSON string with 'user_skills' (list) and 'target_job' (string)
    
    Returns:
        Formatted string with skill gap analysis and learning path suggestions
    """
    try:
        data = json.loads(input_str)
        user_skills = data.get('user_skills', [])
        target_job = data.get('target_job', '')
        
        if not target_job:
            return "Error: Target job is required for skills gap analysis."
        
        # Common job requirements mapping (simplified - in production, use a database or API)
        job_requirements = {
            'data scientist': ['Python', 'SQL', 'Machine Learning', 'Statistics', 'Data Visualization', 'Pandas', 'NumPy', 'Scikit-learn'],
            'software engineer': ['Programming', 'Data Structures', 'Algorithms', 'Version Control', 'Testing', 'Software Design'],
            'data analyst': ['SQL', 'Excel', 'Python', 'Data Visualization', 'Statistics', 'Tableau', 'Power BI'],
            'machine learning engineer': ['Python', 'Machine Learning', 'Deep Learning', 'TensorFlow', 'PyTorch', 'MLOps', 'Cloud Computing'],
            'web developer': ['HTML', 'CSS', 'JavaScript', 'React', 'Node.js', 'Database', 'REST APIs'],
            'product manager': ['Product Strategy', 'Agile', 'User Research', 'Analytics', 'Communication', 'Project Management'],
            'business analyst': ['SQL', 'Excel', 'Business Analysis', 'Requirements Gathering', 'Process Modeling', 'Stakeholder Management']
        }
        
        # Normalize target job to lowercase for matching
        target_job_lower = target_job.lower()
        
        # Find matching job requirements
        required_skills = []
        for job_key, skills in job_requirements.items():
            if job_key in target_job_lower:
                required_skills = skills
                break
        
        # If no match found, use generic skills
        if not required_skills:
            required_skills = ['Communication', 'Problem Solving', 'Teamwork', 'Technical Skills', 'Domain Knowledge']
        
        # Normalize user skills to lowercase for comparison
        user_skills_lower = [skill.lower() for skill in user_skills]
        required_skills_lower = [skill.lower() for skill in required_skills]
        
        # Find missing skills
        missing_skills = []
        for skill in required_skills:
            skill_lower = skill.lower()
            # Check if any user skill contains or matches the required skill
            found = any(skill_lower in user_skill or user_skill in skill_lower 
                       for user_skill in user_skills_lower)
            if not found:
                missing_skills.append(skill)
        
        # Find existing skills
        existing_skills = []
        for skill in required_skills:
            skill_lower = skill.lower()
            found = any(skill_lower in user_skill or user_skill in skill_lower 
                       for user_skill in user_skills_lower)
            if found:
                existing_skills.append(skill)
        
        # Calculate gap percentage
        gap_percentage = (len(missing_skills) / len(required_skills)) * 100 if required_skills else 0
        
        # Generate learning path suggestions
        learning_paths = []
        for skill in missing_skills[:5]:  # Top 5 missing skills
            if 'python' in skill.lower():
                learning_paths.append(f"• {skill}: Start with Python basics on Codecademy or Coursera, then move to data science libraries")
            elif 'sql' in skill.lower():
                learning_paths.append(f"• {skill}: Practice SQL on LeetCode, HackerRank, or take a course on Udemy")
            elif 'machine learning' in skill.lower():
                learning_paths.append(f"• {skill}: Take Andrew Ng's Machine Learning course on Coursera, practice on Kaggle")
            elif 'javascript' in skill.lower() or 'react' in skill.lower():
                learning_paths.append(f"• {skill}: Build projects using freeCodeCamp or The Odin Project")
            elif 'communication' in skill.lower():
                learning_paths.append(f"• {skill}: Join Toastmasters, practice presentations, take communication courses")
            else:
                learning_paths.append(f"• {skill}: Research online courses, practice through projects, join relevant communities")
        
        # Format response
        result = f"""
## Skills Gap Analysis for {target_job}

### Current Skills Match: {len(existing_skills)}/{len(required_skills)} skills
**Gap Percentage: {gap_percentage:.1f}%**

### ✅ Skills You Have:
{', '.join(existing_skills) if existing_skills else 'None identified'}

### ❌ Missing Skills:
{', '.join(missing_skills) if missing_skills else 'None - you have all required skills!'}

### 📚 Recommended Learning Path:
{chr(10).join(learning_paths) if learning_paths else 'No specific recommendations at this time.'}

### 💡 Next Steps:
1. Prioritize learning the top 3 missing skills
2. Build projects that demonstrate these skills
3. Consider certifications or courses for credibility
4. Join communities and network with professionals in the field
"""
        
        return result.strip()
        
    except json.JSONDecodeError:
        return "Error: Invalid JSON format. Please provide input as JSON with 'user_skills' and 'target_job' fields."
    except Exception as e:
        return f"Error analyzing skills gap: {str(e)}"

