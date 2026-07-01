from flask import Flask, render_template_string
import pandas as pd
import os

app = Flask(__name__)

@app.route('/')
def home():
    # Load the CSV
    df = pd.read_csv('all_quotes.csv')
    # Convert to HTML table
    table = df.to_html(classes='table table-striped table-hover')
    
    # Render using the template we just created
    with open('templates/index.html', 'r') as f:
        template = f.read()
        
    return render_template_string(template, table=table)

if __name__ == '__main__':
    app.run(debug=True, port=5000)