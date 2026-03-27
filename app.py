from flask import Flask, render_template, request
import database

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

# results
@app.route('/search', methods=['POST'])
def search_results():
    origin = request.form.get('origin_code')
    dest = request.form.get('dest_code')
    start = request.form.get('start_date')
    end = request.form.get('end_date')
    
    flights = database.search_flights_db(origin, dest, start, end)
    
    return render_template('results.html', flights=flights)

# details
@app.route('/details/<f_num>/<d_date>')
def details(f_num, d_date):
    seat_info = database.get_seat_info(f_num, d_date)
    
    return render_template('details.html', 
                           f_num=f_num, 
                           d_date=d_date, 
                           info=seat_info)

if __name__ == '__main__':
    app.run(debug=True, port=5000)