#!/usr/bin/env python3
"""
Content generator tool for viral tweet generation.
Uses local LLM via Ollama to generate tweets based on research data.
"""

import os
import json
import requests
from typing import Dict, List, Optional
from datetime import datetime


class ContentGenerator:
    """Content generator using local LLM for tweet generation."""
    
    def __init__(self):
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.ollama_model = os.getenv("OLLAMA_MODEL", "llama3.1:70b")
        self.prompts_dir = os.path.join(os.path.dirname(__file__), "..", "models", "prompts")
        os.makedirs(self.prompts_dir, exist_ok=True)
    
    def _call_llm(self, prompt: str, max_tokens: int = 500) -> Optional[str]:
        """Call local LLM via Ollama API."""
        try:
            url = f"{self.ollama_base_url}/api/generate"
            payload = {
                "model": self.ollama_model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "num_predict": max_tokens
                }
            }
            response = requests.post(url, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "")
        except Exception as e:
            print(f"LLM call error: {e}")
            return None
    
    def _load_prompt_template(self, template_name: str) -> str:
        """Load prompt template from file."""
        template_path = os.path.join(self.prompts_dir, f"{template_name}.txt")
        if os.path.exists(template_path):
            with open(template_path, "r") as f:
                return f.read()
        return self._get_default_prompt(template_name)
    
    def _get_default_prompt(self, template_name: str) -> str:
        """Get default prompt template if file not found."""
        templates = {
            "research_system": """You are a research analyst. Extract key insights from the provided research data.
Focus on:
1. Most surprising or controversial facts
2. Emerging trends
3. Expert opinions
4. Data points that could drive engagement

Return your findings in a concise, bullet-point format.""",
            
            "tweet_system": """You are a viral content creator specializing in Twitter/X posts.
Your task is to create engaging, viral-worthy tweets based on research data.

Tweet Guidelines:
1. Keep under 280 characters
2. Use emojis strategically (1-2 max)
3. Include 2-3 relevant hashtags
4. Start with a hook (question, shock, controversy)
5. Use line breaks for readability
6. Make it conversational and relatable

Output Format:
[TWEET_TEXT]
[HASHTAGS]
[VIRAL_ELEMENTS]""",
            
            "viral_optimizer": """You are a virality optimization expert. Analyze the tweet and enhance its viral potential.

Optimization Strategies:
1. Add emotional triggers (surprise, controversy, FOMO)
2. Suggest better hooks
3. Recommend additional hashtags
4. Identify controversy opportunities
5. Suggest visual content ideas

Return enhanced version with explanations."""
        }
        return templates.get(template_name, "")
    
    def generate_tweet(self, research_report: Dict, tone: str = "viral") -> Dict:
        """
        Generate a viral tweet based on research data.
        
        Args:
            research_report: The research data from ResearchEngine
            tone: Tone of the tweet (viral, surprising, controversial, trending, educational)
        
        Returns:
            Dictionary containing tweet content and metadata
        """
        topic = research_report.get("topic", "")
        key_findings = research_report.get("key_findings", [])
        sentiment = research_report.get("sentiment_analysis", {})
        controversy_score = research_report.get("controversy_score", 0)
        
        # Build context from research
        context = f"Topic: {topic}\n\nKey Findings:\n"
        for finding in key_findings[:3]:
            context += f"- {finding}\n"
        
        context += f"\nSentiment: {sentiment.get('overall', 'neutral')}"
        context += f"\nControversy Score: {controversy_score}"
        
        # Load prompt template
        prompt_template = self._load_prompt_template("tweet_system")
        
        # Build prompt
        prompt = f"""{prompt_template}

Research Data:
{context}

Generate a {tone} tweet about this topic. Focus on making it:
- Attention-grabbing
- Shareable
- Controversial or surprising where appropriate
- Under 280 characters

Return ONLY the tweet text, nothing else."""
        
        # Generate tweet
        tweet_text = self._call_llm(prompt, max_tokens=300)
        
        if not tweet_text:
            return self._generate_fallback_tweet(topic, tone)
        
        # Clean up tweet text
        tweet_text = self._clean_tweet_text(tweet_text)
        
        # Generate hashtags
        hashtags = self._generate_hashtags(topic, tweet_text)
        
        # Generate viral elements
        viral_elements = self._analyze_viral_elements(tweet_text, tone)
        
        return {
            "tweet": tweet_text,
            "hashtags": hashtags,
            "viral_elements": viral_elements,
            "character_count": len(tweet_text),
            "timestamp": datetime.now().isoformat()
        }
    
    def generate_thread(self, research_report: Dict, base_tweet: str) -> List[Dict]:
        """Generate a thread from a base tweet."""
        topic = research_report.get("topic", "")
        key_findings = research_report.get("key_findings", [])
        
        prompt = f"""You are a Twitter/X thread expert. Expand the following tweet into a compelling thread.

Base Tweet:
{base_tweet}

Topic: {topic}

Key Points to Include:
{chr(10).join(f'- {f}' for f in key_findings[:5])}

Thread Guidelines:
1. Start with a hook (the base tweet)
2. Add 3-5 supporting tweets
3. End with a call to action or thought-provoking question
4. Each tweet under 280 characters
5. Use emojis for visual appeal
6. Include thread numbering (1/X, 2/X, etc.)

Return as JSON array of tweets."""
        
        thread_text = self._call_llm(prompt, max_tokens=1000)
        
        if not thread_text:
            return self._generate_fallback_thread(topic, base_tweet)
        
        try:
            # Try to parse as JSON
            thread = json.loads(thread_text)
            return [{"text": t, "number": i+1} for i, t in enumerate(thread)]
        except:
            # Fallback parsing
            tweets = thread_text.split("\n\n")
            return [{"text": t.strip(), "number": i+1} for i, t in enumerate(tweets[:5]) if t.strip()]
    
    def _generate_fallback_tweet(self, topic: str, tone: str) -> Dict:
        """Generate fallback tweet when LLM is unavailable."""
        fallbacks = {
            "viral": f"Everyone is talking about {topic} right now! Here's what you need to know. 🚨",
            "surprising": f"Did you know about this surprising development in {topic}? 🤯",
            "controversial": f"The debate around {topic} is heating up. Here's why it matters. 🔥",
            "trending": f"Trending now: {topic}. Here's what's happening. 📈",
            "educational": f"Quick lesson on {topic}. Key things to know. 📚"
        }
        
        tweet = fallbacks.get(tone, fallbacks["viral"])
        return {
            "tweet": tweet,
            "hashtags": [f"#{topic.replace(' ', '')}", "#Trending"],
            "viral_elements": {"hook": "General interest", "emotion": "Curiosity"},
            "character_count": len(tweet),
            "timestamp": datetime.now().isoformat()
        }
    
    def _generate_fallback_thread(self, topic: str, base_tweet: str) -> List[Dict]:
        """Generate fallback thread when LLM is unavailable."""
        return [
            {"text": base_tweet, "number": 1},
            {"text": f"Let's dive deeper into {topic}. The implications are significant. 🧵", "number": 2},
            {"text": f"Experts are divided on this issue. Here's what they're saying.", "number": 3},
            {"text": f"What's your take on {topic}? Share your thoughts below! 👇", "number": 4}
        ]
    
    def _clean_tweet_text(self, text: str) -> str:
        """Clean up generated tweet text."""
        # Remove quotes if present
        text = text.strip().strip('"').strip("'")
        
        # Remove any markdown formatting
        text = text.replace("**", "").replace("__", "").replace("*", "").replace("_", "")
        
        # Remove any prefixes like "Tweet:" or "Here's the tweet:"
        prefixes = ["Tweet:", "Here's the tweet:", "Here's a tweet:", "Tweet:"]
        for prefix in prefixes:
            if text.startswith(prefix):
                text = text[len(prefix):].strip()
        
        # Ensure it's under 280 characters
        if len(text) > 280:
            text = text[:277] + "..."
        
        return text
    
    def _generate_hashtags(self, topic: str, tweet_text: str) -> List[str]:
        """Generate relevant hashtags based on topic and tweet content."""
        # Base hashtags from topic
        base_hashtags = [
            f"#{topic.replace(' ', '')}",
            f"#{topic.split()[0].lower()}" if topic.split() else "#Topic"
        ]
        
        # Add trending hashtags
        trending = ["#Trending", "#Viral", "#SocialMedia", "#News"]
        
        # Combine and deduplicate
        all_hashtags = base_hashtags + trending[:2]
        return list(dict.fromkeys(all_hashtags))[:5]  # Keep unique, max 5
    
    def _analyze_viral_elements(self, tweet: str, tone: str) -> Dict:
        """Analyze viral elements in the tweet."""
        viral_indicators = {
            "hook_detected": False,
            "emoji_count": 0,
            "hashtag_count": 0,
            "question_present": False,
            "exclamation_present": False,
            "emotional_language": False
        }
        
        # Check for hook indicators
        hooks = ["Did you know", "What happens", "Shocking", "Surprising", "Controversial", "Secret"]
        for hook in hooks:
            if hook.lower() in tweet.lower():
                viral_indicators["hook_detected"] = True
                break
        
        # Count emojis (simple check)
        viral_indicators["emoji_count"] = sum(1 for c in tweet if ord(c) > 127)
        
        # Count hashtags
        viral_indicators["hashtag_count"] = tweet.count("#")
        
        # Check for questions
        viral_indicators["question_present"] = "?" in tweet
        
        # Check for exclamation
        viral_indicators["exclamation_present"] = "!" in tweet
        
        # Check for emotional language
        emotional_words = ["shocking", "amazing", "terrible", "best", "worst", "must", "never", "always"]
        viral_indicators["emotional_language"] = any(w in tweet.lower() for w in emotional_words)
        
        return viral_indicators


def main():
    """Main entry point for content generator."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python content_generator.py <research_json_file> [tone]")
        sys.exit(1)
    
    research_file = sys.argv[1]
    tone = sys.argv[2] if len(sys.argv) > 2 else "viral"
    
    with open(research_file, "r") as f:
        research_report = json.load(f)
    
    generator = ContentGenerator()
    result = generator.generate_tweet(research_report, tone)
    
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
