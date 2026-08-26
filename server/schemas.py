from flask_marshmallow import Marshmallow
from marshmallow import fields, validate
from models import Workout, Exercise, WorkoutExercise

ma = Marshmallow()

class ExerciseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Exercise
        load_instance = True
        sqla_session = ma.SQLAlchemyAutoSchema.Meta.sqla_session

    name = fields.String(required=True, validate=validate.Length(min=2, max=50))
    muscle_group = fields.String(required=True, validate=validate.Length(min=2, max=30))

class WorkoutExerciseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = WorkoutExercise
        load_instance = True
        include_fk = True

    sets = fields.Integer(required=True, validate=validate.Range(min=1, max=20))
    reps = fields.Integer(required=True, validate=validate.Range(min=1, max=100))
    exercise = fields.Nested(ExerciseSchema, dump_only=True)

class WorkoutSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Workout
        load_instance = True

    name = fields.String(required=True, validate=validate.Length(min=3, max=100))
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()
