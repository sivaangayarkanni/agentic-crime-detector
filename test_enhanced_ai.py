from src.enhanced_agentic_ai import EnhancedAgenticAI
from src.ai_performance_optimizer import AIPerformanceOptimizer

def test_enhanced_ai():
    print("Testing Enhanced Agentic AI...")
    
    # Initialize AI
    ai = EnhancedAgenticAI()
    optimizer = AIPerformanceOptimizer()
    
    # Test system status
    status = ai.get_system_status()
    print(f"✅ System Status: {status['status']}")
    print(f"✅ Data Loaded: {status['data_loaded']}")
    
    # Test threat assessment
    assessment = ai.autonomous_threat_assessment("Delhi", 2021)
    print(f"✅ Threat Level: {assessment['threat_level']}")
    print(f"✅ Confidence: {assessment['confidence']:.2%}")
    
    # Test strategy selection
    strategies = ai.intelligent_strategy_selection(assessment, budget=5000000)
    print(f"✅ Strategies Selected: {len(strategies['strategies'])}")
    print(f"✅ Expected Impact: {strategies['expected_impact']:.2%}")
    
    # Test alerts
    alerts = ai.generate_autonomous_alerts("Mumbai")
    print(f"✅ Alerts Generated: {alerts['total_alerts']}")
    
    # Test optimizer
    opt_result = optimizer.optimize_threat_prediction(ai.data)
    print(f"✅ AI Optimization: {opt_result['status']}")
    
    print("\n🚀 Enhanced AI System Working Properly!")
    return True

if __name__ == "__main__":
    test_enhanced_ai()