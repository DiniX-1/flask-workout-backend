import os
from flask import Flask, request, jsonify, make_response
from flask_migrate import Migrate
from models import db, Workout, Exercise, WorkoutExercise
from schemas import ma, workout_schema, workouts_schema, exercise_schema, exercises_schema, workout_exercise_schema
from marshmallow import ValidationError

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///workout_app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

db.init_app(app)
ma.init_app(app)
migrate = Migrate(app, db)

@app.route('/workouts', methods=['GET', 'POST'])
def handle_workouts():
    if request.method == 'GET':
        workouts = Workout.query.all()
        return make_response(workouts_schema.jsonify(workouts), 200)
    elif request.method == 'POST':
        try:
            data = request.get_json()
            validated_data = workout_schema.load(data)
            db.session.add(validated_data)
            db.session.commit()
            return make_response(workout_schema.jsonify(validated_data), 201)
        except ValidationError as err:
            return make_response(jsonify({"errors": err.messages}), 400)
        except ValueError as err:
            return make_response(jsonify({"errors": [str(err)]}), 400)

@app.route('/workouts/<int:id>', methods=['GET', 'DELETE'])
def handle_workout_by_id(id):
    workout = Workout.query.get(id)
    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)
    if request.method == 'GET':
        return make_response(workout_schema.jsonify(workout), 200)
    elif request.method == 'DELETE':
        db.session.delete(workout)
        db.session.commit()
        return make_response(jsonify({"message": "Workout successfully deleted"}), 200)

@app.route('/exercises', methods=['GET', 'POST'])
def handle_exercises():
    if request.method == 'GET':
        exercises = Exercise.query.all()
        return make_response(exercises_schema.jsonify(exercises), 200)
    elif request.method == 'POST':
        try:
            data = request.get_json()
            validated_data = exercise_schema.load(data)
            db.session.add(validated_data)
            db.session.commit()
            return make_response(exercise_schema.jsonify(validated_data), 201)
        except ValidationError as err:
            return make_response(jsonify({"errors": err.messages}), 400)
        except ValueError as err:
            return make_response(jsonify({"errors": [str(err)]}), 400)

@app.route('/workout_exercises', methods=['POST'])
def add_exercise_to_workout():
    try:
        data = request.get_json()
        if not Workout.query.get(data.get('workout_id')):
            return make_response(jsonify({"error": "Targeted Workout not found"}), 404)
        if not Exercise.query.get(data.get('exercise_id')):
            return make_response(jsonify({"error": "Targeted Exercise not found"}), 404)
        new_relation = workout_exercise_schema.load(data, session=db.session)
        db.session.add(new_relation)
        db.session.commit()
        return make_response(workout_exercise_schema.jsonify(new_relation), 201)
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 400)

if __name__ == '__main__':
    app.run(port=5555, debug=True)
