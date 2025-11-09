/**
 * Example: How to integrate ML Service with Node.js Backend
 * Add this to your backend controllers
 */

// Example: Update doppelgangerController.js

const axios = require('axios');
const ML_SERVICE_URL = process.env.ML_SERVICE_URL || 'http://localhost:5001';

// Enhanced createAnalysis function
async function createAnalysisWithML(userId, data) {
  try {
    // Get historical data
    const activities = await Activity.find({ userId })
      .sort({ date: -1 })
      .limit(30);
    
    const historical_data = activities.map(a => ({
      study_hours: a.studyHours,
      breaks: a.breaks || 0,
      sleep_hours: a.sleepHours || 8,
      tasks_completed: a.tasksCompleted || 0,
      score: a.score || 0
    }));
    
    // Call ML service for analysis
    const analysisResponse = await axios.post(`${ML_SERVICE_URL}/analyze`, {
      historical_data
    });
    
    // Get recommendations from ML
    const recommendationsResponse = await axios.post(`${ML_SERVICE_URL}/recommendations`, {
      study_hours: data.studyHours || 3,
      breaks: data.breaks || 2,
      sleep_hours: data.sleepHours || 8,
      current_score: data.pastPerformance || 70
    });
    
    // Generate graph data
    const graphResponse = await axios.post(`${ML_SERVICE_URL}/graph-data`, {
      historical_data,
      days: 7
    });
    
    // Simulate scenarios
    const simulation1 = await axios.post(`${ML_SERVICE_URL}/simulate`, {
      study_hours: (data.studyHours || 3) + 1,
      breaks: data.breaks || 2,
      sleep_hours: data.sleepHours || 8,
      tasks_completed: 0,
      baseline_score: data.pastPerformance || 70
    });
    
    const simulation2 = await axios.post(`${ML_SERVICE_URL}/simulate`, {
      study_hours: data.studyHours || 3,
      breaks: (data.breaks || 2) + 1,
      sleep_hours: data.sleepHours || 8,
      tasks_completed: 0,
      baseline_score: data.pastPerformance || 70
    });
    
    // Create analysis with ML insights
    const analysis = new DoppelgangerAnalysis({
      userId,
      studyHours: data.studyHours || 3,
      breaks: data.breaks || 2,
      sleepHours: data.sleepHours || 8,
      pastPerformance: data.pastPerformance || 70,
      simulatedOutcomes: [
        {
          scenario: `Study ${(data.studyHours || 3) + 1} hours instead of ${data.studyHours || 3}`,
          predictedScore: simulation1.data.simulation.predicted_score,
          improvement: simulation1.data.simulation.improvement
        },
        {
          scenario: `Take ${(data.breaks || 2) + 1} breaks instead of ${data.breaks || 2}`,
          predictedScore: simulation2.data.simulation.predicted_score,
          improvement: simulation2.data.simulation.improvement
        }
      ],
      recommendations: recommendationsResponse.data.recommendations.rl_recommendation.recommendation,
      techniques: recommendationsResponse.data.recommendations.techniques,
      graphData: graphResponse.data.graph_data,
      mlInsights: analysisResponse.data.analysis
    });
    
    await analysis.save();
    return analysis;
    
  } catch (error) {
    console.error('ML Service Error:', error);
    // Fallback to non-ML analysis
    return createAnalysisWithoutML(userId, data);
  }
}

// Learn from actual results
async function learnFromResult(userId, scenario, actualResult) {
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
  } catch (error) {
    console.error('ML Learning Error:', error);
  }
}

// Generate schedule with ML
async function generateScheduleWithML(userId, tasks, priorities) {
  try {
    const response = await axios.post(`${ML_SERVICE_URL}/generate-schedule`, {
      tasks,
      priorities
    });
    
    const schedule = new Schedule({
      userId,
      name: 'ML Generated Schedule',
      tasks: response.data.schedule.schedule,
      isGenerated: true,
      date: new Date()
    });
    
    await schedule.save();
    return schedule;
    
  } catch (error) {
    console.error('ML Schedule Generation Error:', error);
    // Fallback to basic generation
    return generateScheduleBasic(userId, tasks, priorities);
  }
}

module.exports = {
  createAnalysisWithML,
  learnFromResult,
  generateScheduleWithML
};

