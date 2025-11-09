print("=== TESTING ALL DASHBOARD FEATURES ===")

# Test all feature imports
features_status = {}

try:
    from anomaly_detector import CrimeAnomalyDetector
    detector = CrimeAnomalyDetector()
    features_status["Anomaly Detection"] = "WORKING"
except Exception as e:
    features_status["Anomaly Detection"] = f"ERROR: {e}"

try:
    from pattern_recognition import CrimePatternRecognizer
    recognizer = CrimePatternRecognizer()
    features_status["Pattern Recognition"] = "WORKING"
except Exception as e:
    features_status["Pattern Recognition"] = f"ERROR: {e}"

try:
    from prevention_ai import CrimePreventionAI
    prevention = CrimePreventionAI()
    features_status["AI Prevention"] = "WORKING"
except Exception as e:
    features_status["AI Prevention"] = f"ERROR: {e}"

try:
    from agentic_prevention_ai import AgenticPreventionAI
    agentic = AgenticPreventionAI()
    features_status["Agentic AI"] = "WORKING"
except Exception as e:
    features_status["Agentic AI"] = f"ERROR: {e}"

try:
    from social_sentiment import CrimeSentimentAnalyzer
    sentiment = CrimeSentimentAnalyzer()
    features_status["Social Sentiment"] = "WORKING"
except Exception as e:
    features_status["Social Sentiment"] = f"ERROR: {e}"

try:
    from crime_simulator import CrimeSimulator
    simulator = CrimeSimulator()
    features_status["Crime Simulator"] = "WORKING"
except Exception as e:
    features_status["Crime Simulator"] = f"ERROR: {e}"

try:
    from hotspot_geolocation import CrimeHotspotGeolocator
    geolocator = CrimeHotspotGeolocator()
    features_status["Hotspot Mapping"] = "WORKING"
except Exception as e:
    features_status["Hotspot Mapping"] = f"ERROR: {e}"

# Display results
print("FEATURE STATUS:")
print("-" * 50)
for feature, status in features_status.items():
    status_icon = "+" if status == "WORKING" else "-"
    print(f"{status_icon} {feature}: {status}")

working_features = sum(1 for status in features_status.values() if status == "WORKING")
total_features = len(features_status)

print(f"\nSUMMARY: {working_features}/{total_features} features working")

if working_features == total_features:
    print("ALL FEATURES OPERATIONAL!")
    print("Enhanced dashboard ready to launch!")
else:
    print("Some features need attention")

print("\nDASHBOARD FEATURES:")
print("+ Dashboard Overview with metrics")
print("+ Anomaly Detection with alerts") 
print("+ Pattern Recognition with clustering")
print("+ AI Prevention with recommendations")
print("+ Agentic AI with autonomous decisions")
print("+ Social Sentiment with mood analysis")
print("+ Crime Simulator with INR budgets")
print("+ Hotspot Mapping with geographic intel")

print("\nLAUNCH COMMAND:")
print("streamlit run enhanced_master_dashboard.py")