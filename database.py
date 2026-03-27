import os
import psycopg2
from psycopg2.extras import RealDictCursor

def get_db_connection():
    return psycopg2.connect(
        host='localhost',
        database='Flightdb',
        user='changshuang',
        password='pinkfloyd',
        port='5432'
    )

# display all the available flights
def search_flights_db(origin, dest, start, end):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    query = """
        SELECT fs.flight_number, f.departure_date, fs.origin_code, 
               fs.dest_code, fs.departure_time
        FROM FlightService fs
        JOIN Flight f ON fs.flight_number = f.flight_number
        WHERE fs.origin_code = %s AND fs.dest_code = %s
        AND f.departure_date BETWEEN %s AND %s;
    """
    cur.execute(query, (origin, dest, start, end))
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results

# see the number of available seats, and capacity of the plane
def get_seat_info(f_num, d_date):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    query = """
        SELECT a.capacity,
               (a.capacity - (SELECT COUNT(*) FROM Booking b 
                              WHERE b.flight_number = %s AND b.departure_date = %s)) as available
        FROM Flight f
        JOIN Aircraft a ON f.plane_type = a.plane_type
        WHERE f.flight_number = %s AND f.departure_date = %s;
    """
    cur.execute(query, (f_num, d_date, f_num, d_date))
    result = cur.fetchone()
    cur.close()
    conn.close()
    return result