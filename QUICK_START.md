# 🚀 ML Service Quick Start

## Installation

```bash
cd ml_service
pip install -r requirements.txt
```

## Run ML Service

```bash
python ml_api.py
```

Service runs on: `http://localhost:5001`

## Test ML Service

```bash
python test_ml_service.py
```

## Integration with Backend

1. Add to `backend/.env`:
```env
ML_SERVICE_URL=http://localhost:5001
```

2. Install axios in backend:
```bash
cd backend
npm install axios
```

3. Update `backend/controllers/doppelgangerController.js` to call ML service

See `INTEGRATION_GUIDE.md` for full integration steps.

## Features

- ✅ Regression for score prediction
- ✅ Reinforcement Learning for strategy optimization
- ✅ Schedule generation
- ✅ Activity recommendations
- ✅ Online learning from results
- ✅ Scenario simulation

## API Endpoints

- `GET /health` - Health check
- `POST /analyze` - Analyze study patterns
- `POST /simulate` - Simulate scenarios
- `POST /generate-schedule` - Generate schedules
- `POST /recommendations` - Get recommendations
- `POST /graph-data` - Generate graph data
- `POST /learn` - Learn from results
- `POST /predict` - Predict scores

## Example Usage

```python
from digital_doppelganger import get_doppelganger

doppelganger = get_doppelganger()

# Simulate scenario
simulation = doppelganger.simulate_scenario(
    study_hours=5,
    breaks=4,
    sleep_hours=9,
    tasks_completed=6,
    baseline_score=75
)

print(simulation)
```

