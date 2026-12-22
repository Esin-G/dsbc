from flask import Flask,render_template, request
import pickle
app = Flask(__name__)
model = pickle.load(open('salary.pkl', 'rb'))
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    name = request.form.get('name')
    experience=request.form.get('experience')
    test_score=request.form.get('test_score')
    interview_score=request.form.get('interview_score')
    prediction = model.predict([[int(experience), int(test_score), int(interview_score)]])
    return render_template('index.html', name=name, prediction=(prediction[0]))
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)