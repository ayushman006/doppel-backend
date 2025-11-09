"""
Test script for Digital Doppelgänger ML Service
"""

from digital_doppelganger import get_doppelganger
import json

def test_analysis():
    """Test pattern analysis"""
    print("=" * 50)
    print("Testing Pattern Analysis")
    print("=" * 50)
    
    doppelganger = get_doppelganger()
    
    historical_data = [
        {'study_hours': 4, 'breaks': 3, 'sleep_hours': 8, 'tasks_completed': 5, 'score': 85},
        {'study_hours': 3, 'breaks': 2, 'sleep_hours': 7, 'tasks_completed': 4, 'score': 75},
        {'study_hours': 5, 'breaks': 4, 'sleep_hours': 9, 'tasks_completed': 6, 'score': 90},
        {'study_hours': 2, 'breaks': 1, 'sleep_hours': 6, 'tasks_completed': 2, 'score': 60},
        {'study_hours': 4, 'breaks': 3, 'sleep_hours': 8, 'tasks_completed': 5, 'score': 82}
    ]
    
    analysis = doppelganger.analyze_study_pattern(historical_data)
    print(json.dumps(analysis, indent=2))
    print()

def test_simulation():
    """Test scenario simulation"""
    print("=" * 50)
    print("Testing Scenario Simulation")
    print("=" * 50)
    
    doppelganger = get_doppelganger()
    
    # Train on some data first
    historical_data = [
        {'study_hours': 4, 'breaks': 3, 'sleep_hours': 8, 'tasks_completed': 5, 'score': 85},
        {'study_hours': 3, 'breaks': 2, 'sleep_hours': 7, 'tasks_completed': 4, 'score': 75},
    ]
    doppelganger.analyzer.train(historical_data)
    
    simulation = doppelganger.simulate_scenario(
        study_hours=5,
        breaks=4,
        sleep_hours=9,
        tasks_completed=6,
        baseline_score=75
    )
    
    print(json.dumps(simulation, indent=2))
    print()

def test_schedule_generation():
    """Test schedule generation"""
    print("=" * 50)
    print("Testing Schedule Generation")
    print("=" * 50)
    
    doppelganger = get_doppelganger()
    
    tasks = ["Math", "Science", "English", "History"]
    priorities = ["high", "medium", "low", "medium"]
    
    schedule = doppelganger.generate_schedule(tasks, priorities)
    print(json.dumps(schedule, indent=2))
    print()

def test_recommendations():
    """Test recommendations"""
    print("=" * 50)
    print("Testing Recommendations")
    print("=" * 50)
    
    doppelganger = get_doppelganger()
    
    recommendations = doppelganger.get_recommendations(
        study_hours=3,
        breaks=2,
        sleep_hours=7,
        current_score=70
    )
    
    print(json.dumps(recommendations, indent=2))
    print()

def test_online_learning():
    """Test online learning"""
    print("=" * 50)
    print("Testing Online Learning")
    print("=" * 50)
    
    doppelganger = get_doppelganger()
    
    # Initial simulation
    scenario = {
        'study_hours': 5,
        'breaks': 4,
        'sleep_hours': 9,
        'baseline_score': 75,
        'rl_action': 'increase_study'
    }
    
    simulation = doppelganger.simulate_scenario(
        scenario['study_hours'],
        scenario['breaks'],
        scenario['sleep_hours'],
        6,
        scenario['baseline_score']
    )
    
    print("Initial Prediction:", simulation['predicted_score'])
    
    # Actual result
    actual_result = {
        'study_hours': 5,
        'breaks': 4,
        'sleep_hours': 9,
        'score': 82
    }
    
    # Learn from result
    doppelganger.learn_from_result(scenario, actual_result)
    
    # New simulation (should be more accurate)
    new_simulation = doppelganger.simulate_scenario(
        scenario['study_hours'],
        scenario['breaks'],
        scenario['sleep_hours'],
        6,
        scenario['baseline_score']
    )
    
    print("After Learning:", new_simulation['predicted_score'])
    print("Improvement in prediction accuracy")
    print()

def test_graph_data():
    """Test graph data generation"""
    print("=" * 50)
    print("Testing Graph Data Generation")
    print("=" * 50)
    
    doppelganger = get_doppelganger()
    
    historical_data = [
        {'study_hours': 4, 'breaks': 3, 'sleep_hours': 8, 'score': 85},
        {'study_hours': 3, 'breaks': 2, 'sleep_hours': 7, 'score': 75},
        {'study_hours': 5, 'breaks': 4, 'sleep_hours': 9, 'score': 90},
        {'study_hours': 2, 'breaks': 1, 'sleep_hours': 6, 'score': 60},
        {'study_hours': 4, 'breaks': 3, 'sleep_hours': 8, 'score': 82},
        {'study_hours': 3, 'breaks': 2, 'sleep_hours': 7, 'score': 78},
        {'study_hours': 5, 'breaks': 4, 'sleep_hours': 9, 'score': 88}
    ]
    
    graph_data = doppelganger.generate_graph_data(historical_data, days=7)
    print(json.dumps(graph_data, indent=2))
    print()

if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("Digital Doppelgänger ML Service - Test Suite")
    print("=" * 50 + "\n")
    
    test_analysis()
    test_simulation()
    test_schedule_generation()
    test_recommendations()
    test_online_learning()
    test_graph_data()
    
    print("=" * 50)
    print("All tests completed!")
    print("=" * 50)

