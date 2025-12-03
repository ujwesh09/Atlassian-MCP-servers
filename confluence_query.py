"""
Confluence API Query Script
Query Atlassian Confluence pages using Python
"""

import requests
import base64
import json
from typing import Dict, Any, Optional
import urllib3
import html2text
from bs4 import BeautifulSoup
import re

# Disable SSL warnings for corporate environments with self-signed certificates
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class ConfluenceClient:
    """Client for interacting with Atlassian Confluence API"""
    
    def __init__(self, base_url: str, email: str, api_token: str):
        """
        Initialize Confluence client
        
        Args:
            base_url: Atlassian instance URL (e.g., https://yourcompany.atlassian.net)
            email: Your Atlassian account email
            api_token: Your Atlassian API token
        """
        self.base_url = base_url.rstrip('/')
        self.email = email
        self.api_token = api_token
        
        # Create basic auth header
        auth_string = f"{email}:{api_token}"
        auth_bytes = auth_string.encode('ascii')
        base64_bytes = base64.b64encode(auth_bytes)
        base64_string = base64_bytes.decode('ascii')
        
        self.headers = {
            'Authorization': f'Basic {base64_string}',
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        
        # Initialize HTML to Markdown converter
        self.html_converter = html2text.HTML2Text()
        self.html_converter.ignore_links = False
        self.html_converter.ignore_images = False
        self.html_converter.body_width = 0  # Don't wrap text
    
    def get_page_by_id(self, page_id: str, expand: Optional[str] = None) -> Dict[str, Any]:
        """
        Get a Confluence page by its ID
        
        Args:
            page_id: The page ID
            expand: Comma-separated list of properties to expand (e.g., 'body.storage,version,space')
        
        Returns:
            Dictionary containing page data
        """
        url = f"{self.base_url}/wiki/api/v2/pages/{page_id}"
        
        params = {}
        if expand:
            params['body-format'] = 'storage'
        
        response = requests.get(url, headers=self.headers, params=params, verify=False)
        response.raise_for_status()
        
        return response.json()
    
    def get_page_content(self, page_id: str, format: str = 'html') -> Dict[str, Any]:
        """
        Get the full content of a Confluence page including body
        
        Args:
            page_id: The page ID
            format: Output format - 'html', 'markdown', or 'both' (default: 'html')
        
        Returns:
            Dictionary with page title, content, and metadata
        """
        url = f"{self.base_url}/wiki/api/v2/pages/{page_id}?body-format=storage"
        
        response = requests.get(url, headers=self.headers, verify=False)
        response.raise_for_status()
        
        data = response.json()
        html_content = data.get('body', {}).get('storage', {}).get('value', '')
        
        result = {
            'id': data.get('id'),
            'title': data.get('title'),
            'status': data.get('status'),
            'space_id': data.get('spaceId'),
            'created_at': data.get('createdAt'),
            'version': data.get('version', {}).get('number'),
            'web_ui': f"{self.base_url}/wiki{data.get('_links', {}).get('webui', '')}"
        }
        
        if format == 'markdown':
            result['content'] = self.html_to_markdown(html_content)
            result['format'] = 'markdown'
        elif format == 'both':
            result['html_content'] = html_content
            result['markdown_content'] = self.html_to_markdown(html_content)
            result['content'] = result['markdown_content']
            result['format'] = 'both'
        else:
            result['content'] = html_content
            result['format'] = 'html'
        
        return result
    
    def search_pages(self, cql: str, limit: int = 25) -> Dict[str, Any]:
        """
        Search for pages using CQL (Confluence Query Language)
        
        Args:
            cql: CQL query string (e.g., 'space=MYSPACE AND title~"keyword"')
            limit: Maximum number of results
        
        Returns:
            Dictionary containing search results
        """
        url = f"{self.base_url}/wiki/rest/api/content/search"
        
        params = {
            'cql': cql,
            'limit': limit
        }
        
        response = requests.get(url, headers=self.headers, params=params, verify=False)
        response.raise_for_status()
        
        return response.json()
    
    def get_space_pages(self, space_key: str, limit: int = 25) -> Dict[str, Any]:
        """
        Get all pages in a space
        
        Args:
            space_key: The space key
            limit: Maximum number of results
        
        Returns:
            Dictionary containing pages
        """
        cql = f'space={space_key} AND type=page'
        return self.search_pages(cql, limit)
    
    def html_to_markdown(self, html_content: str) -> str:
        """
        Convert Confluence HTML storage format to Markdown
        
        Args:
            html_content: HTML content from Confluence
        
        Returns:
            Markdown formatted string
        """
        # Pre-process Confluence-specific HTML elements
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Handle Confluence image attachments
        for img in soup.find_all('ac:image'):
            attachment = img.find('ri:attachment')
            if attachment and attachment.get('ri:filename'):
                filename = attachment.get('ri:filename')
                img.replace_with(soup.new_string(f'![{filename}]({filename})'))
        
        # Handle Confluence macros (code blocks, info panels, etc.)
        for macro in soup.find_all('ac:structured-macro'):
            macro_name = macro.get('ac:name', '')
            if macro_name == 'code':
                # Extract code content
                plain_text = macro.find('ac:plain-text-body')
                if plain_text:
                    code_content = plain_text.get_text()
                    language = ''
                    for param in macro.find_all('ac:parameter'):
                        if param.get('ac:name') == 'language':
                            language = param.get_text()
                    macro.replace_with(soup.new_string(f'```{language}\n{code_content}\n```'))
        
        # Convert to markdown
        clean_html = str(soup)
        markdown = self.html_converter.handle(clean_html)
        
        # Clean up extra whitespace
        markdown = re.sub(r'\n{3,}', '\n\n', markdown)
        
        return markdown.strip()
    
    def save_page_as_markdown(self, page_id: str, output_file: str) -> None:
        """
        Save a Confluence page as a Markdown file
        
        Args:
            page_id: The page ID
            output_file: Output file path
        """
        page_data = self.get_page_content(page_id, format='markdown')
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"# {page_data['title']}\n\n")
            f.write(f"**Page ID:** {page_data['id']}\n")
            f.write(f"**Status:** {page_data['status']}\n")
            f.write(f"**Version:** {page_data['version']}\n")
            f.write(f"**Created:** {page_data['created_at']}\n")
            f.write(f"**URL:** {page_data['web_ui']}\n\n")
            f.write("---\n\n")
            f.write(page_data['content'])
        
        print(f"✅ Saved page to: {output_file}")
    
    def print_page_summary(self, page_data: Dict[str, Any]) -> None:
        """Print a formatted summary of page data"""
        print("\n" + "="*80)
        print(f"TITLE: {page_data['title']}")
        print("="*80)
        print(f"Page ID: {page_data['id']}")
        print(f"Status: {page_data['status']}")
        print(f"Version: {page_data['version']}")
        print(f"Created: {page_data['created_at']}")
        print(f"URL: {page_data['web_ui']}")
        print("\n" + "-"*80)
        print("CONTENT PREVIEW:")
        print("-"*80)
        
        # Print first 500 characters of content
        content = page_data['content']
        if len(content) > 500:
            print(content[:500] + "...")
        else:
            print(content)
        
        print("\n" + "="*80 + "\n")


def main():
    """Main function demonstrating Confluence API usage"""
    
    import os
    
    # Configuration - Load from environment variables
    BASE_URL = os.getenv('ATLASSIAN_URL', 'https://your-instance.atlassian.net')
    EMAIL = os.getenv('ATLASSIAN_EMAIL', 'your-email@example.com')
    API_TOKEN = os.getenv('ATLASSIAN_API_TOKEN', '')
    
    if not API_TOKEN:
        print("❌ Error: ATLASSIAN_API_TOKEN environment variable is not set")
        print("Please set the following environment variables:")
        print("  - ATLASSIAN_URL: Your Atlassian instance URL")
        print("  - ATLASSIAN_EMAIL: Your Atlassian email")
        print("  - ATLASSIAN_API_TOKEN: Your Atlassian API token")
        return
    
    # Create client
    client = ConfluenceClient(BASE_URL, EMAIL, API_TOKEN)
    
    # Example 1: Get specific page in Markdown format
    print("\n🔍 Fetching Confluence page in Markdown format...")
    page_id = "104628531"  # "Drawbacks and Inconsistencies of Github Copilot"
    
    try:
        # Get page in Markdown format
        page_data = client.get_page_content(page_id, format='markdown')
        
        print("\n" + "="*80)
        print(f"TITLE: {page_data['title']}")
        print("="*80)
        print(f"Page ID: {page_data['id']}")
        print(f"Status: {page_data['status']}")
        print(f"Version: {page_data['version']}")
        print(f"Format: {page_data['format']}")
        print(f"URL: {page_data['web_ui']}")
        print("\n" + "-"*80)
        print("MARKDOWN CONTENT PREVIEW (first 800 chars):")
        print("-"*80)
        content = page_data['content']
        if len(content) > 800:
            print(content[:800] + "...")
        else:
            print(content)
        print("\n" + "="*80 + "\n")
        
        # Save to file
        output_file = f"confluence_page_{page_id}.md"
        client.save_page_as_markdown(page_id, output_file)
        
        # Example 2: Search for pages
        print("\n🔍 Searching for pages with 'Copilot' in title...")
        search_results = client.search_pages('title~"Copilot"', limit=5)
        
        print(f"\nFound {search_results.get('totalSize', 0)} results:")
        for result in search_results.get('results', []):
            print(f"  - [{result.get('id')}] {result.get('title')}")
            print(f"    {BASE_URL}/wiki{result.get('_links', {}).get('webui', '')}")
        
    except requests.exceptions.HTTPError as e:
        print(f"\n❌ Error: {e}")
        print(f"Status Code: {e.response.status_code}")
        if e.response.text:
            print(f"Response: {e.response.text}")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()
