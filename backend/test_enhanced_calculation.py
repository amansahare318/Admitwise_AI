#!/usr/bin/env python3
"""
Test script to verify the enhanced admission chance calculation
"""

def calculate_enhanced_admission_chance(score, threshold, previous_cutoffs, branch, category, college_name):
    """
    Enhanced admission chance calculation considering multiple factors
    """
    if threshold is None:
        return 50.0
    
    # Base calculation
    score_diff = score - threshold
    base_chance = 50.0
    
    # Factor 1: Score vs Threshold (Primary factor)
    if score_diff >= 0:
        score_factor = min(35, score_diff * 0.8)
        base_chance += score_factor
    else:
        score_factor = max(-40, score_diff * 0.6)
        base_chance += score_factor
    
    # Factor 2: Competition Level based on Branch
    competition_factor = get_branch_competition_factor(branch)
    base_chance += competition_factor
    
    # Factor 3: College Reputation Factor
    reputation_factor = get_college_reputation_factor(college_name)
    base_chance += reputation_factor
    
    # Factor 4: Cutoff Trend Analysis
    trend_factor = analyze_cutoff_trend(previous_cutoffs, threshold)
    base_chance += trend_factor
    
    # Factor 5: Category Competition Factor
    category_factor = get_category_competition_factor(category)
    base_chance += category_factor
    
    # Factor 6: Historical Consistency Factor
    consistency_factor = get_consistency_factor(previous_cutoffs)
    base_chance += consistency_factor
    
    return max(0.0, min(100.0, base_chance))

def get_branch_competition_factor(branch):
    branch_lower = str(branch).lower()
    
    high_competition = ['cse', 'computer science', 'it', 'information technology', 'ece', 'electronics']
    medium_competition = ['me', 'mechanical', 'ce', 'civil', 'ee', 'electrical']
    low_competition = ['chemical', 'biomedical', 'biotech', 'textile', 'mining']
    
    if any(comp_branch in branch_lower for comp_branch in high_competition):
        return -3.0
    elif any(comp_branch in branch_lower for comp_branch in medium_competition):
        return 0.0
    elif any(comp_branch in branch_lower for comp_branch in low_competition):
        return 2.0
    else:
        return 0.0

def get_college_reputation_factor(college_name):
    college_lower = str(college_name).lower()
    
    tier1_colleges = ['iit', 'nit', 'iiit']
    tier2_colleges = ['vnit', 'coep', 'vjti', 'walchand']
    tier3_colleges = ['kdk', 'guru nanak', 'amar seva']
    
    if any(tier1 in college_lower for tier1 in tier1_colleges):
        return -8.0
    elif any(tier2 in college_lower for tier2 in tier2_colleges):
        return -3.0
    elif any(tier3 in college_lower for tier3 in tier3_colleges):
        return 2.0
    else:
        return 0.0

def analyze_cutoff_trend(previous_cutoffs, current_threshold):
    if len(previous_cutoffs) < 3:
        return 0.0
    
    available_years = [year for year, cutoff in previous_cutoffs.items() if cutoff is not None]
    available_years.sort()
    
    if len(available_years) < 2:
        return 0.0
    
    cutoffs = [previous_cutoffs[year] for year in available_years]
    years = available_years
    
    n = len(cutoffs)
    if n < 2:
        return 0.0
    
    x_mean = sum(years) / n
    y_mean = sum(cutoffs) / n
    
    numerator = sum((years[i] - x_mean) * (cutoffs[i] - y_mean) for i in range(n))
    denominator = sum((years[i] - x_mean) ** 2 for i in range(n))
    
    if denominator == 0:
        return 0.0
    
    slope = numerator / denominator
    
    if slope > 2.0:
        return -2.0
    elif slope > 0.5:
        return -1.0
    elif slope < -2.0:
        return 2.0
    elif slope < -0.5:
        return 1.0
    else:
        return 0.0

def get_category_competition_factor(category):
    category_lower = str(category).lower()
    
    high_competition = ['general', 'open']
    medium_competition = ['obc', 'other backward class']
    low_competition = ['sc', 'scheduled caste', 'st', 'scheduled tribe', 'ews']
    
    if any(cat in category_lower for cat in high_competition):
        return 0.0
    elif any(cat in category_lower for cat in medium_competition):
        return 1.0
    elif any(cat in category_lower for cat in low_competition):
        return 3.0
    else:
        return 0.0

def get_consistency_factor(previous_cutoffs):
    if len(previous_cutoffs) < 3:
        return 0.0
    
    cutoffs = [cutoff for cutoff in previous_cutoffs.values() if cutoff is not None]
    
    if len(cutoffs) < 3:
        return 0.0
    
    mean_cutoff = sum(cutoffs) / len(cutoffs)
    variance = sum((cutoff - mean_cutoff) ** 2 for cutoff in cutoffs) / len(cutoffs)
    std_dev = variance ** 0.5
    
    if std_dev < 2.0:
        return 1.0
    elif std_dev < 5.0:
        return 0.0
    else:
        return -1.0

def test_enhanced_calculation():
    """Test the enhanced admission chance calculation"""
    
    print("=== Testing Enhanced Admission Chance Calculation ===\n")
    
    # Test Case 1: High score, top college, CSE branch
    print("Test Case 1: High score (95), IIT, CSE branch")
    score = 95.0
    threshold = 85.0
    previous_cutoffs = {2024: 85.0, 2023: 84.0, 2022: 83.0, 2021: 82.0, 2020: 81.0}
    branch = "Computer Science Engineering"
    category = "General"
    college_name = "IIT Bombay"
    
    result = calculate_enhanced_admission_chance(score, threshold, previous_cutoffs, branch, category, college_name)
    print(f"Score: {score}, Threshold: {threshold}")
    print(f"Branch: {branch}, Category: {category}, College: {college_name}")
    print(f"Admission Chance: {result:.2f}%\n")
    
    # Test Case 2: Medium score, average college, Mechanical branch
    print("Test Case 2: Medium score (75), Average college, Mechanical branch")
    score = 75.0
    threshold = 78.0
    previous_cutoffs = {2024: 78.0, 2023: 79.0, 2022: 77.0}
    branch = "Mechanical Engineering"
    category = "OBC"
    college_name = "K.D.K College of Engineering"
    
    result = calculate_enhanced_admission_chance(score, threshold, previous_cutoffs, branch, category, college_name)
    print(f"Score: {score}, Threshold: {threshold}")
    print(f"Branch: {branch}, Category: {category}, College: {college_name}")
    print(f"Admission Chance: {result:.2f}%\n")
    
    # Test Case 3: Low score, reserved category, Chemical branch
    print("Test Case 3: Low score (60), Reserved category, Chemical branch")
    score = 60.0
    threshold = 75.0
    previous_cutoffs = {2024: 75.0, 2023: 76.0, 2022: 74.0, 2021: 73.0}
    branch = "Chemical Engineering"
    category = "SC"
    college_name = "VNIT Nagpur"
    
    result = calculate_enhanced_admission_chance(score, threshold, previous_cutoffs, branch, category, college_name)
    print(f"Score: {score}, Threshold: {threshold}")
    print(f"Branch: {branch}, Category: {category}, College: {college_name}")
    print(f"Admission Chance: {result:.2f}%\n")
    
    # Test Case 4: High score, good college, EWS category
    print("Test Case 4: High score (88), Good college, EWS category")
    score = 88.0
    threshold = 85.0
    previous_cutoffs = {2024: 85.0, 2023: 84.0, 2022: 86.0, 2021: 85.5, 2020: 84.5}
    branch = "Electronics and Communication Engineering"
    category = "EWS"
    college_name = "COEP Pune"
    
    result = calculate_enhanced_admission_chance(score, threshold, previous_cutoffs, branch, category, college_name)
    print(f"Score: {score}, Threshold: {threshold}")
    print(f"Branch: {branch}, Category: {category}, College: {college_name}")
    print(f"Admission Chance: {result:.2f}%\n")

if __name__ == "__main__":
    test_enhanced_calculation()
