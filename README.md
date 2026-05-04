# Facebook Group Scraper

A Python-based web scraper that extracts posts from Facebook groups using Playwright browser automation. This tool is designed to collect post data including text, author information, attachments, and engagement metrics from Facebook groups.

## Features

- **Browser Automation**: Uses Playwright with Chromium for reliable Facebook scraping
- **Session Management**: Supports cookie-based authentication for accessing private groups
- **Multi-Version Support**: Desktop and mobile rendering modes for optimal DOM parsing
- **Data Extraction**: Captures:
  - Post text content
  - Author/user information
  - Images and attachments
  - Comment counts
  - URLs and metadata
- **JSON Export**: Automatically saves scraped data to JSON format
- **Anti-Detection**: Includes stealth techniques and realistic user-agent spoofing

## Project Structure

```
faceboor_scrapper/
├── main.py                    # Main entry point
├── pyproject.toml             # Project configuration
├── requierment.txt            # Dependencies
├── cookies.json               # Facebook session cookies
├── resultats.json             # Output data (generated)
├── facebook_scraper/          # Legacy scraper module (unused)
│   ├── __init__.py
│   └── scrapper.py
└── group_scraper/             # Main scraper module
    ├── __init__.py
    └── core.py               # GroupScraper class
```

## Installation

### Prerequisites

- Python 3.8+
- pip package manager

### Setup

1. **Clone or download the project**

   ```bash
   cd faceboor_scrapper
   ```

2. **Install dependencies**

   ```bash
   pip install -r requierment.txt
   ```

   Or using pyproject.toml:

   ```bash
   pip install playwright playwright-stealth beautifulsoup4 pandas
   ```

3. **Install Playwright browsers**
   ```bash
   playwright install chromium
   ```

## Usage

### Basic Usage

1. **Prepare session cookies**:
   - Visit [Facebook](https://www.facebook.com) in your browser
   - Log in to your account
   - Export your cookies and save them to `cookies.json`

2. **Run the scraper**:

   ```bash
   python main.py
   ```

3. **Results**:
   - Scraped data will be saved to `resultats.json`
   - Console output shows progress and status

### Example Code

```python
from group_scraper.core import GroupScraper
import json

# Initialize scraper
scraper = GroupScraper(headless=False)  # headless=False shows browser window

# Target Facebook group URL
url = "https://www.facebook.com/groups/372119787729533/"

# Scrape posts
data = scraper.get_posts(url=url, count=20)

# Save results
with open("resultats.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print(f"Successfully scraped {len(data)} posts!")
```

## API Reference

### GroupScraper

#### `__init__(headless=True)`

Initializes the scraper instance.

**Parameters:**

- `headless` (bool): Run browser in headless mode (no window). Default: `True`

#### `get_posts(url: str, count: int = 10)`

Scrapes posts from a Facebook group URL.

**Parameters:**

- `url` (str): Facebook group URL (e.g., `https://www.facebook.com/groups/GROUP_ID/`)
- `count` (int): Maximum number of posts to scrape. Default: `10`

**Returns:**

- `list`: List of post dictionaries containing:
  - `facebookUrl`: Original group URL
  - `text`: Post text content
  - `attachments`: Images and media attached to posts
  - `user`: Author information (name)
  - Additional metadata

#### `clean_cookies(cookies)`

Internal method that validates and formats cookies for Playwright.

**Parameters:**

- `cookies` (list): Raw cookie data

**Returns:**

- `list`: Formatted cookies with valid sameSite attributes

## Output Format

The scraper exports data in the following JSON format:

```json
[
  {
    "facebookUrl": "https://www.facebook.com/groups/372119787729533/",
    "text": "Post content here...",
    "user": {
      "name": "John Doe"
    },
    "attachments": [
      {
        "thumbnail": "https://...",
        "image": {
          "uri": "https://...",
          "height": 1080,
          "width": 1920
        },
        "ocrText": "Image description"
      }
    ],
    "commentsCount": 5
  }
]
```

## Configuration

### Viewport Sizes

The scraper uses desktop-sized viewports (1280x1000) for better DOM compatibility with Facebook's standard interface. Mobile support is also available but currently uses desktop rendering.

### User Agent

- **Desktop**: Chrome 122.0.0.0 on Windows 10
- **Mobile**: iPhone iOS 16.0 Safari

### Cookies Location

Cookies are loaded from `cookies.json` in the project root directory. This file is required for accessing private groups or maintaining login sessions.

## Troubleshooting

### Facebook Blocks Scraper

- **Solution**: Adjust `headless=False` to observe blocking behavior
- Add delays between requests
- Rotate user agents or IP addresses

### No Posts Found

- Verify the group URL is correct
- Check that cookies.json contains valid session data
- Ensure you have permission to access the group
- Some groups may have anti-scraping protections

### DOM Selectors Not Matching

- Facebook frequently updates its DOM structure
- Update the CSS selectors in `GroupScraper.get_posts()` JavaScript code
- Test selectors in browser DevTools console

### Cookie Injection Errors

- Ensure `sameSite` cookie attributes are valid: `Strict`, `Lax`, or `None`
- Regenerate cookies by re-logging into Facebook

## Dependencies

| Package              | Version | Purpose                 |
| -------------------- | ------- | ----------------------- |
| `playwright`         | Latest  | Browser automation      |
| `playwright-stealth` | Latest  | Anti-detection measures |
| `beautifulsoup4`     | Latest  | HTML parsing            |
| `pandas`             | Latest  | Data manipulation       |

## Performance Considerations

- **Delay Between Scrolls**: 5-second wait to allow content loading
- **Stuck Detection**: Stops after 10 cycles without new data
- **Deduplication**: Prevents duplicate posts based on text matching
- **Mobile Optimization**: Uses lighter mobile DOM for faster parsing

## Legal Disclaimer

⚠️ **Important**: This tool should be used responsibly and in compliance with:

- Facebook's Terms of Service
- Local laws and regulations regarding web scraping
- Respect for user privacy and data protection

Unauthorized scraping of private information may violate laws like GDPR, CCPA, or Facebook's ToS.

## Future Improvements

- [ ] Add support for group comments scraping
- [ ] Implement rotating proxies
- [ ] Add date filtering for posts
- [ ] Support for video content extraction
- [ ] Database storage (MongoDB, PostgreSQL)
- [ ] Scheduled scraping tasks
- [ ] Multi-group batch processing
- [ ] Export to CSV/Excel formats

## License

This project is provided as-is for educational and research purposes.

## Support

For issues or questions:

1. Check the Troubleshooting section above
2. Verify all dependencies are installed
3. Check browser console for JavaScript errors
4. Review cookies.json format validation

---

**Last Updated**: 2026  
**Status**: Active Development
