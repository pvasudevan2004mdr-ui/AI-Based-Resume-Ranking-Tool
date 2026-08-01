# Quick Start Guide

## Installation Steps

### 1. Install Python Requirements
```bash
pip install -r requirements.txt
```

### 2. Setup Configuration
```bash
cp .env.example .env
# Edit .env with your settings
```

### 3. Gmail Setup
1. Go to https://console.cloud.google.com/
2. Create a project
3. Enable Gmail API
4. Create OAuth 2.0 Desktop credentials
5. Download JSON and save as `credentials.json` in project root

### 4. Database Setup
```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE resume_analyzer;
CREATE USER 'resume_user'@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON resume_analyzer.* TO 'resume_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

Update .env with database credentials:
```
DB_HOST=localhost
DB_USER=resume_user
DB_PASSWORD=password
DB_NAME=resume_analyzer
```

### 5. Configure Job Description
Edit `job_description.txt` with your job requirements

### 6. Run Resume Processing
```bash
python main.py
```

### 7. Start Web Interface
```bash
python -m web_interface.app
```

Open browser to: http://localhost:5000

## Default Configuration

- **Web Port**: 5000
- **Flask Host**: 0.0.0.0 (accessible from network)
- **Email Fetch Limit**: 10
- **Min Score Filter**: 0.3
- **Good Match Threshold**: 0.7

## File Locations

- Credentials: `credentials.json` (project root)
- Token: `token.pickle` (project root)
- Downloaded Resumes: `downloads/` folder
- Job Description: `job_description.txt` (project root)
- Config: `.env` file (project root)

## Scoring Explanation

Your resumes are scored 0-1 (0-100%) based on:

- **Excellent (0.8+)**: Highly qualified candidate
- **Good (0.6-0.8)**: Qualified, meets most requirements
- **Fair (0.4-0.6)**: Partially qualified
- **Poor (<0.4)**: Low qualification match

Score components:
- 40% Content Match (TF-IDF)
- 35% Skills Keywords
- 20% Experience Relevance
- 5% Education

## Troubleshooting

**Gmail won't connect:**
- Check credentials.json is valid
- Verify Gmail API is enabled
- Check internet connection

**Database errors:**
- Ensure MySQL is running
- Verify DB credentials
- Check database exists

**Resumes not detected:**
- File must be PDF or DOCX
- Must contain resume keywords
- Check file is not corrupted

**Low scores:**
- Check job description is clear
- Verify resumes contain required keywords
- Review score distribution in dashboard

## API Examples

### Get All Resumes
```bash
curl http://localhost:5000/api/resumes
```

### Filter by Score
```bash
curl http://localhost:5000/api/resumes?min_score=0.7
```

### Get Stats
```bash
curl http://localhost:5000/api/stats
```

### Export CSV
```bash
curl http://localhost:5000/api/resumes/export/csv > resumes.csv
```

### Export JSON
```bash
curl http://localhost:5000/api/resumes/export/json > resumes.json
```

## Next Steps

1. Review README.md for complete documentation
2. Configure your job description
3. Setup Gmail API credentials
4. Run main.py to process resumes
5. Access web interface to review results

Enjoy your AI-powered resume screening system!
