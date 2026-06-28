import os
import sqlite3
from datetime import datetime
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, abort

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change-this-secret-key'
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
app.config['DATABASE'] = 'students.db'
app.config['MAX_CONTENT_LENGTH'] = 4 * 1024 * 1024

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

REGIONS = {
    'Ashanti Region': ['Kumasi Metropolitan', 'Oforikrom', 'Ejisu', 'Asokore Mampong', 'Kwabre East'],
    'Greater Accra Region': ['Accra Metropolitan', 'Tema Metropolitan', 'Ga East', 'La Nkwantanang-Madina'],
    'Central Region': ['Cape Coast Metropolitan', 'Komenda Edina Eguafo Abrem', 'Mfantsiman'],
    'Northern Region': ['Tamale Metropolitan', 'Sagnarigu', 'Yendi Municipal'],
    'Western Region': ['Sekondi Takoradi Metropolitan', 'Tarkwa Nsuaem', 'Ahanta West'],
    'Eastern Region': ['New Juaben South', 'Akuapem North', 'Birim Central'],
    'Volta Region': ['Ho Municipal', 'Keta Municipal', 'Hohoe Municipal']
}


def get_db_connection():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_filename TEXT NOT NULL,
            first_name TEXT NOT NULL,
            middle_name TEXT,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            date_of_birth TEXT NOT NULL,
            gender TEXT NOT NULL,
            phone_number TEXT NOT NULL,
            address TEXT NOT NULL,
            state_of_origin TEXT NOT NULL,
            local_government TEXT NOT NULL,
            next_of_kin TEXT NOT NULL,
            jamb_score INTEGER NOT NULL,
            admission_status TEXT NOT NULL DEFAULT 'undecided',
            created_at TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def full_name(student):
    parts = [student['first_name'], student['middle_name'], student['last_name']]
    return ' '.join([part for part in parts if part]).strip()


@app.context_processor
def utility_processor():
    return dict(full_name=full_name)


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/form')
def form():
    return render_template('form.html', regions=REGIONS)


@app.route('/api/local-governments/<region>')
def local_governments(region):
    return jsonify(REGIONS.get(region, []))


@app.route('/students/create', methods=['POST'])
def create_student():
    required_fields = ['first_name', 'last_name', 'email', 'date_of_birth', 'gender', 'phone_number',
                       'address', 'state_of_origin', 'local_government', 'next_of_kin', 'jamb_score']
    for field in required_fields:
        if not request.form.get(field):
            flash('Please fill all required fields.', 'error')
            return redirect(url_for('form'))

    image = request.files.get('student_image')
    if image is None or not image.filename.strip():
        flash('Please upload a student image before submitting the form.', 'error')
        return redirect(url_for('form'))
    if not allowed_file(image.filename):
        flash('Only PNG, JPG, JPEG, GIF, and WEBP images are allowed.', 'error')
        return redirect(url_for('form'))

    try:
        jamb_score = int(request.form['jamb_score'])
        if jamb_score < 0 or jamb_score > 400:
            raise ValueError
    except ValueError:
        flash('JAMB score must be a number between 0 and 400.', 'error')
        return redirect(url_for('form'))

    filename = secure_filename(image.filename)
    if not filename:
        flash('Please upload a valid student image file.', 'error')
        return redirect(url_for('form'))

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    unique_filename = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{filename}"
    image.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_filename))

    conn = get_db_connection()
    try:
        conn.execute('''
            INSERT INTO students (
                image_filename, first_name, middle_name, last_name, email, date_of_birth, gender,
                phone_number, address, state_of_origin, local_government, next_of_kin, jamb_score,
                admission_status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            unique_filename,
            request.form['first_name'].strip(),
            request.form.get('middle_name', '').strip(),
            request.form['last_name'].strip(),
            request.form['email'].strip().lower(),
            request.form['date_of_birth'],
            request.form['gender'],
            request.form['phone_number'].strip(),
            request.form['address'].strip(),
            request.form['state_of_origin'],
            request.form['local_government'],
            request.form['next_of_kin'].strip(),
            jamb_score,
            'undecided',
            datetime.utcnow().isoformat()
        ))
        conn.commit()
        flash('Student record saved successfully.', 'success')
        return redirect(url_for('students'))
    except sqlite3.IntegrityError:
        flash('A student with this email already exists.', 'error')
        return redirect(url_for('form'))
    finally:
        conn.close()


@app.route('/students')
def students():
    name = request.args.get('name', '').strip()
    status = request.args.get('status', '').strip()
    gender = request.args.get('gender', '').strip()
    jamb_score = request.args.get('jamb_score', '').strip()

    query = 'SELECT * FROM students WHERE 1=1'
    params = []
    if name:
        query += " AND (first_name || ' ' || middle_name || ' ' || last_name) LIKE ?"
        params.append(f'%{name}%')
    if status:
        query += ' AND admission_status = ?'
        params.append(status)
    if gender:
        query += ' AND gender = ?'
        params.append(gender)
    if jamb_score:
        query += ' AND jamb_score >= ?'
        params.append(jamb_score)
    query += ' ORDER BY id DESC'

    conn = get_db_connection()
    records = conn.execute(query, params).fetchall()
    conn.close()
    return render_template('students.html', students=records)


@app.route('/students/<int:student_id>')
def student_detail(student_id):
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    conn.close()
    if student is None:
        abort(404)
    return render_template('detail.html', student=student)


@app.route('/students/<int:student_id>/status', methods=['POST'])
def update_status(student_id):
    data = request.get_json(silent=True) or request.form
    status = data.get('admission_status')
    if status not in ['undecided', 'admitted', 'rejected']:
        return jsonify({'success': False, 'message': 'Invalid status'}), 400
    conn = get_db_connection()
    conn.execute('UPDATE students SET admission_status = ? WHERE id = ?', (status, student_id))
    conn.commit()
    conn.close()
    return jsonify({'success': True, 'status': status})


@app.route('/students/<int:student_id>/delete', methods=['POST'])
def delete_student(student_id):
    conn = get_db_connection()
    student = conn.execute('SELECT image_filename FROM students WHERE id = ?', (student_id,)).fetchone()
    if student:
        conn.execute('DELETE FROM students WHERE id = ?', (student_id,))
        conn.commit()
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], student['image_filename'])
        if os.path.exists(image_path):
            os.remove(image_path)
    conn.close()
    flash('Student record deleted.', 'success')
    return redirect(url_for('students'))


if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    init_db()
    app.run(debug=True)
