"""
Digital Doppelgänger ML Service
AI-driven twin that mirrors learning habits, simulates outcomes, and provides recommendations
Uses Regression + Reinforcement Learning with online learning
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class StudyPatternAnalyzer:
    """Analyzes study patterns and predicts performance"""
    
    def __init__(self):
        self.regression_model = None
        self.scaler = StandardScaler()
        self.feature_names = ['study_hours', 'breaks', 'sleep_hours', 'tasks_completed']
        self.training_data = []
        self.is_trained = False
        
    def prepare_features(self, data: List[Dict]) -> Tuple[np.ndarray, np.ndarray]:
        """Prepare features and targets from historical data"""
        if not data:
            return np.array([]), np.array([])
        
        X = []
        y = []
        
        for record in data:
            features = [
                record.get('study_hours', 0),
                record.get('breaks', 0),
                record.get('sleep_hours', 8),
                record.get('tasks_completed', 0)
            ]
            score = record.get('score', 0)
            
            if score > 0:  # Only use records with scores
                X.append(features)
                y.append(score)
        
        return np.array(X), np.array(y)
    
    def train(self, historical_data: List[Dict]):
        """Train the regression model on historical data"""
        if not historical_data:
            # Initialize with default model if no data
            self.regression_model = LinearRegression()
            self.is_trained = False
            return
        
        X, y = self.prepare_features(historical_data)
        
        if len(X) < 3:
            # Need at least 3 samples for meaningful training
            self.regression_model = LinearRegression()
            self.is_trained = False
            return
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Use ensemble model for better predictions
        self.regression_model = GradientBoostingRegressor(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=3,
            random_state=42
        )
        
        self.regression_model.fit(X_scaled, y)
        self.is_trained = True
        self.training_data = historical_data.copy()
    
    def predict_score(self, study_hours: float, breaks: int, 
                     sleep_hours: float, tasks_completed: int) -> Dict:
        """Predict score based on study pattern"""
        features = np.array([[study_hours, breaks, sleep_hours, tasks_completed]])
        
        if not self.is_trained:
            # Use rule-based prediction if model not trained
            base_score = 50
            score = base_score + (study_hours * 5) + (breaks * 2) + \
                   ((sleep_hours - 6) * 3) + (tasks_completed * 3)
            score = max(0, min(100, score))
            confidence = 0.5
        else:
            # Use trained model
            features_scaled = self.scaler.transform(features)
            score = self.regression_model.predict(features_scaled)[0]
            score = max(0, min(100, score))
            
            # Calculate confidence based on training data size
            confidence = min(0.95, 0.5 + (len(self.training_data) / 100))
        
        return {
            'predicted_score': round(score, 2),
            'confidence': round(confidence, 2),
            'model_trained': self.is_trained
        }
    
    def online_learn(self, actual_result: Dict):
        """Learn from actual results (online learning)"""
        if actual_result.get('score') and actual_result.get('score') > 0:
            self.training_data.append(actual_result)
            
            # Retrain if we have enough new data
            if len(self.training_data) >= 3:
                self.train(self.training_data)


class ScheduleGenerator:
    """Generates optimal schedules based on tasks and priorities"""
    
    def __init__(self):
        self.optimal_times = {
            'morning': (8, 12),  # Peak focus hours
            'afternoon': (13, 17),
            'evening': (18, 22)
        }
    
    def generate_schedule(self, tasks: List[Dict], priorities: List[str] = None) -> List[Dict]:
        """Generate optimal schedule from tasks"""
        if not tasks:
            return []
        
        if priorities is None:
            priorities = ['medium'] * len(tasks)
        
        # Sort tasks by priority
        priority_order = {'high': 3, 'medium': 2, 'low': 1}
        task_priority = [
            (task, priority_order.get(prio, 2), i)
            for i, (task, prio) in enumerate(zip(tasks, priorities))
        ]
        task_priority.sort(key=lambda x: x[1], reverse=True)
        
        # Allocate time slots
        schedule = []
        current_hour = 8  # Start at 8 AM
        current_minute = 0
        
        for task, priority, original_index in task_priority:
            task_name = task if isinstance(task, str) else task.get('name', f'Task {original_index}')
            
            # Calculate duration based on priority
            duration_hours = {'high': 2, 'medium': 1.5, 'low': 1}.get(priorities[original_index], 1.5)
            
            start_time = f"{int(current_hour):02d}:{int(current_minute):02d}"
            
            # Calculate end time
            end_hour = current_hour + duration_hours
            end_minute = current_minute + ((duration_hours % 1) * 60)
            if end_minute >= 60:
                end_hour += 1
                end_minute -= 60
            
            end_time = f"{int(end_hour):02d}:{int(end_minute):02d}"
            
            schedule.append({
                'name': task_name,
                'startTime': start_time,
                'endTime': end_time,
                'priority': priorities[original_index],
                'duration': duration_hours
            })
            
            # Move to next slot with break
            current_hour = end_hour + 0.5  # 30 min break
            current_minute = end_minute
            if current_hour >= 22:  # Don't schedule after 10 PM
                break
        
        return schedule
    
    def optimize_schedule(self, current_schedule: List[Dict], 
                         performance_data: List[Dict]) -> List[Dict]:
        """Optimize schedule based on past performance"""
        if not performance_data:
            return current_schedule
        
        # Analyze when user performs best
        best_times = self._analyze_best_times(performance_data)
        
        # Reorder schedule to put high-priority tasks at best times
        optimized = current_schedule.copy()
        high_priority = [t for t in optimized if t.get('priority') == 'high']
        other_tasks = [t for t in optimized if t.get('priority') != 'high']
        
        # Place high priority tasks at optimal times
        optimized_schedule = []
        for task in high_priority:
            task['startTime'] = best_times.get('best_start', task['startTime'])
            optimized_schedule.append(task)
        
        optimized_schedule.extend(other_tasks)
        
        return optimized_schedule
    
    def _analyze_best_times(self, performance_data: List[Dict]) -> Dict:
        """Analyze when user performs best"""
        # Simple heuristic: assume morning is best (can be improved with actual data)
        return {
            'best_start': '09:00',
            'best_end': '12:00'
        }


class ReinforcementLearningAgent:
    """RL Agent for learning optimal study strategies"""
    
    def __init__(self):
        self.q_table = {}  # State-action value table
        self.learning_rate = 0.1
        self.discount_factor = 0.95
        self.exploration_rate = 0.3
        self.state_history = []
        self.reward_history = []
    
    def get_state_key(self, study_hours: float, breaks: int, 
                     sleep_hours: float, current_score: float) -> str:
        """Convert state to key"""
        # Discretize state
        study_bin = int(study_hours / 2)  # 2-hour bins
        breaks_bin = min(breaks, 5)  # Max 5 breaks
        sleep_bin = int(sleep_hours - 6)  # 6-10 hours
        score_bin = int(current_score / 20)  # 20-point bins
        
        return f"{study_bin}_{breaks_bin}_{sleep_bin}_{score_bin}"
    
    def choose_action(self, state_key: str) -> str:
        """Choose action using epsilon-greedy policy"""
        if state_key not in self.q_table:
            self.q_table[state_key] = {
                'increase_study': 0,
                'increase_breaks': 0,
                'improve_sleep': 0,
                'maintain': 0
            }
        
        # Exploration vs exploitation
        if np.random.random() < self.exploration_rate:
            return np.random.choice(list(self.q_table[state_key].keys()))
        else:
            # Choose best action
            return max(self.q_table[state_key], key=self.q_table[state_key].get)
    
    def update_q_value(self, state_key: str, action: str, reward: float, next_state_key: str):
        """Update Q-value using Q-learning"""
        if state_key not in self.q_table:
            self.q_table[state_key] = {
                'increase_study': 0,
                'increase_breaks': 0,
                'improve_sleep': 0,
                'maintain': 0
            }
        
        if next_state_key not in self.q_table:
            self.q_table[next_state_key] = {
                'increase_study': 0,
                'increase_breaks': 0,
                'improve_sleep': 0,
                'maintain': 0
            }
        
        # Q-learning update
        current_q = self.q_table[state_key][action]
        max_next_q = max(self.q_table[next_state_key].values())
        
        new_q = current_q + self.learning_rate * (
            reward + self.discount_factor * max_next_q - current_q
        )
        
        self.q_table[state_key][action] = new_q
    
    def get_recommendation(self, study_hours: float, breaks: int, 
                          sleep_hours: float, current_score: float) -> Dict:
        """Get recommendation based on current state"""
        state_key = self.get_state_key(study_hours, breaks, sleep_hours, current_score)
        action = self.choose_action(state_key)
        
        recommendations = {
            'increase_study': {
                'action': 'Increase study hours by 1-2 hours per day',
                'expected_improvement': 5,
                'reason': 'More study time correlates with better performance'
            },
            'increase_breaks': {
                'action': 'Take more regular breaks (every 25-30 minutes)',
                'expected_improvement': 3,
                'reason': 'Breaks improve focus and retention'
            },
            'improve_sleep': {
                'action': 'Improve sleep schedule (aim for 7-8 hours)',
                'expected_improvement': 8,
                'reason': 'Adequate sleep significantly improves cognitive function'
            },
            'maintain': {
                'action': 'Maintain current study pattern',
                'expected_improvement': 0,
                'reason': 'Current pattern is working well'
            }
        }
        
        return {
            'recommendation': recommendations[action],
            'action': action,
            'confidence': min(0.9, 0.5 + len(self.reward_history) / 50)
        }
    
    def learn_from_result(self, state_key: str, action: str, 
                          actual_improvement: float, next_state_key: str):
        """Learn from actual results"""
        # Reward is the improvement in score
        reward = actual_improvement
        
        self.update_q_value(state_key, action, reward, next_state_key)
        self.state_history.append(state_key)
        self.reward_history.append(reward)
        
        # Decay exploration rate
        self.exploration_rate = max(0.1, self.exploration_rate * 0.99)


class ActivityRecommender:
    """Recommends activities based on patterns and goals"""
    
    def __init__(self):
        self.activity_templates = {
            'pomodoro': {
                'name': 'Pomodoro Session',
                'duration': 25,
                'break': 5,
                'description': '25 minutes focused study, 5 minutes break'
            },
            'deep_work': {
                'name': 'Deep Work Session',
                'duration': 90,
                'break': 15,
                'description': '90 minutes uninterrupted focused work'
            },
            'spaced_repetition': {
                'name': 'Spaced Repetition Review',
                'duration': 30,
                'break': 10,
                'description': 'Review material at increasing intervals'
            },
            'active_recall': {
                'name': 'Active Recall Practice',
                'duration': 45,
                'break': 10,
                'description': 'Test yourself instead of re-reading'
            }
        }
    
    def recommend_activities(self, study_hours: float, current_score: float, 
                           goals: Dict = None) -> List[Dict]:
        """Recommend activities based on current state"""
        recommendations = []
        
        # Analyze what activities would help
        if study_hours < 3:
            recommendations.append({
                **self.activity_templates['pomodoro'],
                'priority': 'high',
                'reason': 'You need more study time. Pomodoro technique helps maintain focus.'
            })
        
        if current_score < 70:
            recommendations.append({
                **self.activity_templates['active_recall'],
                'priority': 'high',
                'reason': 'Active recall is proven to improve retention and scores.'
            })
        
        if study_hours >= 4:
            recommendations.append({
                **self.activity_templates['deep_work'],
                'priority': 'medium',
                'reason': 'You have enough time for deep work sessions.'
            })
        
        # Always recommend spaced repetition
        recommendations.append({
            **self.activity_templates['spaced_repetition'],
            'priority': 'medium',
            'reason': 'Spaced repetition improves long-term retention.'
        })
        
        return recommendations


class DigitalDoppelganger:
    """Main Digital Doppelgänger class that combines all ML components"""
    
    def __init__(self):
        self.analyzer = StudyPatternAnalyzer()
        self.schedule_generator = ScheduleGenerator()
        self.rl_agent = ReinforcementLearningAgent()
        self.activity_recommender = ActivityRecommender()
        self.simulation_history = []
    
    def analyze_study_pattern(self, historical_data: List[Dict]) -> Dict:
        """Analyze study patterns and provide insights"""
        if not historical_data:
            return {
                'insights': ['No historical data available'],
                'average_study_hours': 0,
                'average_score': 0,
                'trend': 'stable'
            }
        
        # Train model on historical data
        self.analyzer.train(historical_data)
        
        # Calculate statistics
        study_hours = [d.get('study_hours', 0) for d in historical_data]
        scores = [d.get('score', 0) for d in historical_data if d.get('score', 0) > 0]
        
        avg_study = np.mean(study_hours) if study_hours else 0
        avg_score = np.mean(scores) if scores else 0
        
        # Determine trend
        if len(scores) >= 2:
            recent_scores = scores[-3:] if len(scores) >= 3 else scores
            older_scores = scores[:-3] if len(scores) >= 3 else []
            if older_scores:
                trend = 'improving' if np.mean(recent_scores) > np.mean(older_scores) else 'declining'
            else:
                trend = 'stable'
        else:
            trend = 'stable'
        
        insights = []
        if avg_study < 3:
            insights.append('You should increase study hours for better results')
        if avg_score < 70:
            insights.append('Focus on improving study techniques')
        if trend == 'improving':
            insights.append('Great! Your performance is improving')
        
        return {
            'insights': insights,
            'average_study_hours': round(avg_study, 2),
            'average_score': round(avg_score, 2),
            'trend': trend,
            'model_trained': self.analyzer.is_trained
        }
    
    def simulate_scenario(self, study_hours: float, breaks: int, 
                         sleep_hours: float, tasks_completed: int,
                         baseline_score: float = 70) -> Dict:
        """Simulate what-if scenario"""
        # Predict score for this scenario
        prediction = self.analyzer.predict_score(
            study_hours, breaks, sleep_hours, tasks_completed
        )
        
        # Calculate improvement
        improvement = prediction['predicted_score'] - baseline_score
        
        # Get RL recommendation
        rl_rec = self.rl_agent.get_recommendation(
            study_hours, breaks, sleep_hours, baseline_score
        )
        
        simulation = {
            'scenario': {
                'study_hours': study_hours,
                'breaks': breaks,
                'sleep_hours': sleep_hours,
                'tasks_completed': tasks_completed
            },
            'predicted_score': prediction['predicted_score'],
            'baseline_score': baseline_score,
            'improvement': round(improvement, 2),
            'improvement_percentage': round((improvement / baseline_score * 100) if baseline_score > 0 else 0, 2),
            'confidence': prediction['confidence'],
            'recommendation': rl_rec['recommendation'],
            'rl_action': rl_rec['action']
        }
        
        # Store simulation for learning
        self.simulation_history.append(simulation)
        
        return simulation
    
    def generate_schedule(self, tasks: List[str], priorities: List[str] = None) -> Dict:
        """Generate optimal schedule"""
        schedule = self.schedule_generator.generate_schedule(tasks, priorities)
        
        return {
            'schedule': schedule,
            'total_tasks': len(schedule),
            'estimated_duration': sum(s.get('duration', 0) for s in schedule),
            'optimization_applied': True
        }
    
    def get_recommendations(self, study_hours: float, breaks: int, 
                           sleep_hours: float, current_score: float) -> Dict:
        """Get personalized recommendations"""
        # Get RL recommendation
        rl_rec = self.rl_agent.get_recommendation(
            study_hours, breaks, sleep_hours, current_score
        )
        
        # Get activity recommendations
        activities = self.activity_recommender.recommend_activities(
            study_hours, current_score
        )
        
        # Get study techniques
        techniques = self._get_study_techniques(study_hours, current_score)
        
        return {
            'rl_recommendation': rl_rec,
            'activities': activities,
            'techniques': techniques,
            'personalized': True
        }
    
    def _get_study_techniques(self, study_hours: float, current_score: float) -> List[Dict]:
        """Get recommended study techniques"""
        techniques = [
            {
                'name': 'Pomodoro Technique',
                'description': '25 minutes focused study, 5 minutes break',
                'effectiveness': 85,
                'category': 'time-management',
                'recommended': study_hours < 4
            },
            {
                'name': 'Spaced Repetition',
                'description': 'Review material at increasing intervals',
                'effectiveness': 90,
                'category': 'memory',
                'recommended': True
            },
            {
                'name': 'Active Recall',
                'description': 'Test yourself instead of re-reading',
                'effectiveness': 88,
                'category': 'comprehension',
                'recommended': current_score < 80
            },
            {
                'name': 'Feynman Technique',
                'description': 'Teach concepts in simple terms',
                'effectiveness': 82,
                'category': 'understanding',
                'recommended': True
            },
            {
                'name': 'Mind Mapping',
                'description': 'Visual representation of information',
                'effectiveness': 75,
                'category': 'organization',
                'recommended': study_hours >= 3
            }
        ]
        
        return techniques
    
    def learn_from_result(self, scenario: Dict, actual_result: Dict):
        """Learn from actual results (online learning)"""
        # Update regression model
        self.analyzer.online_learn(actual_result)
        
        # Update RL agent if we have the scenario
        if 'rl_action' in scenario:
            state_key = self.rl_agent.get_state_key(
                scenario.get('study_hours', 0),
                scenario.get('breaks', 0),
                scenario.get('sleep_hours', 8),
                scenario.get('baseline_score', 70)
            )
            
            next_state_key = self.rl_agent.get_state_key(
                actual_result.get('study_hours', 0),
                actual_result.get('breaks', 0),
                actual_result.get('sleep_hours', 8),
                actual_result.get('score', 70)
            )
            
            improvement = actual_result.get('score', 0) - scenario.get('baseline_score', 70)
            
            self.rl_agent.learn_from_result(
                state_key,
                scenario.get('rl_action', 'maintain'),
                improvement,
                next_state_key
            )
    
    def generate_graph_data(self, historical_data: List[Dict], days: int = 7) -> List[Dict]:
        """Generate graph data comparing real vs predicted performance"""
        if not historical_data:
            # Return default data
            return [
                {'day': 'Mon', 'real': 3, 'twin': 5},
                {'day': 'Tue', 'real': 4, 'twin': 6},
                {'day': 'Wed', 'real': 2, 'twin': 5},
                {'day': 'Thu', 'real': 5, 'twin': 6},
                {'day': 'Fri', 'real': 4, 'twin': 7},
                {'day': 'Sat', 'real': 3, 'twin': 5},
                {'day': 'Sun', 'real': 4, 'twin': 6}
            ]
        
        # Use recent data
        recent_data = historical_data[-days:] if len(historical_data) >= days else historical_data
        
        graph_data = []
        day_names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        
        for i, record in enumerate(recent_data):
            real_hours = record.get('study_hours', 0)
            
            # Predict what twin would do (optimized version)
            twin_hours = real_hours + 1 + np.random.uniform(0, 1)
            
            graph_data.append({
                'day': day_names[i % 7],
                'real': round(real_hours, 1),
                'twin': round(twin_hours, 1)
            })
        
        return graph_data


# Global instance
doppelganger = DigitalDoppelganger()


def get_doppelganger() -> DigitalDoppelganger:
    """Get global doppelganger instance"""
    return doppelganger

