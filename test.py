from flask import Flask, jsonify
from main import draw_x_pattern


app = Flask(__name__)

@app.route('/')
def nagoya_travel():
    return open('nagoya.html', encoding='utf-8').read()

@app.route('/tech')
def tech_html():
    return open('tech.html', encoding='utf-8').read()

@app.route('/myid')
def my_student_id():
    return "68130669"

@app.route('/draw/<int:n>')
def draw_pattern(n):
    return f"<pre>{draw_x_pattern(n)}</pre>"

@app.route('/sum/<int:xx>/<int:yy>')
def sum_numbers(xx, yy):
    zz = xx + yy
    return f"The result of sum between {xx} and {yy} is {zz}"

@app.route('/concat/<s1>/<s2>')
def concat_strings(s1, s2):
    try:
        int(s1)  
        int(s2)  
        result = s1 + s2
        return f"The concatenation of {s1} and {s2} is {result}"
    except ValueError:
        return "You are using miss data type for operation"

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)