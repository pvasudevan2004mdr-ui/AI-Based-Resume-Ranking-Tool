# Resume Analyzer - AI-Powered Resume Screening System

A comprehensive Python-based system that automatically fetches resumes from Gmail, extracts candidate information, scores them against job requirements, and provides a web interface for review and management.

## Features

- **Gmail Integration**: OAuth-based secure connection to Gmail inbox
- **Automatic Resume Detection**: Identifies PDF and DOCX attachments with resume-specific keywords
- **Text Extraction**: Extracts text from PDF and Word documents using advanced parsing libraries
- **NLP-Based Information Extraction**:
  - Candidate name, email, phone number
  - Skills and technical expertise
  - Education and certifications
  - Work experience
- **ML-Powered Scoring**:
  - TF-IDF (Term Frequency-Inverse Document Frequency) analysis
  - Cosine similarity matching
  - Keyword matching against job requirements
  - Experience and education relevance scoring
- **Database Management**: Stores all resume details and scores with MySQL/MariaDB
- **Web Interface**:
  - Dashboard with statistics and score distribution
  - Searchable resume database
  - Detailed resume profiles with score breakdown
  - Export to CSV and JSON formats
  - Original file download capability

## Project Structure

```
resume_analyzer/
├── config/
│   └── settings.py                 # Configuration management
├── gmail_handler/
│   ├── oauth_handler.py           # Gmail OAuth authentication
│   └── email_fetcher.py           # Email and attachment handling
├── resume_parser/
│   ├── file_extractor.py          # PDF/DOCX text extraction
│   └── resume_processor.py        # Information extraction and parsing
├── scoring_engine/
│   └── scorer.py                  # ML-based resume scoring
├── database/
│   └── db_manager.py              # Database operations
├── web_interface/
│   ├── app.py                     # Flask web application
│   ├── templates/
│   │   ├── index.html             # Dashboard
│   │   ├── resumes.html           # Resume listing
│   │   └── detail.html            # Resume details
│   └── static/
│       ├── css/style.css          # Styling
│       └── js/main.js             # Client-side logic
├── downloads/                      # Downloaded resume files
├── main.py                        # Main entry point
├── requirements.txt               # Python dependencies
└── .env.example                   # Environment variables template
```

## Installation

### 1. Clone or Setup Repository
```bash
cd resume_analyzer
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup Environment Variables
```bash
# Copy example file
cp .env.example .env

# Edit .env with your configuration
# Required:
# - GMAIL_CLIENT_ID
# - GMAIL_CLIENT_SECRET
# - Database credentials (DB_HOST, DB_USER, DB_PASSWORD, DB_NAME)
```

### 4. Gmail API Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable the Gmail API
4. Create OAuth 2.0 credentials (Desktop application)
5. Download the credentials JSON file
6. Rename to `credentials.json` and place in project root

### 5. Database Setup
```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE resume_analyzer;
EXIT;
```

### 6. Job Description File
Create a `job_description.txt` file in the project root with your job requirements:
```
Senior Software Engineer

Requirements:
- 5+ years of Python experience
- Machine learning and NLP knowledge
- Database design and optimization
- REST API development
- Docker and Kubernetes
- Cloud services (AWS/Azure/GCP)
```

## Usage

### Run Resume Processing
```bash
python main.py
```

This will:
1. Connect to Gmail via OAuth
2. Download new resume attachments
3. Extract and process resume information
4. Score against job description
5. Store in database

### Start Web Interface
```bash
python -m web_interface.app
```

Then open browser to: `http://localhost:5000`

## Features Explained

### Resume Scoring Algorithm

The system uses a weighted multi-factor scoring approach:

1. **TF-IDF Similarity (40%)**: Compares term frequencies between resume and job description
2. **Keyword Matching (35%)**: Matches identified skills with job requirements
3. **Experience Relevance (20%)**: Analyzes work history alignment with role
4. **Education Score (5%)**: Credits for relevant degrees and certifications

Final score = 0.40×TF-IDF + 0.35×Keywords + 0.20×Experience + 0.05×Education

### Supported File Formats
- PDF (.pdf)
- Microsoft Word (.docx, .doc)

### Database Schema
- **resumes** table: Stores all resume information and scores
- Indexed on: email, overall_score, created_at
- Full-text raw resume storage for future reference

### API Endpoints

#### Get All Resumes
```
GET /api/resumes
GET /api/resumes?min_score=0.7
```

#### Get Resume Details
```
GET /api/resumes/<id>
```

#### Delete Resume
```
DELETE /api/resumes/<id>
```

#### Export Functions
```
GET /api/resumes/export/csv
GET /api/resumes/export/json
GET /api/download/<id>
```

#### Statistics
```
GET /api/stats
```

## Configuration Options

Key settings in `.env`:

- `GMAIL_CLIENT_ID`: OAuth client ID
- `GMAIL_CLIENT_SECRET`: OAuth client secret
- `DB_HOST`: Database host
- `DB_USER`: Database username
- `DB_PASSWORD`: Database password
- `DB_NAME`: Database name
- `JOB_DESCRIPTION_PATH`: Path to job description file
- `FLASK_PORT`: Web interface port (default: 5000)
- `FLASK_DEBUG`: Debug mode (default: False)

## Requirements

### Python 3.8+

### Key Libraries
- **google-auth-oauthlib**: Gmail OAuth authentication
- **google-api-python-client**: Gmail API client
- **PyPDF2**: PDF text extraction
- **python-docx**: Word document parsing
- **scikit-learn**: TF-IDF and similarity scoring
- **nltk**: Natural language processing
- **Flask**: Web framework
- **SQLAlchemy**: ORM for database
- **mysql-connector-python**: MySQL driver

## Performance Considerations

- Email fetching is limited to 10 messages by default (configurable)
- Resume processing is sequential
- Database queries are optimized with indexes
- Web interface uses pagination for large datasets

## Troubleshooting

### Gmail Connection Issues
1. Check credentials.json exists and is valid
2. Verify Gmail API is enabled
3. Check network connectivity

### Database Connection Errors
1. Verify MySQL is running
2. Check credentials in .env
3. Ensure database exists

### Resume Not Detected
1. Verify file is valid PDF/DOCX
2. Check file contains resume keywords
3. Review RESUME_KEYWORDS in settings.py

### Low Scores
1. Review job description clarity
2. Check resume contains relevant keywords
3. Adjust weight configuration in scorer.py

## Future Enhancements

- Real-time email monitoring with webhooks
- Advanced NLP for semantic skill extraction
- Resume parsing with cloud vision APIs
- Batch import from folder/cloud storage
- Integration with ATS systems
- Advanced filtering and search
- Email notifications for matches
- Customizable scoring weights
- Resume deduplication
- Salary prediction

## License

MIT License - See LICENSE file for details

## Support

For issues or suggestions, please refer to the documentation or contact the development team.

---

**Note**: This system requires Gmail API access and a database server. Ensure proper security practices are followed when handling candidate data.
