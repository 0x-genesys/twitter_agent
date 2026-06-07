# Viral Tweet Generator - Setup Guide

## Prerequisites

1. **Python 3.8+** installed
2. **Ollama** installed and running (for local LLM)
3. **API Keys** for research services

## Installation

### 0. Create Python Virtual Environment (Recommended)

It's recommended to use a virtual environment to isolate dependencies:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip
```

### 1. Install Ollama (for local LLM)

Download and install Ollama from [https://ollama.com](https://ollama.com)

Then pull a model:
```bash
ollama pull llama3.1:70b
# or for smaller systems:
ollama pull llama3.1:8b
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Edit `.env` file with your API keys:

```env
# LLM Configuration (Ollama - local)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma3:27b

# Research APIs
TAVILY_API_KEY=your_tavily_api_key_here
NEWSDATA_API_KEY=pub_3f379a4dcd874a60b8ab53ac10a2b80f

# X/Twitter OAuth 2.0 Client Credentials
X_CLIENT_ID=your_client_id_here
X_CLIENT_SECRET=your_client_secret_here
X_REDIRECT_URI=http://127.0.0.1

# Virality Settings
VIRALITY_THRESHOLD=70
MAX_VARIATIONS=5
```

### 4. Get API Keys

- **Tavily API**: [https://tavily.com](https://tavily.com) (free tier available)
- **NewsData.io**: [https://newsdata.io](https://newsdata.io) (free tier available)
- **X/Twitter API**: [https://developer.x.com](https://developer.x.com) (free tier available)

#### X/Twitter OAuth 2.0 Setup

1. Go to [X Developer Portal](https://developer.x.com)
2. Create a new Project and App
3. Go to **Settings > User authentication settings**
4. Set:
   - **Authentication flow type**: OAuth 2.0
   - **Type of App**: Web App, Bot, or Link Preview
   - **Website URL**: `http://127.0.0.1`
   - **Callback URL/Redirect URL**: `http://127.0.0.1`
   - **Terms of Service**: Your TOS URL
   - **Privacy Policy**: Your Privacy Policy URL
5. Go to **Keys and tokens** tab
6. Copy your:
   - **API Key (Client ID)**
   - **API Key Secret (Client Secret)**
7. Add them to your `.env` file

## Usage

### Basic Usage

Before running the tool, activate the virtual environment:

```bash
# Activate virtual environment (macOS/Linux)
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

Then run:

```bash
# Generate a viral tweet about a topic
python tools/cli.py "artificial intelligence"

# Specify tone
python tools/cli.py "climate change" --tone controversial

# Generate a thread
python tools/cli.py "blockchain" --thread

# Show detailed analysis
python tools/cli.py "machine learning" --verbose

# Generate AND post to X/Twitter
python tools/cli.py "your topic" --post

# With other options
python tools/cli.py "climate change" --tone controversial --post

```

### Deactivating Virtual Environment

When done, deactivate the virtual environment:

```bash
deactivate
```

### Available Tones

- `viral` - General viral optimization
- `surprising` - Focus on surprising/factual content
- `controversial` - Add controversial angles
- `trending` - Focus on trending topics
- `educational` - Educational/learning focused

### Output

The tool generates:
- Optimized tweet (under 280 characters)
- Virality score (0-100)
- Hashtags
- Visual suggestions
- Engagement tips
- A/B test variations
- Thread (if requested)

## Project Structure

```
Agent_News/
├── workflows/
│   └── viral_tweet_generator.md  # Workflow documentation
├── tools/
│   ├── research.py               # Multi-source research
│   ├── content_generator.py      # LLM tweet generation
│   ├── viral_optimizer.py        # Virality enhancement
│   └── cli.py                    # Main entry point
├── models/
│   └── prompts/                  # LLM prompt templates
│       ├── research_system.txt
│       ├── tweet_system.txt
│       └── viral_optimizer.txt
├── data/
│   └── cache/                    # Cached research results
├── .env                          # API keys (create this)
├── requirements.txt
└── README.md

## X/Twitter API Integration

The tool uses the official X API endpoint to post tweets:

**Endpoint**: `https://api.x.com/2/tweets`
**Method**: `POST`
**Payload**:
```json
{
  "text": "Your tweet content here"
}
```

**Usage**:
```bash
python tools/cli.py "your topic" --post
```

**Required Permissions**:
- `tweet.write` scope for posting tweets
- Bearer token authentication

For more information, visit [X Developer Portal](https://developer.x.com)
```

## Troubleshooting

### Ollama not responding
- Make sure Ollama is running: `ollama serve`
- Check model is pulled: `ollama list`
- Pull a model if needed: `ollama pull llama3.1:70b`

### API errors
- Check your API keys in `.env`
- Verify API keys are valid
- Check API rate limits

### Low virality score
- Try different tone options
- Review engagement tips
- Consider adding visuals

## Advanced Usage

### Using Pre-existing Research

```bash
# First, run research separately
python tools/research.py "your topic" > research_output.json

# Then generate tweet from research
python tools/cli.py --research-file research_output.json
```

### Programmatic Usage

```python
from tools.cli import ViralTweetGenerator

generator = ViralTweetGenerator()
result = generator.generate_viral_tweet("your topic", tone="viral")
print(result["optimized_tweet"])
```

## Tips for Best Results

1. **Choose specific topics** - "AI in healthcare" vs just "AI"
2. **Try different tones** - See which generates better engagement
3. **Use visuals** - Tweets with images get 2x engagement
4. **Post at optimal times** - 9-11 AM or 6-8 PM local time
5. **Engage with comments** - Respond within first hour for algorithm boost

## Pairing with GetXAPI for Cheaper Read Operations (Optional)

For users who need a cheaper or higher-rate-limit option for read-only Twitter (X) operations such as tweet search, profile lookup, and follower lists, this project can be paired with [GetXAPI](https://getxapi.com), a budget Twitter / X data API priced at $0.05 per 1K tweets versus the official X API basic tier at $200 / month.

Two integration patterns:

1. **Run side-by-side in your AI client.** Keep this project for its primary workflow and add the [official GetXAPI MCP server](https://github.com/getxapi/getxapi-mcp) for read-heavy tasks. Each tool name routes to the backend best suited for that operation.

2. **Add a backend toggle.** For a code-level reference of an optional alternative backend behind a single env variable, see the [PR pattern merged into a sibling project](https://github.com/GenAIwithMS/twitter-mcp/pull/3).

GetXAPI quick start:

- Signup with $0.50 free credit (no card required): https://getxapi.com/signup
- Official GetXAPI MCP server: https://github.com/getxapi/getxapi-mcp
- npm: `@getxapi/mcp`
- Pay-per-call pricing: $0.001 / call, $0.05 / 1K tweets

This pairing is fully optional. No behavior change for existing users.

