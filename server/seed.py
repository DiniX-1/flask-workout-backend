from app import app
from models import db, Workout, Exercise, WorkoutExercise

with app.app_context():
    print("Clearing out old records...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Creating core exercises...")
    ex1 = Exercise(name="Pushups", muscle_group="Chest")
    ex2 = Exercise(name="Squats", muscle_group="Legs")
    ex3 = Exercise(name="Pullups", muscle_group="Back")
    db.session.add_all([ex1, ex2, ex3])
    db.session.commit()

    print("Creating workout routines...")
    w1 = Workout(name="Full Body A", description="An entry-level compound program.")
    w2 = Workout(name="Upper Body Blast", description="Focusing purely on the push/pull chain.")
    db.session.add_all([w1, w2])
    db.session.commit()

    print("Mapping exercises to workouts...")
    we1 = WorkoutExercise(workout_id=w1.id, exercise_id=ex1.id, sets=3, reps=12, duration=10)
    we2 = WorkoutExercise(workout_id=w1.id, exercise_id=ex2.id, sets=4, reps=10, duration=15)
    we3 = WorkoutExercise(workout_id=w2.id, exercise_id=ex3.id, sets=4, reps=8, duration=12)
    db.session.add_all([we1, we2, we3])
    db.session.commit()

    print("Database seeding completed successfully!")
