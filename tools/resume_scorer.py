import json
import re
from typing import Dict, List

def score_resume(input_str: str) -> str:
    """
    Evaluates resume content and provides feedback with a score out of 10.
    
    Args:
        input_str: JSON string with 'resume_text' (string)
    
    Returns:
        Formatted string with resume score and detailed feedback
    """
    try:
        data = json.loads(input_str)
        resume_text = data.get('resume_text', '')
        
        if not resume_text:
            return "Error: Resume text is required for scoring."
        
        resume_lower = resume_text.lower()
        score = 0
        max_score = 10
        feedback = []
        
        # 1. Contact Information (1 point)
        has_email = bool(re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text))
        has_phone = bool(re.search(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', resume_text))
        has_linkedin = 'linkedin' in resume_lower
        
        if has_email and (has_phone or has_linkedin):
            score += 1
            feedback.append("✅ Contact information is present")
        else:
            feedback.append("❌ Missing or incomplete contact information (email, phone, LinkedIn)")
        
        # 2. Professional Summary/Objective (1 point)
        has_summary = any(keyword in resume_lower for keyword in ['summary', 'objective', 'profile', 'about'])
        if has_summary:
            score += 1
            feedback.append("✅ Professional summary or objective present")
        else:
            feedback.append("❌ Missing professional summary or objective")
        
        # 3. Work Experience (2 points)
        experience_keywords = ['experience', 'employment', 'work history', 'professional experience']
        has_experience_section = any(keyword in resume_lower for keyword in experience_keywords)
        
        # Check for quantified achievements
        has_numbers = bool(re.search(r'\d+', resume_text))
        has_action_verbs = any(verb in resume_lower for verb in [
            'achieved', 'improved', 'increased', 'decreased', 'managed', 'led', 'developed',
            'created', 'implemented', 'designed', 'optimized', 'delivered'
        ])
        
        if has_experience_section:
            score += 1
            feedback.append("✅ Work experience section present")
            if has_numbers and has_action_verbs:
                score += 1
                feedback.append("✅ Experience includes quantified achievements with action verbs")
            else:
                feedback.append("⚠️ Consider adding quantified achievements (numbers, percentages) and action verbs")
        else:
            feedback.append("❌ Missing work experience section")
        
        # 4. Education (1 point)
        education_keywords = ['education', 'degree', 'university', 'college', 'bachelor', 'master', 'phd']
        has_education = any(keyword in resume_lower for keyword in education_keywords)
        if has_education:
            score += 1
            feedback.append("✅ Education section present")
        else:
            feedback.append("❌ Missing education section")
        
        # 5. Skills Section (1.5 points)
        skills_keywords = ['skills', 'technical skills', 'competencies', 'proficiencies']
        has_skills_section = any(keyword in resume_lower for keyword in skills_keywords)
        
        # Count technical skills mentioned
        technical_skills = ['python', 'java', 'javascript', 'sql', 'html', 'css', 'react', 'node', 
                           'machine learning', 'data analysis', 'excel', 'tableau', 'aws', 'azure']
        skills_count = sum(1 for skill in technical_skills if skill in resume_lower)
        
        if has_skills_section:
            score += 1
            feedback.append("✅ Skills section present")
            if skills_count >= 3:
                score += 0.5
                feedback.append("✅ Good variety of technical skills listed")
            else:
                feedback.append("⚠️ Consider adding more specific technical skills")
        else:
            feedback.append("❌ Missing skills section")
        
        # 6. Keywords and ATS Optimization (1 point)
        common_keywords = ['experience', 'skills', 'education', 'project', 'achievement', 'leadership']
        keyword_count = sum(1 for keyword in common_keywords if keyword in resume_lower)
        if keyword_count >= 4:
            score += 1
            feedback.append("✅ Good keyword optimization for ATS systems")
        else:
            feedback.append("⚠️ Could improve ATS optimization with more relevant keywords")
        
        # 7. Length and Formatting (1 point)
        word_count = len(resume_text.split())
        if 400 <= word_count <= 800:
            score += 1
            feedback.append("✅ Appropriate resume length")
        elif word_count < 400:
            feedback.append("⚠️ Resume may be too short - consider adding more details")
        else:
            feedback.append("⚠️ Resume may be too long - consider condensing to 1-2 pages")
        
        # 8. Projects/Portfolio (0.5 points)
        has_projects = any(keyword in resume_lower for keyword in ['project', 'portfolio', 'github', 'git'])
        if has_projects:
            score += 0.5
            feedback.append("✅ Projects or portfolio mentioned")
        else:
            feedback.append("⚠️ Consider adding relevant projects or portfolio links")
        
        # Round score to 1 decimal place
        score = round(score, 1)
        
        # Determine rating
        if score >= 8:
            rating = "Excellent"
            emoji = "🌟"
        elif score >= 6:
            rating = "Good"
            emoji = "👍"
        elif score >= 4:
            rating = "Fair"
            emoji = "⚠️"
        else:
            rating = "Needs Improvement"
            emoji = "📝"
        
        # Format response
        result = f"""
## Resume Score: {score}/{max_score} {emoji}
**Rating: {rating}**

### Detailed Feedback:

{chr(10).join(feedback)}

### 📊 Score Breakdown:
- Contact Information: {'✓' if has_email and (has_phone or has_linkedin) else '✗'}
- Professional Summary: {'✓' if has_summary else '✗'}
- Work Experience: {'✓✓' if has_experience_section and has_numbers and has_action_verbs else '✓' if has_experience_section else '✗'}
- Education: {'✓' if has_education else '✗'}
- Skills Section: {'✓✓' if has_skills_section and skills_count >= 3 else '✓' if has_skills_section else '✗'}
- ATS Optimization: {'✓' if keyword_count >= 4 else '✗'}
- Length & Formatting: {'✓' if 400 <= word_count <= 800 else '✗'}
- Projects/Portfolio: {'✓' if has_projects else '✗'}

### 💡 Recommendations:
1. Use action verbs and quantify achievements (e.g., "Increased sales by 25%")
2. Tailor keywords to match job descriptions
3. Keep resume to 1-2 pages for most roles
4. Include links to LinkedIn, GitHub, or portfolio
5. Proofread for grammar and spelling errors
6. Use consistent formatting and professional fonts
"""
        
        return result.strip()
        
    except json.JSONDecodeError:
        return "Error: Invalid JSON format. Please provide input as JSON with 'resume_text' field."
    except Exception as e:
        return f"Error scoring resume: {str(e)}"

