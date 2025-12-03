"""
Confluence Search Demo
Demonstrates various ways to search Confluence using the API
"""

import os
from confluence_query import ConfluenceClient
from typing import List, Dict, Any


def print_search_results(title: str, results: List[Dict[str, Any]], base_url: str):
    """Pretty print search results"""
    print("\n" + "="*80)
    print(f"🔍 {title}")
    print("="*80)
    
    if not results:
        print("No results found.")
        return
    
    for i, result in enumerate(results, 1):
        print(f"\n{i}. [{result.get('id')}] {result.get('title')}")
        print(f"   Type: {result.get('type', 'page')}")
        
        # Get space info if available
        space = result.get('space', {})
        if space:
            print(f"   Space: {space.get('name', 'Unknown')} ({space.get('key', '')})")
        
        # Get excerpt if available
        excerpt = result.get('excerpt', '')
        if excerpt:
            # Clean HTML tags from excerpt
            import re
            clean_excerpt = re.sub('<[^<]+?>', '', excerpt)
            clean_excerpt = clean_excerpt.strip()
            if len(clean_excerpt) > 150:
                clean_excerpt = clean_excerpt[:150] + "..."
            print(f"   Preview: {clean_excerpt}")
        
        # URL
        web_ui = result.get('_links', {}).get('webui', '')
        if web_ui:
            print(f"   URL: {base_url}/wiki{web_ui}")
    
    print("\n" + "="*80)


def search_by_title(client: ConfluenceClient, keyword: str, limit: int = 10):
    """Search pages by title keyword"""
    cql = f'title~"{keyword}" AND type=page'
    results = client.search_pages(cql, limit)
    return results.get('results', [])


def search_by_content(client: ConfluenceClient, keyword: str, limit: int = 10):
    """Search pages by content (full-text search)"""
    cql = f'text~"{keyword}" AND type=page'
    results = client.search_pages(cql, limit)
    return results.get('results', [])


def search_in_space(client: ConfluenceClient, space_key: str, keyword: str, limit: int = 10):
    """Search for pages in a specific space"""
    cql = f'space={space_key} AND text~"{keyword}" AND type=page'
    results = client.search_pages(cql, limit)
    return results.get('results', [])


def search_recent_pages(client: ConfluenceClient, days: int = 7, limit: int = 10):
    """Search for recently created pages"""
    cql = f'created >= -{days}d AND type=page ORDER BY created DESC'
    results = client.search_pages(cql, limit)
    return results.get('results', [])


def search_by_creator(client: ConfluenceClient, username: str, limit: int = 10):
    """Search pages created by a specific user"""
    cql = f'creator="{username}" AND type=page ORDER BY created DESC'
    results = client.search_pages(cql, limit)
    return results.get('results', [])


def search_modified_recently(client: ConfluenceClient, days: int = 7, limit: int = 10):
    """Search for recently modified pages"""
    cql = f'lastModified >= -{days}d AND type=page ORDER BY lastModified DESC'
    results = client.search_pages(cql, limit)
    return results.get('results', [])


def advanced_search(client: ConfluenceClient, 
                   keyword: str = None,
                   space: str = None,
                   creator: str = None,
                   label: str = None,
                   limit: int = 10):
    """Advanced search with multiple filters"""
    conditions = ['type=page']
    
    if keyword:
        conditions.append(f'text~"{keyword}"')
    if space:
        conditions.append(f'space={space}')
    if creator:
        conditions.append(f'creator="{creator}"')
    if label:
        conditions.append(f'label="{label}"')
    
    cql = ' AND '.join(conditions) + ' ORDER BY lastModified DESC'
    results = client.search_pages(cql, limit)
    return results.get('results', [])


def download_search_results_as_markdown(client: ConfluenceClient, 
                                        search_results: List[Dict[str, Any]], 
                                        output_dir: str = "search_results"):
    """Download all pages from search results as Markdown files"""
    import os
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print(f"\n📥 Downloading {len(search_results)} pages as Markdown...")
    
    for i, result in enumerate(search_results, 1):
        page_id = result.get('id')
        title = result.get('title', 'untitled')
        
        # Sanitize filename
        safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).rstrip()
        safe_title = safe_title.replace(' ', '_')
        filename = f"{i:02d}_{safe_title}_{page_id}.md"
        filepath = os.path.join(output_dir, filename)
        
        try:
            client.save_page_as_markdown(page_id, filepath)
            print(f"  ✓ {i}/{len(search_results)}: {title}")
        except Exception as e:
            print(f"  ✗ {i}/{len(search_results)}: {title} - Error: {e}")
    
    print(f"\n✅ Downloaded pages to: {output_dir}/")


def main():
    """Main demo function"""
    
    # Load configuration from environment variables
    BASE_URL = os.getenv('ATLASSIAN_URL', 'https://your-instance.atlassian.net')
    EMAIL = os.getenv('ATLASSIAN_EMAIL', 'your-email@example.com')
    API_TOKEN = os.getenv('ATLASSIAN_API_TOKEN', '')
    
    if not API_TOKEN:
        print("❌ Error: ATLASSIAN_API_TOKEN environment variable is not set")
        print("\nPlease set your environment variables:")
        print("  export ATLASSIAN_URL='https://your-instance.atlassian.net'")
        print("  export ATLASSIAN_EMAIL='your-email@example.com'")
        print("  export ATLASSIAN_API_TOKEN='your-token-here'")
        return
    
    # Create client
    client = ConfluenceClient(BASE_URL, EMAIL, API_TOKEN)
    print(f"✅ Connected to: {BASE_URL}")
    
    # Example 1: Search by title
    print("\n" + "="*80)
    print("EXAMPLE 1: Search by Title")
    print("="*80)
    results = search_by_title(client, "Copilot", limit=5)
    print_search_results("Pages with 'Copilot' in title", results, BASE_URL)
    
    # Example 2: Search by content (full-text)
    print("\n" + "="*80)
    print("EXAMPLE 2: Full-Text Search")
    print("="*80)
    results = search_by_content(client, "memory leak", limit=5)
    print_search_results("Pages mentioning 'memory leak'", results, BASE_URL)
    
    # Example 3: Recent pages
    print("\n" + "="*80)
    print("EXAMPLE 3: Recently Created Pages")
    print("="*80)
    results = search_recent_pages(client, days=30, limit=5)
    print_search_results("Pages created in last 30 days", results, BASE_URL)
    
    # Example 4: Recently modified pages
    print("\n" + "="*80)
    print("EXAMPLE 4: Recently Modified Pages")
    print("="*80)
    results = search_modified_recently(client, days=14, limit=5)
    print_search_results("Pages modified in last 14 days", results, BASE_URL)
    
    # Example 5: Advanced search
    print("\n" + "="*80)
    print("EXAMPLE 5: Advanced Search")
    print("="*80)
    results = advanced_search(client, keyword="Github", limit=5)
    print_search_results("Advanced search for 'Github'", results, BASE_URL)
    
    # Example 6: Download search results
    print("\n" + "="*80)
    print("EXAMPLE 6: Download Search Results as Markdown")
    print("="*80)
    if results:
        choice = input("\nDownload these pages as Markdown? (y/n): ").strip().lower()
        if choice == 'y':
            download_search_results_as_markdown(client, results[:3])  # Download first 3
    
    # Interactive search
    print("\n" + "="*80)
    print("INTERACTIVE SEARCH")
    print("="*80)
    print("\nAvailable search types:")
    print("  1. Search by title")
    print("  2. Full-text search")
    print("  3. Recent pages (last 7 days)")
    print("  4. Advanced search")
    print("  5. Exit")
    
    while True:
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == '1':
            keyword = input("Enter keyword to search in titles: ").strip()
            if keyword:
                results = search_by_title(client, keyword, limit=10)
                print_search_results(f"Title search: '{keyword}'", results, BASE_URL)
        
        elif choice == '2':
            keyword = input("Enter keyword for full-text search: ").strip()
            if keyword:
                results = search_by_content(client, keyword, limit=10)
                print_search_results(f"Content search: '{keyword}'", results, BASE_URL)
        
        elif choice == '3':
            results = search_recent_pages(client, days=7, limit=10)
            print_search_results("Recent pages (7 days)", results, BASE_URL)
        
        elif choice == '4':
            keyword = input("Keyword (optional): ").strip() or None
            space = input("Space key (optional): ").strip() or None
            results = advanced_search(client, keyword=keyword, space=space, limit=10)
            print_search_results("Advanced search results", results, BASE_URL)
        
        elif choice == '5':
            print("\n👋 Goodbye!")
            break
        
        else:
            print("Invalid option. Please select 1-5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Search interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
