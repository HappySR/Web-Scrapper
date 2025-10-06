import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import json
import time
from collections import deque
import os
from datetime import datetime

class WebsiteScraper:
    def __init__(self, base_url, max_pages=100, delay=1):
        """
        Initialize the scraper
        
        Args:
            base_url: Starting URL to scrape
            max_pages: Maximum number of pages to scrape (to avoid infinite loops)
            delay: Delay between requests in seconds (be respectful!)
        """
        self.base_url = base_url
        self.domain = urlparse(base_url).netloc
        self.visited_urls = set()
        self.to_visit = deque([base_url])
        self.scraped_data = []
        self.max_pages = max_pages
        self.delay = delay
        
    def is_valid_url(self, url):
        """Check if URL belongs to the same domain and hasn't been visited"""
        parsed = urlparse(url)
        return (
            parsed.netloc == self.domain and 
            url not in self.visited_urls and
            not url.endswith(('.pdf', '.jpg', '.png', '.gif', '.zip', '.exe'))
        )
    
    def extract_all_text(self, soup):
        """Extract ALL text content from the page"""
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Get all text
        text = soup.get_text(separator=' ', strip=True)
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return text
    
    def extract_structured_content(self, soup):
        """Extract structured content (headings, paragraphs, lists, etc.)"""
        content = {
            'headings': [],
            'paragraphs': [],
            'lists': [],
            'links_text': []
        }
        
        # Extract headings
        for heading in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            text = heading.get_text().strip()
            if text:
                content['headings'].append({
                    'level': heading.name,
                    'text': text
                })
        
        # Extract paragraphs
        for p in soup.find_all('p'):
            text = p.get_text().strip()
            if text:
                content['paragraphs'].append(text)
        
        # Extract list items
        for li in soup.find_all('li'):
            text = li.get_text().strip()
            if text:
                content['lists'].append(text)
        
        # Extract link text (can contain useful info)
        for a in soup.find_all('a'):
            text = a.get_text().strip()
            if text and len(text) > 3:  # Avoid very short link texts
                content['links_text'].append(text)
        
        return content
    
    def get_all_links(self, soup, current_url):
        """Extract all links from the page"""
        links = []
        for link in soup.find_all('a', href=True):
            url = urljoin(current_url, link['href'])
            # Remove fragments and query parameters for cleaner URLs (optional)
            url = url.split('#')[0]
            if self.is_valid_url(url):
                links.append(url)
        return links
    
    def scrape_page(self, url):
        """Scrape a single page"""
        try:
            print(f"  └─ Scraping: {url}")
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract all text
            all_text = self.extract_all_text(soup)
            
            # Extract structured content
            structured_content = self.extract_structured_content(soup)
            
            # Get page title
            title = soup.title.string if soup.title else "No title"
            
            # Store the data
            page_data = {
                'url': url,
                'title': title,
                'all_text': all_text,
                'structured_content': structured_content,
                'word_count': len(all_text.split())
            }
            
            self.scraped_data.append(page_data)
            
            # Get all links from this page
            new_links = self.get_all_links(soup, url)
            
            return new_links
            
        except Exception as e:
            print(f"  └─ ❌ Error scraping {url}: {str(e)}")
            return []
    
    def scrape_website(self):
        """Main scraping function that crawls the entire website"""
        print(f"\n🌐 Starting to scrape: {self.base_url}")
        print(f"📄 Max pages: {self.max_pages}")
        print("-" * 70)
        
        while self.to_visit and len(self.visited_urls) < self.max_pages:
            current_url = self.to_visit.popleft()
            
            if current_url in self.visited_urls:
                continue
            
            self.visited_urls.add(current_url)
            
            # Scrape the page and get new links
            new_links = self.scrape_page(current_url)
            
            # Add new links to the queue
            for link in new_links:
                if link not in self.visited_urls:
                    self.to_visit.append(link)
            
            # Be respectful - add delay between requests
            time.sleep(self.delay)
            
            print(f"  📊 Progress: {len(self.visited_urls)}/{self.max_pages} pages | Queue: {len(self.to_visit)}")
        
        print("-" * 70)
        print(f"✅ Scraping complete! Total pages scraped: {len(self.scraped_data)}")
        
        return self.scraped_data
    
    def get_statistics(self):
        """Get statistics about the scraped content"""
        total_words = sum(page['word_count'] for page in self.scraped_data)
        total_pages = len(self.scraped_data)
        
        stats = {
            'total_pages': total_pages,
            'total_words': total_words,
            'average_words': total_words // total_pages if total_pages > 0 else 0
        }
        
        return stats


class MultiWebsiteScraper:
    def __init__(self, websites, max_pages_per_site=100, delay=1):
        """
        Scraper for multiple websites
        
        Args:
            websites: List of website URLs to scrape
            max_pages_per_site: Maximum pages to scrape per website
            delay: Delay between requests in seconds
        """
        self.websites = websites
        self.max_pages_per_site = max_pages_per_site
        self.delay = delay
        self.all_data = []
        self.output_dir = f"scraped_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
    def create_output_directory(self):
        """Create directory for output files"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        print(f"\n📁 Output directory created: {self.output_dir}")
    
    def scrape_all_websites(self):
        """Scrape all websites in the list"""
        self.create_output_directory()
        
        print("\n" + "="*70)
        print("🚀 STARTING MULTI-WEBSITE SCRAPING")
        print("="*70)
        print(f"📋 Total websites to scrape: {len(self.websites)}")
        print(f"📄 Max pages per website: {self.max_pages_per_site}")
        print(f"⏱️  Delay between requests: {self.delay} seconds")
        print("="*70)
        
        total_stats = {
            'total_websites': len(self.websites),
            'total_pages': 0,
            'total_words': 0,
            'websites_stats': []
        }
        
        for idx, website in enumerate(self.websites, 1):
            print(f"\n{'='*70}")
            print(f"🌐 [{idx}/{len(self.websites)}] Processing: {website}")
            print("="*70)
            
            try:
                scraper = WebsiteScraper(website, max_pages=self.max_pages_per_site, delay=self.delay)
                data = scraper.scrape_website()
                
                # Get statistics
                stats = scraper.get_statistics()
                stats['website'] = website
                total_stats['websites_stats'].append(stats)
                total_stats['total_pages'] += stats['total_pages']
                total_stats['total_words'] += stats['total_words']
                
                # Save individual website data
                safe_filename = website.replace('https://', '').replace('http://', '').replace('/', '_').replace('.', '_')
                
                # Save JSON
                json_file = os.path.join(self.output_dir, f'{safe_filename}_data.json')
                with open(json_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                
                # Save text file
                txt_file = os.path.join(self.output_dir, f'{safe_filename}_text.txt')
                with open(txt_file, 'w', encoding='utf-8') as f:
                    for page in data:
                        f.write(f"\n{'='*80}\n")
                        f.write(f"URL: {page['url']}\n")
                        f.write(f"TITLE: {page['title']}\n")
                        f.write(f"{'='*80}\n\n")
                        f.write(page['all_text'])
                        f.write("\n\n")
                
                # Add to combined data
                self.all_data.extend(data)
                
                print(f"\n✅ Website scraped successfully!")
                print(f"   Pages: {stats['total_pages']} | Words: {stats['total_words']:,}")
                
            except Exception as e:
                print(f"\n❌ Failed to scrape {website}: {str(e)}")
                total_stats['websites_stats'].append({
                    'website': website,
                    'error': str(e),
                    'total_pages': 0,
                    'total_words': 0
                })
        
        # Save combined data
        self.save_combined_data()
        
        # Save and display final statistics
        self.save_statistics(total_stats)
        self.display_final_statistics(total_stats)
    
    def save_combined_data(self):
        """Save all data from all websites into combined files"""
        # Combined JSON
        combined_json = os.path.join(self.output_dir, 'all_websites_combined.json')
        with open(combined_json, 'w', encoding='utf-8') as f:
            json.dump(self.all_data, f, indent=2, ensure_ascii=False)
        
        # Combined text
        combined_txt = os.path.join(self.output_dir, 'all_websites_combined.txt')
        with open(combined_txt, 'w', encoding='utf-8') as f:
            for page in self.all_data:
                f.write(f"\n{'='*80}\n")
                f.write(f"URL: {page['url']}\n")
                f.write(f"TITLE: {page['title']}\n")
                f.write(f"{'='*80}\n\n")
                f.write(page['all_text'])
                f.write("\n\n")
        
        print(f"\n💾 Combined data saved!")
    
    def save_statistics(self, stats):
        """Save statistics to file"""
        stats_file = os.path.join(self.output_dir, 'scraping_statistics.json')
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(stats, f, indent=2, ensure_ascii=False)
    
    def display_final_statistics(self, stats):
        """Display final statistics"""
        print("\n" + "="*70)
        print("📊 FINAL SCRAPING STATISTICS")
        print("="*70)
        print(f"🌐 Total websites processed: {stats['total_websites']}")
        print(f"📄 Total pages scraped: {stats['total_pages']}")
        print(f"📝 Total words extracted: {stats['total_words']:,}")
        print(f"📁 Output directory: {self.output_dir}")
        print("\n" + "="*70)
        print("PER-WEBSITE BREAKDOWN:")
        print("="*70)
        
        for site_stats in stats['websites_stats']:
            if 'error' in site_stats:
                print(f"❌ {site_stats['website']}")
                print(f"   Error: {site_stats['error']}")
            else:
                print(f"✅ {site_stats['website']}")
                print(f"   Pages: {site_stats['total_pages']} | Words: {site_stats['total_words']:,}")
        
        print("="*70)


def get_user_input():
    """Get input from user via terminal"""
    print("\n" + "="*70)
    print("🤖 RASA CHATBOT - WEBSITE SCRAPER")
    print("="*70)
    print("\nThis tool will scrape all text content from multiple websites")
    print("including all their subpages to train your Rasa chatbot.\n")
    
    # Get websites
    print("📝 Enter website URLs (comma-separated):")
    print("   Example: https://example.com, https://company.com")
    websites_input = input("➤ Websites: ").strip()
    
    # Parse websites
    websites = [url.strip() for url in websites_input.split(',') if url.strip()]
    
    if not websites:
        print("❌ No websites provided. Exiting...")
        return None, None, None
    
    # Add https:// if missing
    processed_websites = []
    for url in websites:
        if not url.startswith('http://') and not url.startswith('https://'):
            url = 'https://' + url
        processed_websites.append(url)
    
    # Get max pages per site
    print(f"\n📄 Maximum pages to scrape per website (default: 100):")
    max_pages_input = input("➤ Max pages [press Enter for default]: ").strip()
    max_pages = int(max_pages_input) if max_pages_input.isdigit() else 100
    
    # Get delay
    print(f"\n⏱️  Delay between requests in seconds (default: 1):")
    print("   Tip: Use 1-2 seconds to be respectful to servers")
    delay_input = input("➤ Delay [press Enter for default]: ").strip()
    delay = float(delay_input) if delay_input else 1.0
    
    return processed_websites, max_pages, delay


def main():
    """Main function"""
    # Get user input
    websites, max_pages, delay = get_user_input()
    
    if not websites:
        return
    
    # Display confirmation
    print("\n" + "="*70)
    print("📋 SCRAPING CONFIGURATION")
    print("="*70)
    print(f"Websites to scrape ({len(websites)}):")
    for idx, site in enumerate(websites, 1):
        print(f"  {idx}. {site}")
    print(f"\nMax pages per site: {max_pages}")
    print(f"Delay between requests: {delay} seconds")
    print("="*70)
    
    confirm = input("\n▶️  Start scraping? (yes/no): ").strip().lower()
    
    if confirm not in ['yes', 'y']:
        print("❌ Scraping cancelled.")
        return
    
    # Start scraping
    scraper = MultiWebsiteScraper(websites, max_pages_per_site=max_pages, delay=delay)
    scraper.scrape_all_websites()
    
    print("\n✅ All scraping completed successfully!")
    print(f"📁 Check the output directory: {scraper.output_dir}")
    print("\n💡 Next steps:")
    print("   1. Review the scraped data in the output folder")
    print("   2. Convert the data to Rasa training format")
    print("   3. Train your Rasa chatbot with the data\n")


if __name__ == "__main__":
    main()
    