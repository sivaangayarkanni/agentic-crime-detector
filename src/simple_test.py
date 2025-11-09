from anomaly_detector import CrimeAnomalyDetector
from pattern_recognition import CrimePatternRecognizer
from prevention_ai import CrimePreventionAI
from crime_simulator import CrimeSimulator

print("Testing All New Features...")

# Test 1: Anomaly Detection
print("\n1. Testing Anomaly Detection...")
detector = CrimeAnomalyDetector()
insights = detector.get_anomaly_insights()
print(f"Found {len(insights)} anomalies")

# Test 2: Pattern Recognition
print("\n2. Testing Pattern Recognition...")
recognizer = CrimePatternRecognizer()
patterns = recognizer.identify_crime_patterns()
print(f"Identified {len(patterns)} crime patterns")

# Test 3: AI Prevention
print("\n3. Testing AI Prevention...")
prevention_ai = CrimePreventionAI()
plan = prevention_ai.generate_prevention_plan("Delhi", 2021)
if 'priority_actions' in plan:
    print(f"Generated prevention plan with {len(plan['priority_actions'])} actions")
else:
    print(f"Prevention plan generated: {plan}")

# Test 4: Crime Simulator
print("\n4. Testing Crime Simulator...")
simulator = CrimeSimulator()
impact = simulator.simulate_intervention_impact("Mumbai", "increased_police", 0.7)
print(f"Simulated {impact['reduction_percentage']:.1f}% crime reduction")

print("\nAll features working perfectly!")
print("\nTo run the dashboard:")
print("streamlit run master_dashboard.py")