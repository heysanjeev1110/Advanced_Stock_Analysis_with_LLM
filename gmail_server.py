"""Gmail Server implementation for MCP"""
import os
import json
import logging
import base64
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from email.mime.text import MIMEText
from email.utils import parsedate_to_datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.modify'
]


class GmailService:
    """Gmail service for MCP server"""
    
    def __init__(self, creds_file_path: str, token_path: str):
        """
        Initialize Gmail service
        
        Args:
            creds_file_path: Path to OAuth credentials JSON file
            token_path: Path to store/retrieve OAuth token
        """
        self.creds_file_path = creds_file_path
        self.token_path = token_path
        self.service = None
        self._authenticate()
    
    def _authenticate(self):
        """Authenticate and build Gmail service"""
        creds = None
        
        # Check if token exists
        if os.path.exists(self.token_path):
            with open(self.token_path, 'r') as token:
                token_data = json.load(token)
                creds = Credentials.from_authorized_user_info(token_data)
        
        # If no valid credentials, request authorization
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.creds_file_path, SCOPES)
                creds = flow.run_local_server(port=0)
            
            # Save credentials
            with open(self.token_path, 'w') as token:
                token.write(creds.to_json())
        
        self.service = build('gmail', 'v1', credentials=creds)
        logger.info("Gmail service authenticated successfully")
    
    async def send_email(self, to: str, subject: str, message: str) -> Dict:
        """
        Send an email
        
        Args:
            to: Recipient email address
            subject: Email subject
            message: Email body content
            
        Returns:
            Dictionary with message_id
        """
        try:
            message_obj = MIMEText(message)
            message_obj['to'] = to
            message_obj['subject'] = subject
            
            raw_message = base64.urlsafe_b64encode(
                message_obj.as_bytes()).decode('utf-8')
            
            sent_message = self.service.users().messages().send(
                userId='me', body={'raw': raw_message}).execute()
            
            logger.info(f"Email sent successfully to {to}")
            return {'message_id': sent_message['id']}
        except HttpError as error:
            logger.error(f"Error sending email: {error}")
            raise
    
    async def get_unread_emails(self) -> List[Dict]:
        """Retrieve all unread emails"""
        try:
            results = self.service.users().messages().list(
                userId='me', q='is:unread').execute()
            
            messages = results.get('messages', [])
            emails = []
            
            for msg in messages:
                try:
                    msg_detail = self.service.users().messages().get(
                        userId='me', id=msg['id']).execute()
                    
                    headers = msg_detail['payload'].get('headers', [])
                    msg_date = None
                    msg_subject = ''
                    msg_from = ''
                    
                    for header in headers:
                        if header['name'] == 'Date':
                            msg_date = parsedate_to_datetime(header['value'])
                            # Ensure timezone-aware datetime
                            if msg_date and msg_date.tzinfo is None:
                                from datetime import timezone
                                msg_date = msg_date.replace(tzinfo=timezone.utc)
                        elif header['name'] == 'Subject':
                            msg_subject = header['value']
                        elif header['name'] == 'From':
                            msg_from = header['value']
                    
                    body = self._extract_body(msg_detail['payload'])
                    
                    emails.append({
                        'id': msg['id'],
                        'sender': msg_from,
                        'subject': msg_subject,
                        'date': msg_date.isoformat() if msg_date else None,
                        'body': body
                    })
                except Exception as e:
                    logger.error(f"Error processing email {msg['id']}: {e}")
                    continue
            
            logger.info(f"Retrieved {len(emails)} unread emails")
            return emails
            
        except HttpError as error:
            logger.error(f"Error retrieving unread emails: {error}")
            raise
    
    async def read_email(self, email_id: str) -> Dict:
        """Read the content of a specific email"""
        try:
            msg_detail = self.service.users().messages().get(
                userId='me', id=email_id).execute()
            
            headers = msg_detail['payload'].get('headers', [])
            msg_date = None
            msg_subject = ''
            msg_from = ''
            msg_to = ''
            
            for header in headers:
                if header['name'] == 'Date':
                    msg_date = parsedate_to_datetime(header['value'])
                    # Ensure timezone-aware datetime
                    if msg_date and msg_date.tzinfo is None:
                        from datetime import timezone
                        msg_date = msg_date.replace(tzinfo=timezone.utc)
                elif header['name'] == 'Subject':
                    msg_subject = header['value']
                elif header['name'] == 'From':
                    msg_from = header['value']
                elif header['name'] == 'To':
                    msg_to = header['value']
            
            body = self._extract_body(msg_detail['payload'])
            
            return {
                'id': email_id,
                'sender': msg_from,
                'recipient': msg_to,
                'subject': msg_subject,
                'date': msg_date.isoformat() if msg_date else None,
                'body': body
            }
        except HttpError as error:
            logger.error(f"Error reading email: {error}")
            raise
    
    async def trash_email(self, email_id: str) -> str:
        """Move an email to trash"""
        try:
            self.service.users().messages().trash(
                userId='me', id=email_id).execute()
            logger.info(f"Email {email_id} moved to trash")
            return f"Email {email_id} moved to trash successfully"
        except HttpError as error:
            logger.error(f"Error moving email to trash: {error}")
            raise
    
    async def open_email(self, email_id: str) -> str:
        """Open an email in the browser"""
        try:
            url = f"https://mail.google.com/mail/u/0/#inbox/{email_id}"
            logger.info(f"Email URL: {url}")
            return f"Email URL: {url}"
        except Exception as error:
            logger.error(f"Error generating email URL: {error}")
            raise
    
    def get_emails_from_sender(self, sender: str, minutes: int = 30) -> List[Dict]:
        """
        Get emails from a specific sender within the last N minutes
        
        Args:
            sender: Email address of sender
            minutes: Number of minutes to look back
            
        Returns:
            List of email dictionaries
        """
        try:
            # Calculate timestamp (using UTC to match email dates)
            from datetime import timezone
            time_threshold = datetime.now(timezone.utc) - timedelta(minutes=minutes)
            query = f'from:{sender}'
            
            # Search for messages
            results = self.service.users().messages().list(
                userId='me', q=query).execute()
            
            messages = results.get('messages', [])
            emails = []
            
            for msg in messages:
                try:
                    msg_detail = self.service.users().messages().get(
                        userId='me', id=msg['id']).execute()
                    
                    # Extract headers
                    headers = msg_detail['payload'].get('headers', [])
                    msg_date = None
                    msg_subject = ''
                    msg_from = ''
                    
                    for header in headers:
                        if header['name'] == 'Date':
                            msg_date = parsedate_to_datetime(header['value'])
                            # Ensure timezone-aware datetime
                            if msg_date and msg_date.tzinfo is None:
                                from datetime import timezone
                                msg_date = msg_date.replace(tzinfo=timezone.utc)
                        elif header['name'] == 'Subject':
                            msg_subject = header['value']
                        elif header['name'] == 'From':
                            msg_from = header['value']
                    
                    # Check if email is within time window
                    if msg_date and msg_date >= time_threshold:
                        # Get email body
                        body = self._extract_body(msg_detail['payload'])
                        
                        emails.append({
                            'id': msg['id'],
                            'sender': msg_from,
                            'subject': msg_subject,
                            'date': msg_date.isoformat(),
                            'body': body
                        })
                except Exception as e:
                    logger.error(f"Error processing email {msg['id']}: {e}")
                    continue
            
            logger.info(f"Found {len(emails)} emails from {sender} in last {minutes} minutes")
            return emails
            
        except HttpError as error:
            logger.error(f"Error fetching emails: {error}")
            raise
    
    def _extract_body(self, payload: Dict) -> str:
        """Extract email body from payload"""
        body = ""
        
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    data = part['body']['data']
                    body = base64.urlsafe_b64decode(data).decode('utf-8')
                    break
        else:
            if payload['mimeType'] == 'text/plain':
                data = payload['body']['data']
                body = base64.urlsafe_b64decode(data).decode('utf-8')
        
        return body

