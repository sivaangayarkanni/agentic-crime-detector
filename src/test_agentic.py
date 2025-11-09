from agentic_prevention_ai import AgenticPreventionAI

print("=== AGENTIC CRIME PREVENTION AI DEMO ===")

# Initialize agentic AI
agentic_ai = AgenticPreventionAI()

# Test 1: Autonomous Threat Assessment
print("\n1. AUTONOMOUS THREAT ASSESSMENT")
print("-" * 40)
assessment = agentic_ai.autonomous_threat_assessment("Delhi", 2021)
print(f"Area: {assessment['area']}")
print(f"Threat Level: {assessment['threat_level']}")
print(f"AI Confidence: {assessment['confidence']:.2%}")
print(f"Urgency: {assessment['urgency']}")

# Test 2: Intelligent Strategy Selection
print("\n2. INTELLIGENT STRATEGY SELECTION")
print("-" * 40)
strategy_plan = agentic_ai.intelligent_strategy_selection(assessment, budget=500000, timeline_days=120)
print(f"Strategies Selected: {len(strategy_plan['strategies'])}")
print(f"Total Cost: ${strategy_plan['total_cost']:,}")
print(f"Expected Impact: {strategy_plan['expected_impact']:.1%}")

if strategy_plan['strategies']:
    print("\nSelected Strategies:")
    for i, strategy in enumerate(strategy_plan['strategies'], 1):
        print(f"  {i}. {strategy['strategy'].replace('_', ' ').title()}")
        print(f"     Category: {strategy['category']}")
        print(f"     Effectiveness: {strategy['effectiveness']:.1%}")
        print(f"     Cost: ${strategy['cost']:,}")

# Test 3: Autonomous Alert Generation
print("\n3. AUTONOMOUS ALERT GENERATION")
print("-" * 40)
alert = agentic_ai.autonomous_alert_generation("Mumbai")
print(f"Alert Type: {alert['type']}")
print(f"Message: {alert['message']}")
print(f"Timeline: {alert['timeline']}")

# Test 4: Learning Simulation
print("\n4. LEARNING CAPABILITY DEMO")
print("-" * 40)
# Simulate learning from intervention outcome
intervention_id = "test_intervention_001"
agentic_ai.intervention_history[intervention_id] = {
    'category': 'womens_safety',
    'strategy': 'patrol_increase',
    'predicted_effectiveness': 0.7
}

# Simulate actual outcome and learning
actual_outcome = 0.85  # Better than predicted
agentic_ai.learn_from_outcomes(intervention_id, actual_outcome)
print(f"Learning completed for intervention {intervention_id}")
print(f"Predicted: 70%, Actual: 85%")
print("AI has updated its strategy effectiveness models")

# Test 5: Adaptive Monitoring
print("\n5. ADAPTIVE MONITORING")
print("-" * 40)
monitoring_result = agentic_ai.adaptive_monitoring("Bangalore", "monitor_001")
print(f"Intervention ID: {monitoring_result['intervention_id']}")
print(f"Effectiveness: {monitoring_result['effectiveness']:.1%}")
print(f"Adaptation Needed: {monitoring_result['adaptation_needed']}")

print("\n" + "="*50)
print("AGENTIC AI CAPABILITIES DEMONSTRATED:")
print("+ Autonomous threat assessment")
print("+ Intelligent strategy selection") 
print("+ Self-learning from outcomes")
print("+ Adaptive monitoring")
print("+ Autonomous alert generation")
print("+ Real-time decision making")
print("="*50)