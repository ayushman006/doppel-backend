# Digital Doppelgänger ML Service

AI-driven ML service that uses Regression and Reinforcement Learning to analyze study patterns, simulate outcomes, and provide personalized recommendations.

## Features

- **Regression Models**: Predict scores based on study hours, breaks, sleep, and tasks
- **Reinforcement Learning**: Learn optimal study strategies through Q-learning
- **Schedule Generation**: Generate optimal schedules based on tasks and priorities
- **Activity Recommendations**: Suggest study activities based on patterns
- **Online Learning**: Continuously learns from actual results
- **Scenario Simulation**: Simulate "what-if" scenarios to predict outcomes

## Installation

```bash
cd ml_service
pip install -r requirements.txt
```

## Running the Service

### Option 1: Standalone Flask API

```bash
python ml_api.py
```

The service will run on `http://localhost:5001`

### Option 2: Integration with Node.js Backend

The ML service can be called from the Node.js backend using HTTP requests.

## API Endpoints

### Health Check
```
GET /health
```

### Analyze Study Pattern
```
POST /analyze
Body: {
  "historical_data": [
    {
      "study_hours": 4,
      "breaks": 3,
      "sleep_hours": 8,
      "tasks_completed": 5,
      "score": 85
    }
  ]
}
```

### Simulate Scenario
```
POST /simulate
Body: {
  "study_hours": 5,
  "breaks": 4,
  "sleep_hours": 9,
  "tasks_completed": 6,
  "baseline_score": 75
}
```

### Generate Schedule
```
POST /generate-schedule
Body: {
  "tasks": ["Math", "Science", "English"],
  "priorities": ["high", "medium", "low"]
}
```

### Get Recommendations
```
POST /recommendations
Body: {
  "study_hours": 4,
  "breaks": 3,
  "sleep_hours": 8,
  "current_score": 75
}
```

### Generate Graph Data
```
POST /graph-data
Body: {
  "historical_data": [...],
  "days": 7
}
```

### Learn from Result (Online Learning)
```
POST /learn
Body: {
  "scenario": {
    "study_hours": 5,
    "breaks": 4,
    "sleep_hours": 9,
    "baseline_score": 75,
    "rl_action": "increase_study"
  },
  "actual_result": {
    "study_hours": 5,
    "breaks": 4,
    "sleep_hours": 9,
    "score": 82
  }
}
```

### Predict Score
```
POST /predict
Body: {
  "study_hours": 4,
  "breaks": 3,
  "sleep_hours": 8,
  "tasks_completed": 5
}
```

## ML Models

### Regression Model
- Uses Gradient Boosting Regressor
- Predicts scores based on study patterns
- Trains on historical data
- Online learning capability

### Reinforcement Learning Agent
- Q-learning algorithm
- Learns optimal actions (increase study, breaks, sleep, maintain)
- Updates Q-values based on rewards
- Exploration vs exploitation balance

### Schedule Generator
- Priority-based task allocation
- Time slot optimization
- Break management
- Performance-based optimization

### Activity Recommender
- Recommends study techniques
- Suggests activities based on current state
- Personalized to user goals

## Online Learning

The system learns from actual results:

1. User simulates a scenario
2. User implements the scenario
3. Actual results are recorded
4. Model updates with new data
5. Future predictions improve

## Integration with Backend

The Node.js backend can call the ML service:

```javascript
const response = await fetch('http://localhost:5001/simulate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    study_hours: 5,
    breaks: 4,
    sleep_hours: 9,
    baseline_score: 75
  })
});
```

## Example Usage

```python
from digital_doppelganger import get_doppelganger

doppelganger = get_doppelganger()

# Analyze pattern
historical_data = [
    {'study_hours': 4, 'breaks': 3, 'sleep_hours': 8, 'score': 85},
    {'study_hours': 3, 'breaks': 2, 'sleep_hours': 7, 'score': 75}
]
analysis = doppelganger.analyze_study_pattern(historical_data)

# Simulate scenario
simulation = doppelganger.simulate_scenario(
    study_hours=5,
    breaks=4,
    sleep_hours=9,
    tasks_completed=6,
    baseline_score=75
)

# Get recommendations
recommendations = doppelganger.get_recommendations(
    study_hours=4,
    breaks=3,
    sleep_hours=8,
    current_score=75
)
```

## Model Persistence

Models can be saved and loaded:

```python
# Save model
joblib.dump(doppelganger.analyzer.regression_model, 'model.pkl')

# Load model
doppelganger.analyzer.regression_model = joblib.load('model.pkl')
```

## Performance

- **Prediction Time**: < 10ms
- **Training Time**: < 1s for 100 samples
- **Memory Usage**: < 50MB

## Future Improvements

- Deep Learning models for better predictions
- Multi-armed bandit for exploration
- Time series analysis for trends
- Collaborative filtering for recommendations
- Real-time model updates

