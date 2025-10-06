# 🔍 ScrapeMaster - Multi-Website Text Extraction Tool

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)

A powerful, ethical web scraping tool designed for extracting text content from multiple websites. Perfect for AI training data, research, content analysis, and documentation.

## ⚠️ Legal Notice

**This tool is provided for legal and ethical use only.** Users are solely responsible for:
- Complying with all applicable laws and regulations
- Respecting website Terms of Service and robots.txt files
- Not infringing on copyrights or intellectual property rights
- Using scraped data responsibly and ethically

**See [LEGAL.md](LEGAL.md) for complete terms and guidelines.**

## ✨ Features

- 🌐 **Multi-Website Support** - Scrape multiple websites in one session
- 🔄 **Recursive Crawling** - Automatically discovers and scrapes subpages
- 📊 **Structured Data Export** - Saves in both JSON and TXT formats
- ⚡ **Configurable Delays** - Respectful scraping with built-in rate limiting
- 📈 **Detailed Statistics** - Track pages scraped, word counts, and more
- 🎯 **Domain Restriction** - Stays within specified domains automatically
- 💾 **Organized Output** - Timestamped folders with separate files per website

## 🎯 Use Cases

- 🤖 **AI Training** - Collect data for chatbots (Rasa, Dialogflow, custom LLMs)
- 🔬 **Research** - Academic research and data analysis
- 📚 **Documentation** - Archive website content for offline reference
- 💼 **Business Intelligence** - Market research and competitor analysis

## 📋 Requirements

- Python 3.6 or higher
- pip (Python package manager)

## 🚀 Installation

1. **Clone the repository:**
```bash
git clone https://github.com/HappySR/Scrape-Master.git
cd Scrape-Master
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install requests beautifulsoup4
```

## 💻 Usage

### Basic Usage

Run the script:
```bash
python scraper.py
```

Follow the interactive prompts:
1. Enter website URLs (comma-separated)
2. Set maximum pages per site (default: 100)
3. Set delay between requests (default: 1 second)
4. Confirm and start scraping

### Example Session

```
📝 Enter website URLs (comma-separated):
➤ Websites: example.com, docs.example.com

📄 Maximum pages to scrape per website (default: 100):
➤ Max pages [press Enter for default]: 50

⏱️  Delay between requests in seconds (default: 1):
➤ Delay [press Enter for default]: 1.5

▶️  Start scraping? (yes/no): yes
```

## 📂 Output Structure

The tool creates a timestamped directory with organized output:

```
scraped_data_20241006_143052/
├── example_com_data.json              # Structured JSON data
├── example_com_text.txt               # Plain text content
├── docs_example_com_data.json         # Additional sites...
├── docs_example_com_text.txt
├── all_websites_combined.json         # Combined data from all sites
├── all_websites_combined.txt          # Combined text content
└── scraping_statistics.json           # Scraping statistics
```

## 📊 What It Extracts

### Content Types
- ✅ All visible text content
- ✅ Headings (H1-H6) with hierarchy
- ✅ Paragraphs and body text
- ✅ Lists (bulleted and numbered)
- ✅ Link text and navigation
- ✅ Table content
- ✅ Image alt text
- ✅ Page metadata (title, URL, word count)

### Excluded Content
- ❌ JavaScript and CSS code
- ❌ Navigation menus and footers (reduced duplication)
- ❌ Hidden elements
- ❌ External links (stays on domain)
- ❌ Binary files (PDFs, images, etc.)

## ⚙️ Configuration

### Adjust Scraping Parameters

Edit these values in your usage or modify the script:

```python
MAX_PAGES = 100        # Maximum pages per website
DELAY = 1.0           # Delay between requests (seconds)
```

### Customize Output

The script provides methods to:
- Filter specific content types
- Adjust text cleaning rules
- Modify output formats
- Add custom extractors

## 🛡️ Responsible Scraping Guidelines

### ✅ Do:
- Check robots.txt files (`https://example.com/robots.txt`)
- Use appropriate delays between requests (1-2 seconds minimum)
- Read and follow website Terms of Service
- Only scrape publicly available information
- Attribute sources properly in your work

### ❌ Don't:
- Scrape sites that explicitly prohibit it
- Overwhelm servers with rapid requests
- Bypass authentication or paywalls
- Scrape personal or private information
- Republish copyrighted content without permission
- Ignore CAPTCHA or other bot-prevention measures

## 📖 Legal Considerations

**Important:** Web scraping laws vary by jurisdiction and circumstance. This tool is provided for:
- Personal research and analysis
- Academic and educational purposes  
- Training AI models with properly sourced data
- Public data aggregation within legal bounds

**You are responsible for:**
- Ensuring compliance with applicable laws
- Respecting copyright and intellectual property
- Following website terms of service
- Using data ethically and legally

For detailed legal guidelines, see [LEGAL.md](LEGAL.md).

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is provided "as-is" without warranties of any kind. The creators and maintainers:
- Are NOT responsible for how users choose to use this tool
- Are NOT liable for any legal issues arising from user actions
- Do NOT endorse violation of any laws or terms of service
- Provide this tool for educational and research purposes only

**Users assume all responsibility and liability for their use of this software.**

## 🔗 Resources

- [Web Scraping Best Practices](https://scrapinghub.com/guides/web-scraping-best-practices/)
- [Understanding robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Copyright and Fair Use](https://www.copyright.gov/fair-use/)

## 📧 Contact

For questions, issues, or concerns:
- Open an issue on GitHub
- Read the documentation thoroughly
- Review LEGAL.md for legal questions

---

**⭐ If you find this tool useful, please star the repository!**

**Remember: Use responsibly, scrape ethically, and always respect website policies.**
