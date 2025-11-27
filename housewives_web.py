#!/usr/bin/env python3
"""
Real Housewives SPO Correlator - Web Interface
Simple Flask-based web interface for the correlation engine
"""

from flask import Flask, render_template_string, request, jsonify
from housewives_spo_correlator import HousewivesSPOCorrelator
import json

app = Flask(__name__)
correlator = HousewivesSPOCorrelator()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🍷 Real Housewives SPO Correlation Engine</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
        }

        .header {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            text-align: center;
            margin-bottom: 30px;
        }

        h1 {
            color: #764ba2;
            font-size: 2.5em;
            margin-bottom: 10px;
        }

        .tagline {
            color: #666;
            font-size: 1.2em;
            font-style: italic;
        }

        .search-box {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-bottom: 30px;
        }

        .search-input {
            width: 100%;
            padding: 15px;
            font-size: 1.1em;
            border: 2px solid #ddd;
            border-radius: 8px;
            margin-bottom: 15px;
            transition: border-color 0.3s;
        }

        .search-input:focus {
            outline: none;
            border-color: #764ba2;
        }

        .button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px 30px;
            border: none;
            border-radius: 8px;
            font-size: 1.1em;
            cursor: pointer;
            transition: transform 0.2s;
            margin-right: 10px;
            margin-bottom: 10px;
        }

        .button:hover {
            transform: translateY(-2px);
        }

        .button-secondary {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        }

        .results {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            display: none;
        }

        .results.show {
            display: block;
            animation: slideIn 0.3s ease-out;
        }

        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .spo-term {
            color: #764ba2;
            font-size: 2em;
            font-weight: bold;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #764ba2;
        }

        .analogy-title {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            border-radius: 8px;
            font-size: 1.5em;
            margin-bottom: 20px;
        }

        .section {
            margin-bottom: 25px;
        }

        .section-title {
            color: #764ba2;
            font-size: 1.3em;
            margin-bottom: 10px;
            font-weight: bold;
        }

        .explanation {
            line-height: 1.6;
            color: #333;
            font-size: 1.1em;
        }

        .data-points {
            list-style: none;
        }

        .data-points li {
            padding: 10px;
            margin-bottom: 8px;
            background: #f8f9fa;
            border-left: 4px solid #764ba2;
            border-radius: 4px;
        }

        .example {
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            border-radius: 4px;
            font-style: italic;
            line-height: 1.6;
        }

        .error {
            background: #f8d7da;
            color: #721c24;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #f5c6cb;
        }

        .terms-list {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            gap: 10px;
            margin-top: 15px;
        }

        .term-chip {
            background: #f8f9fa;
            padding: 10px 15px;
            border-radius: 20px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
            border: 2px solid transparent;
        }

        .term-chip:hover {
            background: #764ba2;
            color: white;
            transform: scale(1.05);
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🍷 Real Housewives SPO Correlator</h1>
            <p class="tagline">"Making SharePoint Understandable, One Reunion at a Time"</p>
        </div>

        <div class="search-box">
            <input type="text"
                   id="searchInput"
                   class="search-input"
                   placeholder="Enter an SPO term (e.g., permissions, versioning, workflows)..."
                   autocomplete="off">
            <button class="button" onclick="searchTerm()">🔍 Find Analogy</button>
            <button class="button button-secondary" onclick="randomTerm()">🎲 Random Term</button>
            <button class="button" onclick="showAllTerms()">📋 All Terms</button>
        </div>

        <div id="results" class="results"></div>
    </div>

    <script>
        const searchInput = document.getElementById('searchInput');
        const resultsDiv = document.getElementById('results');

        // Search on Enter key
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                searchTerm();
            }
        });

        async function searchTerm() {
            const term = searchInput.value.trim();
            if (!term) {
                showError('Please enter an SPO term to search');
                return;
            }

            try {
                const response = await fetch('/api/correlate', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ term: term })
                });

                const data = await response.json();

                if (data.correlation) {
                    displayCorrelation(data.correlation);
                } else {
                    showError(`No correlation found for "${term}". ${data.suggestions ? 'Try: ' + data.suggestions.join(', ') : ''}`);
                }
            } catch (error) {
                showError('Error fetching correlation: ' + error.message);
            }
        }

        async function randomTerm() {
            try {
                const response = await fetch('/api/random');
                const data = await response.json();
                searchInput.value = data.term;
                displayCorrelation(data.correlation);
            } catch (error) {
                showError('Error fetching random term: ' + error.message);
            }
        }

        async function showAllTerms() {
            try {
                const response = await fetch('/api/terms');
                const data = await response.json();

                let html = '<div class="spo-term">All Available Terms</div>';
                html += '<div class="terms-list">';

                data.terms.forEach(term => {
                    html += `<div class="term-chip" onclick="selectTerm('${term}')">${term}</div>`;
                });

                html += '</div>';

                resultsDiv.innerHTML = html;
                resultsDiv.classList.add('show');
            } catch (error) {
                showError('Error fetching terms: ' + error.message);
            }
        }

        function selectTerm(term) {
            searchInput.value = term;
            searchTerm();
        }

        function displayCorrelation(correlation) {
            let html = `
                <div class="spo-term">📊 ${correlation.spo_term.toUpperCase()}</div>
                <div class="analogy-title">🎬 ${correlation.housewives_analogy}</div>

                <div class="section">
                    <div class="section-title">📝 Explanation</div>
                    <div class="explanation">${correlation.explanation}</div>
                </div>

                <div class="section">
                    <div class="section-title">💎 Supporting Data Points</div>
                    <ul class="data-points">
            `;

            correlation.supporting_data.forEach(point => {
                html += `<li>${point}</li>`;
            });

            html += `
                    </ul>
                </div>

                <div class="section">
                    <div class="section-title">🔍 Example</div>
                    <div class="example">${correlation.example}</div>
                </div>
            `;

            resultsDiv.innerHTML = html;
            resultsDiv.classList.add('show');
        }

        function showError(message) {
            resultsDiv.innerHTML = `<div class="error">❌ ${message}</div>`;
            resultsDiv.classList.add('show');
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Main page"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/correlate', methods=['POST'])
def correlate():
    """API endpoint to get correlation for a term"""
    data = request.json
    term = data.get('term', '')

    correlation = correlator.get_correlation(term)

    if correlation:
        return jsonify({'correlation': correlation})
    else:
        # Provide suggestions
        from difflib import get_close_matches
        suggestions = get_close_matches(term.lower(), correlator.term_index, n=5, cutoff=0.3)
        return jsonify({
            'correlation': None,
            'suggestions': suggestions
        })

@app.route('/api/random')
def random_term():
    """API endpoint to get a random term"""
    import random
    term = random.choice(correlator.get_all_terms())
    correlation = correlator.get_correlation(term)
    return jsonify({
        'term': term,
        'correlation': correlation
    })

@app.route('/api/terms')
def all_terms():
    """API endpoint to get all available terms"""
    return jsonify({'terms': correlator.get_all_terms()})

if __name__ == '__main__':
    print("🍷 Real Housewives SPO Correlation Engine - Web Interface")
    print("=" * 80)
    print("Starting web server...")
    print("Open your browser to: http://localhost:5000")
    print("=" * 80)
    app.run(debug=True, host='0.0.0.0', port=5000)
