import json
from typing import Dict

def estimate_salary(input_str: str) -> str:
    """
    Provides realistic salary ranges based on job title, location, and years of experience.
    
    Args:
        input_str: JSON string with 'job_title' (string), 'location' (string), and 'years_experience' (number)
    
    Returns:
        Formatted string with salary range information
    """
    try:
        data = json.loads(input_str)
        job_title = data.get('job_title', '')
        location = data.get('location', 'United States')
        years_experience = data.get('years_experience', 0)
        
        if not job_title:
            return "Error: Job title is required for salary estimation."
        
        # Base salary data (simplified - in production, use a salary API like Glassdoor, Payscale, etc.)
        base_salaries = {
            'data scientist': {'entry': 75000, 'mid': 120000, 'senior': 160000},
            'software engineer': {'entry': 80000, 'mid': 110000, 'senior': 150000},
            'data analyst': {'entry': 55000, 'mid': 75000, 'senior': 95000},
            'machine learning engineer': {'entry': 90000, 'mid': 130000, 'senior': 180000},
            'web developer': {'entry': 60000, 'mid': 85000, 'senior': 120000},
            'product manager': {'entry': 85000, 'mid': 120000, 'senior': 160000},
            'business analyst': {'entry': 60000, 'mid': 80000, 'senior': 105000},
            'software developer': {'entry': 70000, 'mid': 100000, 'senior': 140000},
            'data engineer': {'entry': 85000, 'mid': 120000, 'senior': 160000},
            'devops engineer': {'entry': 90000, 'mid': 125000, 'senior': 170000}
        }
        
        # Location multipliers (cost of living adjustments)
        location_multipliers = {
            'san francisco': 1.4,
            'new york': 1.35,
            'seattle': 1.25,
            'boston': 1.2,
            'los angeles': 1.3,
            'chicago': 1.1,
            'austin': 1.05,
            'denver': 1.05,
            'atlanta': 0.95,
            'dallas': 0.95,
            'united states': 1.0,
            'usa': 1.0,
            'india': 0.15,
            'uk': 0.85,
            'london': 1.1,
            'canada': 0.9,
            'toronto': 1.0,
            'vancouver': 1.0
        }
        
        # Find matching job title
        job_title_lower = job_title.lower()
        matched_job = None
        for job_key in base_salaries.keys():
            if job_key in job_title_lower:
                matched_job = job_key
                break
        
        if not matched_job:
            # Use average if no match found
            matched_job = 'software engineer'
        
        # Determine experience level
        if years_experience < 2:
            level = 'entry'
            experience_label = 'Entry Level (0-2 years)'
        elif years_experience < 5:
            level = 'mid'
            experience_label = 'Mid Level (2-5 years)'
        else:
            level = 'senior'
            experience_label = 'Senior Level (5+ years)'
        
        base_salary = base_salaries[matched_job][level]
        
        # Apply location multiplier
        location_lower = location.lower()
        multiplier = 1.0
        for loc_key, mult in location_multipliers.items():
            if loc_key in location_lower:
                multiplier = mult
                break
        
        adjusted_salary = int(base_salary * multiplier)
        
        # Calculate salary range (±15%)
        salary_min = int(adjusted_salary * 0.85)
        salary_max = int(adjusted_salary * 1.15)
        median = adjusted_salary
        
        # Format location name
        location_display = location.title()
        
        # Format response
        result = f"""
## Salary Estimate for {job_title.title()}

### Location: {location_display}
### Experience Level: {experience_label} ({years_experience} years)

### 💰 Estimated Salary Range:
**${salary_min:,} - ${salary_max:,} per year**
**Median: ${median:,} per year**

### 📊 Breakdown:
- **Entry Level (0-2 years)**: ${int(base_salaries[matched_job]['entry'] * multiplier):,} - ${int(base_salaries[matched_job]['entry'] * multiplier * 1.15):,}
- **Mid Level (2-5 years)**: ${int(base_salaries[matched_job]['mid'] * multiplier):,} - ${int(base_salaries[matched_job]['mid'] * multiplier * 1.15):,}
- **Senior Level (5+ years)**: ${int(base_salaries[matched_job]['senior'] * multiplier):,} - ${int(base_salaries[matched_job]['senior'] * multiplier * 1.15):,}

### 📝 Notes:
- Salaries vary based on company size, industry, and specific skills
- Tech companies in major cities typically offer higher compensation
- Benefits, bonuses, and equity can significantly impact total compensation
- Remote positions may have location-adjusted salaries
- These are estimates based on market data - actual offers may vary

### 💡 Factors That Influence Salary:
1. **Company Size**: Large tech companies often pay 20-30% more
2. **Industry**: Finance and healthcare tend to pay higher
3. **Skills**: In-demand skills (AI, cloud, security) command premiums
4. **Education**: Advanced degrees can add 10-20% to base salary
5. **Certifications**: Relevant certifications can boost salary by 5-15%
"""
        
        return result.strip()
        
    except json.JSONDecodeError:
        return "Error: Invalid JSON format. Please provide input as JSON with 'job_title', 'location', and 'years_experience' fields."
    except Exception as e:
        return f"Error estimating salary: {str(e)}"

