"""
Flask API for Digital Doppelgänger ML Service
Provides endpoints for ML predictions, recommendations, and simulations
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from digital_doppelganger import get_doppelganger
import json
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend

doppelganger = get_doppelganger()

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Digital Doppelgänger ML Service',
        'version': '1.0.0'
    })

@app.route('/analyze', methods=['POST'])
def analyze_pattern():
    """Analyze study patterns from historical data"""
    try:
        data = request.json
        historical_data = data.get('historical_data', [])
        
        analysis = doppelganger.analyze_study_pattern(historical_data)
        
        return jsonify({
            'success': True,
            'analysis': analysis
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/simulate', methods=['POST'])
def simulate():
    """Simulate what-if scenario"""
    try:
        data = request.json
        study_hours = data.get('study_hours', 3)
        breaks = data.get('breaks', 2)
        sleep_hours = data.get('sleep_hours', 8)
        tasks_completed = data.get('tasks_completed', 0)
        baseline_score = data.get('baseline_score', 70)
        
        simulation = doppelganger.simulate_scenario(
            study_hours, breaks, sleep_hours, tasks_completed, baseline_score
        )
        
        return jsonify({
            'success': True,
            'simulation': simulation
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/generate-schedule', methods=['POST'])
def generate_schedule():
    """Generate optimal schedule"""
    try:
        data = request.json
        tasks = data.get('tasks', [])
        priorities = data.get('priorities', None)
        
        schedule = doppelganger.generate_schedule(tasks, priorities)
        
        return jsonify({
            'success': True,
            'schedule': schedule
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/recommendations', methods=['POST'])
def get_recommendations():
    """Get personalized recommendations"""
    try:
        data = request.json
        study_hours = data.get('study_hours', 3)
        breaks = data.get('breaks', 2)
        sleep_hours = data.get('sleep_hours', 8)
        current_score = data.get('current_score', 70)
        
        recommendations = doppelganger.get_recommendations(
            study_hours, breaks, sleep_hours, current_score
        )
        
        return jsonify({
            'success': True,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/graph-data', methods=['POST'])
def get_graph_data():
    """Generate graph data for visualization"""
    try:
        data = request.json
        historical_data = data.get('historical_data', [])
        days = data.get('days', 7)
        
        graph_data = doppelganger.generate_graph_data(historical_data, days)
        
        return jsonify({
            'success': True,
            'graph_data': graph_data
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/learn', methods=['POST'])
def learn_from_result():
    """Learn from actual results (online learning)"""
    try:
        data = request.json
        scenario = data.get('scenario', {})
        actual_result = data.get('actual_result', {})
        
        doppelganger.learn_from_result(scenario, actual_result)
        
        return jsonify({
            'success': True,
            'message': 'Model updated with new data'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/predict', methods=['POST'])
def predict_score():
    """Predict score based on study pattern"""
    try:
        data = request.json
        study_hours = data.get('study_hours', 3)
        breaks = data.get('breaks', 2)
        sleep_hours = data.get('sleep_hours', 8)
        tasks_completed = data.get('tasks_completed', 0)
        
        prediction = doppelganger.analyzer.predict_score(
            study_hours, breaks, sleep_hours, tasks_completed
        )
        
        return jsonify({
            'success': True,
            'prediction': prediction
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=True)

