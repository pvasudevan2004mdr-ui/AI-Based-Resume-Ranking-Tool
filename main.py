"""
Resume Analyzer - Main entry point
AI-powered resume screening and scoring system
"""

import os
import sys
from pathlib import Path

try:
    from config.settings import (
        DOWNLOAD_FOLDER, FLASK_PORT, FLASK_HOST, JOB_DESCRIPTION_PATH
    )
    from gmail_handler.oauth_handler import GmailOAuthHandler
    from gmail_handler.email_fetcher import EmailFetcher
    from resume_parser.file_extractor import FileExtractor
    from resume_parser.resume_processor import ResumeProcessor
    from scoring_engine.scorer import ResumeScorerEngine
    from database.db_manager import DatabaseManager
except ImportError:
    project_root = Path(__file__).resolve().parent
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    from config.settings import (
        DOWNLOAD_FOLDER, FLASK_PORT, FLASK_HOST, JOB_DESCRIPTION_PATH
    )
    from gmail_handler.oauth_handler import GmailOAuthHandler
    from gmail_handler.email_fetcher import EmailFetcher
    from resume_parser.file_extractor import FileExtractor
    from resume_parser.resume_processor import ResumeProcessor
    from scoring_engine.scorer import ResumeScorerEngine
    from database.db_manager import DatabaseManager

def load_job_description(file_path):
    """Load job description from file or database"""
    try:
        # First check if there's an active job description in database
        db = DatabaseManager()
        active_job = db.get_active_job_description()
        
        if active_job:
            print("✓ Using job description from database")
            return active_job.description
        
        # Fallback to file
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            print(f"Warning: Job description file not found at {file_path}")
            return "Senior Software Engineer with Python, JavaScript, and cloud experience"
    except Exception as e:
        print(f"Error loading job description: {e}")
        return ""

def process_resume_file(file_path, job_description):
    """
    Process a single resume file
    
    Args:
        file_path (str): Path to resume file
        job_description (str): Job description text
        
    Returns:
        tuple: (resume_data, scores) or (None, None) if not a valid resume
    """
    # Extract text from file
    text = FileExtractor.extract_text(file_path)
    
    if not text:
        print(f"Failed to extract text from {file_path}")
        return None, None
    
    # Check if it's a resume
    if not FileExtractor.is_resume(text):
        print(f"File does not appear to be a resume: {Path(file_path).name}")
        return None, None
    
    # Process resume text
    processor = ResumeProcessor()
    resume_data = processor.process_resume(text)
    
    # Score the resume
    scorer = ResumeScorerEngine()
    overall_score, scores = scorer.score_resume(resume_data, job_description)
    
    return resume_data, scores

def process_email_attachments(email_fetcher, message, job_description, db_manager):
    """
    Process attachments from an email
    
    Args:
        email_fetcher (EmailFetcher): Email fetcher instance
        message (dict): Email message object
        job_description (str): Job description text
        db_manager (DatabaseManager): Database manager instance
    """
    # Get email metadata
    metadata = email_fetcher.get_email_metadata(message)
    source_email = metadata.get('from', 'Unknown')
    
    print(f"\nProcessing email from {source_email}")
    print(f"Subject: {metadata.get('subject', 'Unknown')}")
    
    # Download attachments
    downloaded_files = email_fetcher.download_attachments(message)
    
    if not downloaded_files:
        print("No supported attachments found in this email")
        return
    
    # Process each attachment
    for file_path in downloaded_files:
        print(f"\nProcessing: {Path(file_path).name}")
        
        resume_data, scores = process_resume_file(file_path, job_description)
        
        if resume_data and scores:
            # Save to database
            db_manager.save_resume(
                resume_data,
                file_path,
                source_email,
                scores
            )
            
            # Print results
            print(f"✓ Resume processed successfully")
            print(f"  Name: {resume_data['name']}")
            print(f"  Email: {resume_data['email']}")
            print(f"  Overall Score: {scores['overall_score']:.3f} ({scores['overall_score']*100:.1f}%)")
            print(f"  Keywords Match: {scores['keyword_match_score']:.3f}")
            print(f"  Experience Match: {scores['experience_score']:.3f}")
        else:
            print(f"✗ Failed to process resume or not a valid resume")

def main():
    """Main entry point"""
    # Prevent Windows cp1252 console crashes when printing unicode symbols.
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

    print("=" * 60)
    print("Resume Analyzer - AI-Powered Resume Screening System")
    print("=" * 60)
    
    # Initialize database
    print("\n[1/3] Initializing database...")
    db_manager = DatabaseManager()
    db_manager.create_tables()
    print("✓ Database initialized")
    
    # Load job description
    print("\n[2/3] Loading job description...")
    job_description = load_job_description(JOB_DESCRIPTION_PATH)
    if job_description:
        print(f"✓ Job description loaded ({len(job_description)} characters)")
    else:
        print("! Using default job description")
    
    # Initialize Gmail OAuth
    print("\n[3/3] Setting up Gmail connection...")
    try:
        oauth_handler = GmailOAuthHandler()
        credentials = oauth_handler.get_authenticated_service()
        email_fetcher = EmailFetcher(credentials)
        print("✓ Gmail connection established")
    except Exception as e:
        print(f"✗ Error connecting to Gmail: {e}")
        print("\nMake sure you have:")
        print("  1. credentials.json in the project root")
        print("  2. Gmail API enabled in your Google Cloud project")
        return
    
    # Fetch and process emails
    print("\n" + "=" * 60)
    print("Fetching emails with attachments...")
    print("=" * 60)
    
    try:
        messages = email_fetcher.fetch_emails_with_attachments(max_results=10)
        
        if not messages:
            print("No emails with attachments found")
            return
        
        print(f"Found {len(messages)} email(s) with attachments\n")
        
        for message in messages:
            process_email_attachments(
                email_fetcher,
                message,
                job_description,
                db_manager
            )
        
        # Print summary
        print("\n" + "=" * 60)
        print("Processing Complete")
        print("=" * 60)
        
        resumes = db_manager.get_all_resumes()
        print(f"\nTotal resumes in database: {len(resumes)}")
        
        if resumes:
            avg_score = sum(r.overall_score for r in resumes) / len(resumes)
            print(f"Average score: {avg_score:.3f} ({avg_score*100:.1f}%)")
        
        print("\n✓ Resume processing completed!")
        print(f"✓ Start the web interface with: python -m web_interface.app")
    
    except Exception as e:
        print(f"Error during processing: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
