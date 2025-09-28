"""
Course Progress Tracker for Energy Trading Course
================================================

This script tracks your progress through the course modules.
"""

import json
import os
from datetime import datetime

class CourseProgress:
    def __init__(self):
        self.progress_file = "course_progress.json"
        self.load_progress()
    
    def load_progress(self):
        """Load progress from file"""
        if os.path.exists(self.progress_file):
            with open(self.progress_file, 'r') as f:
                self.progress = json.load(f)
        else:
            self.progress = {
                'start_date': datetime.now().isoformat(),
                'modules_completed': [],
                'exercises_completed': [],
                'current_module': '01_energy_markets_fundamentals',
                'notes': []
            }
    
    def save_progress(self):
        """Save progress to file"""
        with open(self.progress_file, 'w') as f:
            json.dump(self.progress, f, indent=2)
    
    def complete_module(self, module_name):
        """Mark a module as completed"""
        if module_name not in self.progress['modules_completed']:
            self.progress['modules_completed'].append(module_name)
            self.save_progress()
            print(f"✓ Completed module: {module_name}")
    
    def complete_exercise(self, exercise_name):
        """Mark an exercise as completed"""
        if exercise_name not in self.progress['exercises_completed']:
            self.progress['exercises_completed'].append(exercise_name)
            self.save_progress()
            print(f"✓ Completed exercise: {exercise_name}")
    
    def get_progress_summary(self):
        """Get progress summary"""
        total_modules = 24  # Total number of modules
        total_exercises = 50  # Total number of exercises
        
        completed_modules = len(self.progress['modules_completed'])
        completed_exercises = len(self.progress['exercises_completed'])
        
        module_progress = (completed_modules / total_modules) * 100
        exercise_progress = (completed_exercises / total_exercises) * 100
        
        print(f"\nCOURSE PROGRESS SUMMARY:")
        print(f"Modules completed: {completed_modules}/{total_modules} ({module_progress:.1f}%)")
        print(f"Exercises completed: {completed_exercises}/{total_exercises} ({exercise_progress:.1f}%)")
        print(f"Current module: {self.progress['current_module']}")
        
        return {
            'module_progress': module_progress,
            'exercise_progress': exercise_progress
        }

if __name__ == "__main__":
    tracker = CourseProgress()
    tracker.get_progress_summary()
