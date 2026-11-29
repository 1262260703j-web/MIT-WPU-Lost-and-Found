# MIT-WPU Lost & Found Management System

A beginner-friendly Python and Flask web application for reporting lost and found items on campus and identifying possible matches.

## Features

- Submit Lost item reports
- Submit Found item reports
- Search reports by item name, category, colour, location, and description
- Filter reports by Lost, Found, or Returned status
- Suggest possible matches using a simple rule-based score
- Mark an item as returned
- Store reports locally in `items.json`

## Technology Stack

- **Python** – backend application logic
- **Flask** – Python web framework and local development server
- **HTML5** – page structure and forms
- **CSS3** – styling and layout
- **JSON** – local file-based data storage

This project does not use a relational database, machine learning, or AI. Matching is rule-based.

## Requirements

- Python 3.9 or newer
- pip

## Run on Windows

Open Command Prompt in this project folder and run:

```bat
py -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Run on macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Project Structure

```text
MIT-WPU-Lost-and-Found/
├── app.py
├── items.json
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── index.html
│   └── report.html
└── static/
    └── style.css
```

## How matching works

When a report is submitted, the application compares it with open reports of the opposite type (Lost versus Found):

- Same category: +2 points
- Same colour: +1 point
- Same location: +1 point
- Each shared word longer than 3 characters in the item name/description: +1 point

A score of 3 or more is treated as a possible match. This is a basic heuristic and can produce false matches or miss real matches.

## Data and limitations

- Reports are stored in the local `items.json` file.
- The included `items.json` starts empty.
- This is a classroom prototype intended for local demonstration.
- It does not include user accounts, role-based access, a production database, or secure contact-information handling.
- Do not upload real personal contact details or sensitive data to a public repository.

## License

No license has been specified. Add a license file if you intend to permit reuse or redistribution.
