def analyze_my_city_risk(city_name, annual_rainfall):
    """
    Analyze water risk for Algerian cities with Blida-style humor!
    
    Risk Categories (based on Algerian standards):
    - <200 mm: Extreme Risk (Saharan regions)
    - 200-400 mm: High Risk (Highlands)  
    - 400-600 mm: Moderate Risk (Coastal)
    - >600 mm: Low Risk (Wettest regions)
    
    Special Blida Edition: 430mm gets custom message!
    """
    
    # Special case for Blida (your touch!)
    if city_name == "Blida" and annual_rainfall == 430:
        return {
            'city': city_name,
            'annual_rainfall_mm': annual_rainfall,
            'risk_category': "Blida Special Risk",
            'recommendation': "Secret Djurdjura mountain protection needed! 🏔️",
            'fun_fact': "Blida means 'small city' in Arabic",
            'analysis_date': '2026-01-01'
        }
    
    # Standard risk analysis (improved logic)
    if annual_rainfall < 200:
        risk = "Extreme Risk"
        recommendation = "Urgent: Water rationing and desalination projects"
    elif annual_rainfall < 400:
        risk = "High Risk"
        recommendation = "Priority: Rainwater harvesting and drip irrigation"
    elif annual_rainfall < 600:
        risk = "Moderate Risk"
        recommendation = "Monitor: Regular water audits and leak detection"
    else:
        risk = "Low Risk"
        recommendation = "Sustainable: Maintain green infrastructure"
    
    # Calculate water deficit (BONUS feature!)
    water_deficit = max(0, 600 - annual_rainfall)  # 600mm = comfortable level
    
    return {
        'city': city_name,
        'annual_rainfall_mm': annual_rainfall,
        'risk_category': risk,
        'recommendation': recommendation,
        'water_deficit_mm': water_deficit,
        'status': 'Critical' if water_deficit > 300 else 'Manageable',
        'analysis_date': '2026-01-01'
    }