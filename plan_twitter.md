# Viral Tweet Generator - Complete Architecture Plan

## 🏗️ Architecture Overview

```mermaid
graph TD
    A[User Input: Topic] --> B[Research Engine]
    B --> C[Content Generation]
    C --> D[Viral Optimization]
    D --> E[Tweet Output]
    
    subgraph Research Engine
        B1[Web Search API]
        B2[News API]
        B3[Social Media Trends]
        B4[Google Trends]
    end
    
    subgraph Content Generation
        C1[Local LLM - Ollama]
        C2[Prompt Templates]
    end
    
    subgraph Viral Optimization
        D1[Emotional Triggers]
        D2[Hashtag Analysis]
        D3[Controversy Detection]
    end
```

---

## 🛠️ Tech Stack Recommendation

### Core Stack (Following Your Project Structure)

| Component | Technology | Purpose |
|-----------|------------|---------|
| **LLM** | Ollama + Llama 3.1/70B or Mistral 7B | Local inference, no API costs |
| **Web Search** | Tavily API or Serper.dev | Fast web search |
| **News API** | NewsAPI.org | Latest articles |
| **Social Media** | Twitter API v2 / Reddit API | Trending topics |
| **Workflow Orchestrator** | LangChain / LlamaIndex | LLM orchestration |
| **CLI Framework** | Typer | Clean CLI interface |
| **Terminal UI** | Rich | Beautiful output |

### Required API Keys (`.env`)
```env
# LLM (Ollama - local, no key needed)
OLLAMA_BASE_URL=http://localhost:11434

# Research APIs
TAVILY_API_KEY=your_tavily_key
NEWSAPI_API_KEY=your_newsapi_key
TWITTER_API_KEY=your_twitter_key
```

---

## 📁 Project Structure

```
Agent_News/
├── .env                          # API keys
├── workflows/
│   └── viral_tweet_generator.md  # Main workflow SOP
├── tools/
│   ├── research.py               # Multi-source research
│   ├── content_generator.py      # LLM tweet generation
│   ├── viral_optimizer.py        # Virality enhancement
│   └── cli.py                    # Main entry point
├── models/
│   └── prompts/                  # Prompt templates
│       ├── research_system.txt
│       ├── tweet_system.txt
│       └── viral_templates.txt
├── data/
│   └── cache/                    # Cached research results
└── requirements.txt
```

---

## 🧠 Viral Tweet Optimization Strategies

### Emotional Triggers
- **Surprise** - "What no one tells you about..."
- **Controversy** - "Why everyone is wrong about..."
- **FOMO** - "The secret trend everyone is missing..."
- **Outrage** - "The shocking truth about..."

### Format Templates
1. **Question Hook**: "Did you know [shocking fact]?"
2. **List Format**: "5 [topic] secrets they don't want you to know"
3. **Contrarian Take**: "Everyone thinks [common belief]... they're wrong"
4. **Teaser**: "What happens next will shock you 👀"

---

## 🔍 Additional Features You Might Not Have Considered

1. **A/B Testing** - Generate 3-5 variations, pick best
2. **Thread Generator** - Expand tweet into X-thread
3. **Hashtag Research** - Find optimal hashtags for reach
4. **Timing Optimizer** - Suggest best posting time
5. **Image Generator** - Create viral image (DALL-E/Leonardo)
6. **Engagement Predictor** - Score tweets by virality potential
7. **Content Calendar** - Schedule and batch create
8. **Analytics Dashboard** - Track which topics perform best

---

## 🚀 Implementation Steps

1. **Setup Ollama** - Install and pull Llama 3.1 70B
2. **Create Research Tool** - Integrate Tavily + NewsAPI
3. **Build Content Generator** - LLM prompt engineering
4. **Add Viral Optimizer** - Template + rule-based enhancements
5. **Create CLI** - Typer-based interface
6. **Test & Iterate** - Refine prompts based on results

---

## 📋 Next Steps

Would you like me to proceed with implementation? I can start with:
1. Creating the workflow documentation
2. Building the research tool
3. Setting up the LLM integration
4. Implementing the viral optimization logic

Which component would you like me to start with?