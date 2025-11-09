# ML Service Integration Guide

## Overview

The ML Service provides AI-powered analysis, predictions, and recommendations for the Digital Doppelgänger platform. It uses Regression and Reinforcement Learning to learn from user data and improve over time.

## Setup

### 1. Install Dependencies

```bash
cd ml_service
pip install -r requirements.txt
```

### 2. Start ML Service

```bash
python ml_api.py
```

The service will run on `http://localhost:5001`

### 3. Update Backend Environment

Add to `backend/.env`:

```env
ML_SERVICE_URL=http://localhost:5001
```

## Integration Steps

### Step 1: Install axios in Backend

```bash
cd backend
npm install axios
```

### Step 2: Update doppelgangerController.js

Add ML service integration:

```javascript
const axios = require('axios');
const ML_SERVICE_URL = process.env.ML_SERVICE_URL || 'http://localhost:5001';

// Enhanced createAnalysis function
export const createAnalysis = async (req, res) => {
  try {
    const { studyHours, breaks, sleepHours, pastPerformance } = req.body;

    // Get historical data
    const activities = await Activity.find({ userId: req.userId })
      .sort({ date: -1 })
      .limit(30);

    const historical_data = activities.map(a => ({
      study_hours: a.studyHours,
      breaks: a.breaks || 0,
      sleep_hours: a.sleepHours || 8,
      tasks_completed: a.tasksCompleted || 0,
      score: a.score || 0
    }));

    // Call ML service
    let mlAnalysis = null;
    let mlRecommendations = null;
    let mlGraphData = null;
    let mlSimulations = [];

    try {
      // Get ML analysis
      const analysisRes = await axios.post(`${ML_SERVICE_URL}/analyze`, {
        historical_data
      });
      mlAnalysis = analysisRes.data.analysis;

      // Get recommendations
      const recRes = await axios.post(`${ML_SERVICE_URL}/recommendations`, {
        study_hours: studyHours || 3,
        breaks: breaks || 2,
        sleep_hours: sleepHours || 8,
        current_score: pastPerformance || 70
      });
      mlRecommendations = recRes.data.recommendations;

      // Get graph data
      const graphRes = await axios.post(`${ML_SERVICE_URL}/graph-data`, {
        historical_data,
        days: 7
      });
      mlGraphData = graphRes.data.graph_data;

      // Simulate scenarios
      const sim1 = await axios.post(`${ML_SERVICE_URL}/simulate`, {
        study_hours: (studyHours || 3) + 1,
        breaks: breaks || 2,
        sleep_hours: sleepHours || 8,
        tasks_completed: 0,
        baseline_score: pastPerformance || 70
      });

      const sim2 = await axios.post(`${ML_SERVICE_URL}/simulate`, {
        study_hours: studyHours || 3,
        breaks: (breaks || 2) + 1,
        sleep_hours: sleepHours || 8,
        tasks_completed: 0,
        baseline_score: pastPerformance || 70
      });

      mlSimulations = [
        sim1.data.simulation,
        sim2.data.simulation
      ];
    } catch (mlError) {
      console.error('ML Service Error:', mlError);
      // Continue with fallback
    }

    // Create analysis with ML data or fallback
    const analysis = new DoppelgangerAnalysis({
      userId: req.userId,
      studyHours: studyHours || 3,
      breaks: breaks || 2,
      sleepHours: sleepHours || 8,
      pastPerformance: pastPerformance || 70,
      simulatedOutcomes: mlSimulations.length > 0 ? mlSimulations : [
        {
          scenario: `Study ${(studyHours || 3) + 1} hours instead of ${studyHours || 3}`,
          predictedScore: (pastPerformance || 70) + 5,
          improvement: 5
        }
      ],
      recommendations: mlRecommendations ? [mlRecommendations.rl_recommendation.recommendation] : [
        {
          type: 'schedule',
          title: 'Increase Study Hours',
          description: 'Try studying 1-2 hours more per day',
          priority: 'high'
        }
      ],
      techniques: mlRecommendations ? mlRecommendations.techniques : [],
      graphData: mlGraphData || [
        { day: 'Mon', real: 3, twin: 5 },
        { day: 'Tue', real: 4, twin: 6 },
        // ... default data
      ],
      mlInsights: mlAnalysis
    });

    await analysis.save();
    res.status(201).json(analysis);
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
};
```

### Step 3: Update scheduleController.js

Add ML schedule generation:

```javascript
export const generateSchedule = async (req, res) => {
  try {
    const { tasks, priorities } = req.body;

    // Try ML service first
    try {
      const response = await axios.post(`${ML_SERVICE_URL}/generate-schedule`, {
        tasks,
        priorities
      });

      const schedule = new Schedule({
        userId: req.userId,
        name: 'ML Generated Schedule',
        tasks: response.data.schedule.schedule,
        isGenerated: true,
        date: new Date()
      });

      await schedule.save();
      return res.status(201).json(schedule);
    } catch (mlError) {
      console.error('ML Service Error:', mlError);
      // Fallback to basic generation
    }

    // Basic generation (existing code)
    // ...
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
};
```

### Step 4: Add Learning Endpoint

Add endpoint to learn from results:

```javascript
export const learnFromResult = async (req, res) => {
  try {
    const { scenario, actualResult } = req.body;

    // Send to ML service for learning
    try {
      await axios.post(`${ML_SERVICE_URL}/learn`, {
        scenario: {
          study_hours: scenario.studyHours,
          breaks: scenario.breaks,
          sleep_hours: scenario.sleepHours,
          baseline_score: scenario.baselineScore,
          rl_action: scenario.rlAction
        },
        actual_result: {
          study_hours: actualResult.studyHours,
          breaks: actualResult.breaks,
          sleep_hours: actualResult.sleepHours,
          score: actualResult.score
        }
      });
    } catch (mlError) {
      console.error('ML Learning Error:', mlError);
    }

    res.json({ message: 'Learning completed' });
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
};
```

## Testing

### Test ML Service

```bash
cd ml_service
python test_ml_service.py
```

### Test API Endpoints

```bash
# Health check
curl http://localhost:5001/health

# Analyze
curl -X POST http://localhost:5001/analyze \
  -H "Content-Type: application/json" \
  -d '{"historical_data": [{"study_hours": 4, "breaks": 3, "sleep_hours": 8, "score": 85}]}'

# Simulate
curl -X POST http://localhost:5001/simulate \
  -H "Content-Type: application/json" \
  -d '{"study_hours": 5, "breaks": 4, "sleep_hours": 9, "baseline_score": 75}'
```

## Running All Services

### Terminal 1: MongoDB
```bash
# Make sure MongoDB is running
```

### Terminal 2: Backend
```bash
cd backend
npm run dev
```

### Terminal 3: ML Service
```bash
cd ml_service
python ml_api.py
```

### Terminal 4: Frontend
```bash
npm run dev
```

## Benefits of ML Integration

1. **Better Predictions**: Regression model learns from user's actual performance
2. **Personalized Recommendations**: RL agent learns optimal strategies for each user
3. **Improved Over Time**: Online learning makes predictions more accurate
4. **Smart Scheduling**: ML optimizes schedules based on past performance
5. **What-If Analysis**: Simulate scenarios before implementing them

## Monitoring

Check ML service health:
```
http://localhost:5001/health
```

Monitor learning progress:
- Check Q-table size (grows with experience)
- Track prediction accuracy over time
- Monitor exploration rate decay

## Troubleshooting

**ML Service not responding:**
- Check if service is running: `http://localhost:5001/health`
- Check port 5001 is available
- Check Python dependencies installed

**Integration errors:**
- Verify `ML_SERVICE_URL` in backend `.env`
- Check axios is installed in backend
- Check CORS is enabled in ML service

**Prediction errors:**
- Ensure historical data is provided
- Check data format matches expected schema
- Verify ML service has enough training data

