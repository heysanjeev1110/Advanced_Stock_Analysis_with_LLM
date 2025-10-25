"""
Act Module: Executes actions based on decisions
Handles email sending and other output actions using Gmail MCP
"""
import asyncio
from typing import Dict, List, Optional
import logging
from models import FinalSummary, EmailContent
import yaml
import os
from dotenv import load_dotenv
from gmail_server import GmailService

# Load environment variables
load_dotenv()

# Load configuration
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Setup logging
logging.basicConfig(
    level=getattr(logging, config['logging']['level']),
    format=config['logging']['format']
)
logger = logging.getLogger(__name__)


class ActModule:
    """Module responsible for executing actions based on analysis"""
    
    def __init__(self):
        self.email_config = config['email']
        self.recipient = self.email_config['recipient']
        self.subject = self.email_config['subject']
        
        # Get Gmail OAuth credentials from environment/config
        self.creds_file_path = os.getenv('GMAIL_CREDS_FILE', 'credentials.json')
        self.token_path = os.getenv('GMAIL_TOKEN_PATH', 'token.json')
        
        # Initialize Gmail service
        try:
            self.gmail_service = GmailService(self.creds_file_path, self.token_path)
            logger.info("ActModule initialized with Gmail MCP")
        except Exception as e:
            logger.error(f"Failed to initialize Gmail service: {str(e)}")
            self.gmail_service = None
            logger.warning("Email functionality will be disabled")
    
    def send_email(self, content: EmailContent) -> bool:
        """
        Send email with analysis summary using Gmail MCP
        
        Args:
            content: EmailContent object with email details
            
        Returns:
            True if email sent successfully, False otherwise
        """
        try:
            logger.info(f"[ACT] Sending email to {content.recipient}")
            
            if not self.gmail_service:
                logger.error("Gmail service not initialized")
                return False
            
            # Convert HTML to plain text if needed (Gmail service uses plain text)
            plain_text_body = self._html_to_text(content.body)
            
            # Send email using Gmail service
            result = asyncio.run(
                self.gmail_service.send_email(
                    to=content.recipient,
                    subject=content.subject,
                    message=plain_text_body
                )
            )
            
            logger.info(f"✅ Email sent successfully to {content.recipient}. Message ID: {result.get('message_id')}")
            return True
            
        except Exception as e:
            logger.error(f"⚠️ Error sending email: {str(e)}")
            return False
    
    def format_email_body(self, summaries: List[FinalSummary]) -> str:
        """
        Format email body with analysis summaries
        
        Args:
            summaries: List of FinalSummary objects
            
        Returns:
            HTML formatted email body
        """
        html_body = """
        <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; }
                h1 { color: #333; }
                h2 { color: #555; border-bottom: 2px solid #ddd; padding-bottom: 5px; }
                .summary { background-color: #f5f5f5; padding: 15px; margin: 10px 0; border-radius: 5px; }
                .signal-bullish { color: #28a745; font-weight: bold; }
                .signal-bearish { color: #dc3545; font-weight: bold; }
                .signal-neutral { color: #ffc107; font-weight: bold; }
                .result-item { margin: 5px 0; padding: 5px; background-color: white; }
                table { border-collapse: collapse; width: 100%; margin: 10px 0; }
                th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
                th { background-color: #4CAF50; color: white; }
            </style>
        </head>
        <body>
            <h1>Stock Technical Analysis Summary</h1>
            <p>Analysis Date: """ + summaries[0].date if summaries else "" + """</p>
            <p>This email contains a comprehensive technical analysis of the requested stocks.</p>
        """
        
        for summary in summaries:
            html_body += f"""
            <div class="summary">
                <h2>{summary.stock}</h2>
                <p><strong>Overall Signal:</strong> <span class="signal-{summary.overall_signal.lower()}">{summary.overall_signal}</span></p>
                <p><strong>Results Summary:</strong></p>
                <ul>
                    <li>Bullish Signals: {summary.bullish_count}</li>
                    <li>Bearish Signals: {summary.bearish_count}</li>
                    <li>Neutral Signals: {summary.neutral_count}</li>
                </ul>
                
                <h3>Detailed Analysis Results</h3>
                <table>
                    <tr>
                        <th>Analysis Type</th>
                        <th>Conclusion</th>
                        <th>Confidence</th>
                    </tr>
            """
            
            for result in summary.results:
                signal_class = "signal-neutral"
                if "BULLISH" in result.conclusion or "POSITIVE" in result.conclusion:
                    signal_class = "signal-bullish"
                elif "BEARISH" in result.conclusion or "NEGATIVE" in result.conclusion:
                    signal_class = "signal-bearish"
                
                html_body += f"""
                    <tr>
                        <td>{result.analysis_type}</td>
                        <td class="{signal_class}">{result.conclusion}</td>
                        <td>{result.confidence}</td>
                    </tr>
                """
            
            html_body += """
                </table>
                
                <h3>Reasoning</h3>
                <p>""" + summary.reasoning + """</p>
                
                <h3>Recommendation</h3>
                <p>""" + summary.recommendation + """</p>
                
                <h3>Risk Factors</h3>
                <p>""" + summary.risk_factors + """</p>
            </div>
            """
        
        html_body += """
            <hr>
            <p><em>This analysis is for informational purposes only and should not be considered as financial advice.</em></p>
        </body>
        </html>
        """
        
        return html_body
    
    def send_analysis_email(self, summaries: List[FinalSummary]) -> bool:
        """
        Send consolidated analysis email
        
        Args:
            summaries: List of FinalSummary objects
            
        Returns:
            True if email sent successfully, False otherwise
        """
        try:
            logger.info(f"[ACT] Preparing analysis email for {len(summaries)} stocks")
            
            # Format email body
            email_body = self.format_email_body(summaries)
            
            # Create email content
            email_content = EmailContent(
                subject=self.subject,
                body=email_body,
                recipient=self.recipient
            )
            
            # Send email
            success = self.send_email(email_content)
            
            if success:
                logger.info("✅ Analysis email sent successfully")
            else:
                logger.error("❌ Failed to send analysis email")
            
            return success
            
        except Exception as e:
            logger.error(f"⚠️ Error in send_analysis_email: {str(e)}")
            return False
    
    def save_summary_to_file(self, summaries: List[FinalSummary], filename: str = "analysis_summary.html") -> bool:
        """
        Save analysis summary to HTML file
        
        Args:
            summaries: List of FinalSummary objects
            filename: Output filename
            
        Returns:
            True if saved successfully, False otherwise
        """
        try:
            logger.info(f"[ACT] Saving summary to {filename}")
            
            html_body = self.format_email_body(summaries)
            
            with open(filename, 'w') as f:
                f.write(html_body)
            
            logger.info(f"✅ Summary saved to {filename}")
            return True
            
        except Exception as e:
            logger.error(f"⚠️ Error saving summary: {str(e)}")
            return False
    
    def _html_to_text(self, html_content: str) -> str:
        """
        Convert HTML content to plain text
        
        Args:
            html_content: HTML formatted content
            
        Returns:
            Plain text content
        """
        import re
        
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', html_content)
        
        # Clean up whitespace
        text = re.sub(r'\n\s*\n', '\n\n', text)
        
        # Decode HTML entities
        text = text.replace('&nbsp;', ' ')
        text = text.replace('&lt;', '<')
        text = text.replace('&gt;', '>')
        text = text.replace('&amp;', '&')
        
        return text.strip()
    
    def display_summary(self, summary: FinalSummary) -> None:
        """
        Display analysis summary in console
        
        Args:
            summary: FinalSummary object
        """
        print(f"\n{'='*60}")
        print(f"FINAL ANALYSIS SUMMARY")
        print(f"{'='*60}")
        print(f"\nStock: {summary.stock}")
        print(f"Date: {summary.date}")
        print(f"\nOverall Signal: {summary.overall_signal}")
        print(f"\nResults:")
        print(f"  ✅ Bullish: {summary.bullish_count}")
        print(f"  ❌ Bearish: {summary.bearish_count}")
        print(f"  ⚠️  Neutral: {summary.neutral_count}")
        
        print(f"\nDetailed Results:")
        for result in summary.results:
            print(f"  - {result.analysis_type}: {result.conclusion} ({result.confidence})")
        
        print(f"\nReasoning:")
        print(f"  {summary.reasoning}")
        
        print(f"\nRecommendation:")
        print(f"  {summary.recommendation}")
        
        print(f"\nRisk Factors:")
        print(f"  {summary.risk_factors}")
        print(f"\n{'='*60}\n")


if __name__ == "__main__":
    # Test the module
    act = ActModule()
    print("\n✅ ActModule initialized successfully")
    print(f"Email configuration loaded")
    print(f"Recipient: {act.recipient}")
    print(f"Gmail Service: {'✅ Initialized' if act.gmail_service else '❌ Not available'}")

