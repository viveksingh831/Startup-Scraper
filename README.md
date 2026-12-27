Startup Scraper

A Python-based web scraping project that collects information about 50 startups from the Listed Startups public directory.

Features

- Checks the website's robots.txt before fetching data.
- Uses the public API to retrieve company listings.
- Handles cursor-based pagination.
- Collects 50 startup records.
- Extracts startup name, website, and sector.
- Saves collected data into a CSV file.

Technologies Used

- Python 3
- Requests
- CSV
- urllib.robotparser
- REST API

Project Structure

Startup-Scraper/
│
├── scraper.py
├── startups.csv
├── README.md
└── venv/

Installation

1. Clone or download this project.
2. Open the project folder in the terminal.
3. Create and activate a virtual environment:

python3 -m venv venv
source venv/bin/activate

4. Install the required library:

pip install requests

How to Run

Run the following command:

python3 scraper.py

The script checks robots.txt, fetches startup data through the API, handles pagination, and saves the results in "startups.csv".

Sample Output

permission: True
Robots.txt: API path is allowed
Permission Check Completed
Scraper Project Started
Total startups collected: 50
CSV file saved successfully!

CSV Data Format

The generated CSV file contains three columns:

Name| Website| Sector
&AI| https://www.tryandai.com/| B2B, Legal, SaaS
&Truth| https://andtruth.com/| AI, Developer Tools, Security
/dev/fast| https://dev.fast/| B2B, Developer Tools

Data Source

Listed Startups: https://listedstartups.com/

The project uses the website's public API and checks its robots.txt before making requests. Website terms and applicable data-use conditions should also be respected.

Author

Created as a Python learning and portfolio project.