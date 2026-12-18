# magic_boxes.py - See variables in action!

def show_magic(rainfall):
    print(f"\n{'='*40}")
    print(f"🌧️  Rainfall: {rainfall}mm")
    print(f"{'='*40}")
    
    # Show boxes BEFORE filling
    print("📦 Boxes BEFORE logic:")
    print(f"   risk = {repr(risk) if 'risk' in locals() else 'NOT CREATED YET'}")
    print(f"   recommendation = {repr(recommendation) if 'recommendation' in locals() else 'NOT CREATED YET'}")
    
    # The MAGIC logic
    if rainfall < 200:
        risk = "Extreme Risk"
        recommendation = "Urgent action needed"
    elif rainfall < 400:
        risk = "High Risk"
        recommendation = "Conservation measures"
    elif rainfall < 500:
        risk = "Maybe Risk"
        recommendation = "Tell me your secret"
    elif rainfall < 600:
        risk = "Moderate Risk"
        recommendation = "Monitor resources"
    else:
        risk = "Low Risk"
        recommendation = "Maintain practices"
    
    # Show boxes AFTER filling
    print("\n📦 Boxes AFTER logic:")
    print(f"   risk = '{risk}'")
    print(f"   recommendation = '{recommendation}'")
    
    # Use the boxes
    print("\n🎯 USING THE BOXES:")
    print(f"   City risk: {risk}")
    print(f"   Action: {recommendation}")
    
    # Return boxes as dictionary
    return {'risk': risk, 'recommendation': recommendation}

# Test different values
test_values = [150, 350, 450, 550, 650]

print("🧙‍♂️ MAGIC BOX DEMONSTRATION")
print("=" * 40)

for rain in test_values:
    result = show_magic(rain)
    print(f"\n📦 Returned: {result}")
    print("-" * 40)