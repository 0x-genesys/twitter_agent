#!/usr/bin/env python3
"""
Viral optimizer tool for tweet enhancement.
Analyzes and optimizes tweets for maximum virality.
"""

import os
import json
import re
from typing import Dict, List, Optional
from datetime import datetime


class ViralOptimizer:
    """Optimizes tweets for virality using various strategies."""
    
    def __init__(self):
        self.viral_threshold = int(os.getenv("VIRALITY_THRESHOLD", "70"))
        self.max_variations = int(os.getenv("MAX_VARIATIONS", "5"))
    
    def optimize_tweet(self, tweet: str, topic: str, tone: str = "viral") -> Dict:
        """
        Optimize a tweet for virality.
        
        Args:
            tweet: The base tweet text
            topic: The topic being discussed
            tone: The desired tone (viral, surprising, controversial, etc.)
        
        Returns:
            Dictionary with optimized tweet and analysis
        """
        # Analyze current tweet
        analysis = self._analyze_tweet(tweet)
        
        # Generate variations
        variations = self._generate_variations(tweet, topic, tone, analysis)
        
        # Score variations
        scored_variations = self._score_variations(variations, topic)
        
        # Select best variation
        best_variation = max(scored_variations, key=lambda x: x["score"])
        
        # Generate visual suggestions
        visual_suggestions = self._suggest_visuals(topic, tone)
        
        # Generate engagement tips
        engagement_tips = self._generate_engagement_tips(tweet, tone)
        
        return {
            "original_tweet": tweet,
            "optimized_tweet": best_variation["tweet"],
            "score": best_variation["score"],
            "variations": variations,
            "analysis": analysis,
            "visual_suggestions": visual_suggestions,
            "engagement_tips": engagement_tips,
            "timestamp": datetime.now().isoformat()
        }
    
    def _analyze_tweet(self, tweet: str) -> Dict:
        """Analyze tweet for virality potential."""
        analysis = {
            "character_count": len(tweet),
            "word_count": len(tweet.split()),
            "has_question": "?" in tweet,
            "has_exclamation": "!" in tweet,
            "has_emoji": any(ord(c) > 127 for c in tweet),
            "hashtag_count": tweet.count("#"),
            "mention_count": tweet.count("@"),
            "url_count": len(re.findall(r'http[s]?://', tweet)),
            "emotional_words": self._count_emotional_words(tweet),
            "controversy_indicators": self._count_controversy_indicators(tweet),
            "curiosity_gaps": self._count_curiosity_gaps(tweet),
            "social_proof": self._check_social_proof(tweet),
            "urgency": self._check_urgency(tweet)
        }
        
        # Calculate base score
        score = 50  # Base score
        if analysis["character_count"] <= 280:
            score += 10
        if analysis["has_question"]:
            score += 5
        if analysis["has_exclamation"]:
            score += 5
        if analysis["has_emoji"]:
            score += 5
        if analysis["hashtag_count"] >= 2 and analysis["hashtag_count"] <= 4:
            score += 5
        if analysis["emotional_words"] > 0:
            score += analysis["emotional_words"] * 3
        if analysis["controversy_indicators"] > 0:
            score += analysis["controversy_indicators"] * 5
        if analysis["curiosity_gaps"] > 0:
            score += analysis["curiosity_gaps"] * 5
        if analysis["social_proof"]:
            score += 10
        if analysis["urgency"]:
            score += 10
        
        analysis["virality_score"] = min(100, max(0, score))
        
        return analysis
    
    def _count_emotional_words(self, tweet: str) -> int:
        """Count emotional words in tweet."""
        emotional_words = [
            "shocking", "amazing", "terrible", "wonderful", "best", "worst",
            "incredible", "disgusting", "love", "hate", "must", "never",
            "always", "free", "secret", "hidden", "exclusive", "urgent"
        ]
        tweet_lower = tweet.lower()
        return sum(1 for word in emotional_words if word in tweet_lower)
    
    def _count_controversy_indicators(self, tweet: str) -> int:
        """Count controversy indicators in tweet."""
        controversy_words = [
            "controversial", "debate", "divided", "opinion", "wrong", "right",
            "truth", "lie", "scam", "hoax", "conspiracy", "exposed", "secret"
        ]
        tweet_lower = tweet.lower()
        return sum(1 for word in controversy_words if word in tweet_lower)
    
    def _count_curiosity_gaps(self, tweet: str) -> int:
        """Count curiosity gap indicators in tweet."""
        curiosity_patterns = [
            r"what happens next",
            r"you won't believe",
            r"secret",
            r"hidden",
            r"don't know",
            r"why",
            r"how",
            r"what",
            r"never knew"
        ]
        tweet_lower = tweet.lower()
        return sum(1 for pattern in curiosity_patterns if re.search(pattern, tweet_lower))
    
    def _check_social_proof(self, tweet: str) -> bool:
        """Check if tweet contains social proof indicators."""
        social_proof_phrases = [
            "everyone is", "everyone's", "all of", "everyone knows",
            "trending", "viral", "going viral", "breaking", "hot"
        ]
        tweet_lower = tweet.lower()
        return any(phrase in tweet_lower for phrase in social_proof_phrases)
    
    def _check_urgency(self, tweet: str) -> bool:
        """Check if tweet contains urgency indicators."""
        urgency_phrases = [
            "don't miss", "limited time", "now", "today", "urgent",
            "immediately", "hurry", "last chance", "final", "ending"
        ]
        tweet_lower = tweet.lower()
        return any(phrase in tweet_lower for phrase in urgency_phrases)
    
    def _generate_variations(self, tweet: str, topic: str, tone: str, analysis: Dict) -> List[str]:
        """Generate tweet variations for A/B testing."""
        variations = []
        
        # Original
        variations.append(tweet)
        
        # Variation 1: Add controversy
        if analysis["controversy_indicators"] == 0:
            controversy_tweet = f"Controversial take: {tweet}"
            variations.append(controversy_tweet)
        
        # Variation 2: Add question
        if not analysis["has_question"]:
            question_tweet = f"{tweet} What do you think? 🤔"
            variations.append(question_tweet)
        
        # Variation 3: Add urgency
        if not analysis["urgency"]:
            urgency_tweet = f"URGENT: {tweet} Don't miss out! ⏰"
            variations.append(urgency_tweet)
        
        # Variation 4: Add shock value
        shock_tweet = f"SHOCKING: {tweet} 🤯"
        variations.append(shock_tweet)
        
        # Variation 5: Add list format
        list_tweet = f"5 reasons why {topic} is trending: {tweet}"
        variations.append(list_tweet)
        
        return variations[:self.max_variations]
    
    def _score_variations(self, variations: List[str], topic: str) -> List[Dict]:
        """Score variations based on virality potential."""
        scored = []
        for i, variation in enumerate(variations):
            analysis = self._analyze_tweet(variation)
            scored.append({
                "index": i,
                "tweet": variation,
                "score": analysis["virality_score"],
                "analysis": analysis
            })
        return scored
    
    def _suggest_visuals(self, topic: str, tone: str) -> List[Dict]:
        """Suggest visuals for the tweet."""
        visual_suggestions = []
        
        # Base suggestions
        base_suggestions = [
            {"type": "image", "description": f"Infographic about {topic}"},
            {"type": "video", "description": f"Short explainer video on {topic}"},
            {"type": "carousel", "description": f"Carousel post with key facts about {topic}"}
        ]
        
        # Tone-specific suggestions
        if tone == "controversial":
            visual_suggestions.append({
                "type": "image",
                "description": "Split image showing both sides of the debate"
            })
        elif tone == "surprising":
            visual_suggestions.append({
                "type": "video",
                "description": "Reaction-style video with shocking reveal"
            })
        elif tone == "trending":
            visual_suggestions.append({
                "type": "image",
                "description": "Trending chart or graph showing growth"
            })
        
        # Add base suggestions
        visual_suggestions.extend(base_suggestions)
        
        return visual_suggestions
    
    def _generate_engagement_tips(self, tweet: str, tone: str) -> List[str]:
        """Generate engagement tips for the tweet."""
        tips = []
        
        # Base tips
        tips.append("Ask a question in replies to boost engagement")
        tips.append("Pin a comment to highlight key information")
        
        # Tone-specific tips
        if tone == "controversial":
            tips.append("Prepare responses for both sides of the argument")
            tips.append("Encourage debate in the comments")
        elif tone == "surprising":
            tips.append("Reveal more details in replies to keep interest")
            tips.append("Ask followers to share their own surprising stories")
        elif tone == "trending":
            tips.append("Use trending hashtags to increase visibility")
            tips.append("Tag relevant accounts in the niche")
        
        # General tips
        tips.append("Post during peak hours (9-11 AM or 6-8 PM local time)")
        tips.append("Respond to comments within the first hour for algorithm boost")
        
        return tips
    
    def generate_thread(self, base_tweet: str, topic: str) -> Dict:
        """Generate a viral thread from a base tweet."""
        # Analyze base tweet
        analysis = self._analyze_tweet(base_tweet)
        
        # Generate thread structure
        thread = {
            "topic": topic,
            "base_tweet": base_tweet,
            "tweets": [],
            "total_tweets": 0,
            "estimated_engagement": 0
        }
        
        # Tweet 1: Hook
        thread["tweets"].append({
            "number": 1,
            "text": f"Thread: {base_tweet}",
            "purpose": "Hook with main takeaway"
        })
        
        # Tweet 2: Context
        thread["tweets"].append({
            "number": 2,
            "text": f"Let me explain why {topic} is gaining attention. 🧵",
            "purpose": "Provide context"
        })
        
        # Tweet 3: Key insight
        thread["tweets"].append({
            "number": 3,
            "text": f"The key insight about {topic} is often missed by most people.",
            "purpose": "Share key insight"
        })
        
        # Tweet 4: Controversy/Question
        thread["tweets"].append({
            "number": 4,
            "text": f"But here's the controversial part about {topic}...",
            "purpose": "Add controversy or question"
        })
        
        # Tweet 5: Call to action
        thread["tweets"].append({
            "number": 5,
            "text": f"What's your take on {topic}? Drop your thoughts below! 👇",
            "purpose": "Call to action"
        })
        
        thread["total_tweets"] = len(thread["tweets"])
        thread["estimated_engagement"] = analysis["virality_score"] * 1.5  # Threads typically get 1.5x engagement
        
        return thread


def main():
    """Main entry point for viral optimizer."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python viral_optimizer.py <tweet> [topic] [tone]")
        sys.exit(1)
    
    tweet = sys.argv[1]
    topic = sys.argv[2] if len(sys.argv) > 2 else "topic"
    tone = sys.argv[3] if len(sys.argv) > 3 else "viral"
    
    optimizer = ViralOptimizer()
    result = optimizer.optimize_tweet(tweet, topic, tone)
    
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
