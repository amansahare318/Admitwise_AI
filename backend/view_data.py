#!/usr/bin/env python3
"""
Simple web interface to view database tables
"""

from flask import Flask, render_template_string
import mysql.connector
import pandas as pd

app = Flask(__name__)

# Database configuration
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Aman@567",  
    "database": "cutoff_db",
    "port": 3307   
}

# HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>AdmitWise AI - Database Viewer</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .container { max-width: 1200px; margin: 0 auto; }
        .table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        .table th, .table td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        .table th { background-color: #f2f2f2; }
        .stats { background: #f9f9f9; padding: 15px; border-radius: 5px; margin: 20px 0; }
        .year-stats { display: flex; gap: 20px; flex-wrap: wrap; }
        .year-stat { background: #e3f2fd; padding: 10px; border-radius: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🗄️ AdmitWise AI - Database Viewer</h1>
        
        <div class="stats">
            <h2>📊 Database Statistics</h2>
            <p><strong>Total Tables:</strong> {{ total_tables }}</p>
            <p><strong>Total Records:</strong> {{ total_records:, }}</p>
        </div>

        {% for table_info in tables %}
        <div class="stats">
            <h2>📋 Table: {{ table_info.name }}</h2>
            <p><strong>Total Records:</strong> {{ table_info.total_records:, }}</p>
            
            <div class="year-stats">
                {% for year, count in table_info.year_stats %}
                <div class="year-stat">
                    <strong>{{ year }}:</strong> {{ count:, }} records
                </div>
                {% endfor %}
            </div>
        </div>

        <h3>Sample Data (First 10 rows)</h3>
        <table class="table">
            <thead>
                <tr>
                    {% for col in table_info.columns %}
                    <th>{{ col }}</th>
                    {% endfor %}
                </tr>
            </thead>
            <tbody>
                {% for row in table_info.sample_data %}
                <tr>
                    {% for cell in row %}
                    <td>{{ cell }}</td>
                    {% endfor %}
                </tr>
                {% endfor %}
            </tbody>
        </table>
        {% endfor %}
    </div>
</body>
</html>
"""

def get_database_info():
    """Get database information"""
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        
        # Get all tables
        cursor.execute("SHOW TABLES")
        tables = [table[0] for table in cursor.fetchall()]
        
        total_records = 0
        tables_info = []
        
        for table_name in tables:
            # Count total records
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            table_count = cursor.fetchone()[0]
            total_records += table_count
            
            # Get year statistics
            cursor.execute(f"SELECT year, COUNT(*) as count FROM {table_name} GROUP BY year ORDER BY year")
            year_stats = cursor.fetchall()
            
            # Get column names
            cursor.execute(f"DESCRIBE {table_name}")
            columns = [col[0] for col in cursor.fetchall()]
            
            # Get sample data
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 10")
            sample_data = cursor.fetchall()
            
            tables_info.append({
                'name': table_name,
                'total_records': table_count,
                'year_stats': year_stats,
                'columns': columns,
                'sample_data': sample_data
            })
        
        cursor.close()
        conn.close()
        
        return {
            'total_tables': len(tables),
            'total_records': total_records,
            'tables': tables_info
        }
        
    except Exception as e:
        return {'error': str(e)}

@app.route('/')
def view_database():
    """View database tables"""
    data = get_database_info()
    return render_template_string(HTML_TEMPLATE, **data)

if __name__ == '__main__':
    print("🌐 Starting Database Viewer...")
    print("📱 Open your browser and go to: http://localhost:5001")
    app.run(debug=True, port=5001)

