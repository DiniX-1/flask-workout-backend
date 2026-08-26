from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import validates

# Define naming convention for safe migrations
metadata = MetaData(naming_convention={
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
})

db = SQLAlchemy(metadata=metadata)

class Workout(db.Model):
    __tablename__ = 'workouts'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    description = db.Column(db.String)

    # Relationship to join table
    workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade="all, delete-orphan")

    # Model Validations
    @validates('name')
    def validate_name(self, key, value):
        if not value or len(value.strip()) < 3:
            raise ValueError("Workout name must be at least 3 characters long.")
        return value

class Exercise(db.Model):
    __tablename__ = 'exercises'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    muscle_group = db.Column(db.String, nullable=False)

    # Table Constraints (Ensures duplicate base exercises aren't created)
    __table_args__ = (
        UniqueConstraint('name', name='uq_exercise_name'),
    )

    # Relationship to join table
    workout_exercises = db.relationship('WorkoutExercise', back_populates='exercise', cascade="all, delete-orphan")

    # Model Validations
    @validates('name', 'muscle_group')
    def validate_fields(self, key, value):
        if not value or len(value.strip()) == 0:
            raise ValueError(f"Exercise {key} cannot be empty.")
        return value

class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    sets = db.Column(db.Integer, nullable=False)
    reps = db.Column(db.Integer, nullable=False)
    duration = db.Column(db.Integer)  # in minutes or seconds

    # Table Constraints (Validates numerical parameters at database level)
    __table_args__ = (
        CheckConstraint('sets > 0', name='check_sets_positive'),
        CheckConstraint('reps > 0', name='check_reps_positive'),
    )

    # Relationships linking back
    workout = db.relationship('Workout', back_populates='workout_exercises')
    exercise = db.relationship('Exercise', back_populates='workout_exercises')
