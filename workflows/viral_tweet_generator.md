# Viral Tweet Generator Workflow

## Objective
Take a topic as input, conduct comprehensive research, and generate a viral-ready tweet that is interesting, trending, catchy, surprising, or controversial to maximize engagement.

## Required Inputs
- **Topic**: The subject or topic to research and tweet about
- **Tone** (optional): Viral style preference (surprising, controversial, trending, educational)
- **Target Platform**: Primary platform (Twitter/X, LinkedIn, etc.)

## Tools to Use
ENABLE venv/ first! cd /Users/karanahuja/AI_Workload/Agent_News && source venv/bin/activate 
1. [`tools/research.py`](../tools/research.py) - Multi-source research engine
   - Web search (Tavily/Serper)
   - News API (NewsAPI)
   - Social media trends (Twitter API, Reddit API)
   - Google Trends integration
   - **X/Twitter posting** ([`post_tweet()`](../tools/research.py:356))

2. [`tools/content_generator.py`](../tools/content_generator.py) - LLM content generation
   - Local LLM via Ollama
   - Prompt templates for tweet generation
   - Fact-checking and verification

3. [`tools/viral_optimizer.py`](../tools/viral_optimizer.py) - Virality enhancement
   - Emotional trigger analysis
   - Hashtag optimization
   - Controversy detection
   - A/B testing variations

4. [`tools/cli.py`](../tools/cli.py) - Main entry point
   - User-friendly CLI interface
   - Output formatting
   - Error handling

## Expected Outputs
- **Primary Tweet**: 280-character optimized tweet
- **Thread** (optional): Expanded tweet thread
- **Hashtags**: Recommended hashtag set
- **Visual Suggestion**: Image/video idea for post
- **Virality Score**: Predicted engagement potential
- **A/B Variations**: 3-5 alternative tweet versions
- **X/Twitter Post** (optional): Published tweet with ID and metadata

## Workflow Steps

### Step 1: Input & Context Collection
```
User provides topic → System gathers context
```

### Step 2: Multi-Source Research
```
1. Web Search → Latest information
2. News API → Recent articles
3. Social Media → Trending discussions
4. Google Trends → Popularity data
```

### Step 3: Content Generation
```
1. Extract key insights from research
2. Generate tweet draft using LLM
3. Apply viral optimization templates
```

### Step 4: Virality Enhancement
```
1. Add emotional triggers
2. Optimize hashtags
3. Detect/apply controversy
4. Generate A/B variations
```

### Step 5: Output & Delivery
```
1. Format final tweet
2. Generate thread if needed
3. Provide visual suggestions
4. Show virality metrics
```

### Step 6: Post to X/Twitter (Optional)
```
1. Authenticate with X OAuth 2.0
2. Post tweet via X API
3. Verify successful posting
4. Capture tweet ID and metadata
```

## Edge Cases
- **No research results found**: Use fallback generic template
- **API rate limits**: Implement caching and retry logic
- **Content too long**: Auto-generate thread version
- **Sensitive topics**: Add content warnings
- **Low virality score**: Suggest topic adjustment

## Configuration (`.env`)
```env
# LLM Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1:70b

# Research APIs
TAVILY_API_KEY=your_tavily_key
NEWSAPI_API_KEY=your_newsapi_key
TWITTER_API_KEY=your_twitter_key

# X/Twitter API (OAuth 2.0)
X_CLIENT_ID=your_x_client_id
X_CLIENT_SECRET=your_x_client_secret
X_REDIRECT_URI=http://127.0.0.1

# Virality Settings
VIRALITY_THRESHOLD=70
MAX_VARIATIONS=5
```

## Performance Metrics
- Research time: < 30 seconds
- Generation time: < 15 seconds
- Total workflow: < 45 seconds
- Tweet quality: > 80% engagement rate (based on historical data)
