#!/usr/bin/env python3
"""
Main CLI entry point for the Viral Tweet Generator.
Provides a user-friendly interface to generate viral tweets.
"""

import os
import sys
import json
import argparse
from typing import Optional

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.research import ResearchEngine
from tools.content_generator import ContentGenerator
from tools.viral_optimizer import ViralOptimizer


class ViralTweetGenerator:
    """Main class orchestrating the viral tweet generation workflow."""
    
    def __init__(self):
        self.research_engine = ResearchEngine()
        self.content_generator = ContentGenerator()
        self.viral_optimizer = ViralOptimizer()
    
    def generate_viral_tweet(self, topic: str, tone: str = "viral", 
                            include_thread: bool = False) -> Dict:
        """
        Generate a viral tweet based on research.
        
        Args:
            topic: The topic to research and tweet about
            tone: The desired tone (viral, surprising, controversial, trending, educational)
            include_thread: Whether to generate a thread
        
        Returns:
            Dictionary containing the viral tweet and related data
        """
        print(f"🔍 Researching topic: {topic}")
        
        # Step 1: Research
        research_report = self.research_engine.conduct_research(topic)
        
        print(f"📝 Generating tweet content...")
        
        # Step 2: Generate tweet
        tweet_result = self.content_generator.generate_tweet(research_report, tone)
        
        print(f"🚀 Optimizing for virality...")
        
        # Step 3: Optimize
        optimization_result = self.viral_optimizer.optimize_tweet(
            tweet_result["tweet"], topic, tone
        )
        
        # Step 4: Generate thread if requested
        thread_result = None
        if include_thread:
            print(f"🧵 Generating thread...")
            thread_result = self.viral_optimizer.generate_thread(
                optimization_result["optimized_tweet"], topic
            )
        
        # Compile final result
        result = {
            "topic": topic,
            "tone": tone,
            "timestamp": optimization_result["timestamp"],
            "research_summary": {
                "key_findings": research_report.get("key_findings", [])[:3],
                "sentiment": research_report.get("sentiment_analysis", {}).get("overall", "unknown"),
                "controversy_score": research_report.get("controversy_score", 0)
            },
            "original_tweet": optimization_result["original_tweet"],
            "optimized_tweet": optimization_result["optimized_tweet"],
            "virality_score": optimization_result["score"],
            "hashtags": tweet_result.get("hashtags", []),
            "viral_elements": optimization_result["analysis"],
            "visual_suggestions": optimization_result["visual_suggestions"],
            "engagement_tips": optimization_result["engagement_tips"],
            "variations": optimization_result["variations"][:3]  # Top 3 variations
        }
        
        if thread_result:
            result["thread"] = thread_result
        
        return result
    
    def generate_viral_tweet_from_file(self, research_file: str, 
                                       tone: str = "viral") -> Dict:
        """
        Generate a viral tweet from a pre-existing research file.
        
        Args:
            research_file: Path to the research JSON file
            tone: The desired tone
        
        Returns:
            Dictionary containing the viral tweet and related data
        """
        with open(research_file, "r") as f:
            research_report = json.load(f)
        
        topic = research_report.get("topic", "Unknown")
        
        # Generate tweet
        tweet_result = self.content_generator.generate_tweet(research_report, tone)
        
        # Optimize
        optimization_result = self.viral_optimizer.optimize_tweet(
            tweet_result["tweet"], topic, tone
        )
        
        return {
            "topic": topic,
            "tone": tone,
            "timestamp": optimization_result["timestamp"],
            "original_tweet": optimization_result["original_tweet"],
            "optimized_tweet": optimization_result["optimized_tweet"],
            "virality_score": optimization_result["score"],
            "hashtags": tweet_result.get("hashtags", []),
            "viral_elements": optimization_result["analysis"],
            "variations": optimization_result["variations"][:3]
        }


def print_result(result: Dict, verbose: bool = False):
    """Print the result in a formatted way."""
    print("\n" + "=" * 60)
    print("🔥 VIRAL TWEET GENERATED! 🔥")
    print("=" * 60)
    
    print(f"\n📊 Virality Score: {result['virality_score']}/100")
    print(f"📝 Topic: {result['topic']}")
    print(f"🎯 Tone: {result['tone']}")
    
    print("\n" + "-" * 60)
    print("✨ OPTIMIZED TWEET ✨")
    print("-" * 60)
    print(result["optimized_tweet"])
    
    print(f"\n🏷️  Hashtags: {' '.join(result['hashtags'])}")
    print(f"📏 Character Count: {len(result['optimized_tweet'])}/280")
    
    if verbose:
        print("\n" + "-" * 60)
        print("🔍 VIRAL ELEMENTS ANALYSIS")
        print("-" * 60)
        for key, value in result['viral_elements'].items():
            if key != "virality_score":
                print(f"  {key}: {value}")
    
    print("\n" + "-" * 60)
    print("🎨 VISUAL SUGGESTIONS")
    print("-" * 60)
    for suggestion in result['visual_suggestions']:
        print(f"  • {suggestion['description']} ({suggestion['type']})")
    
    print("\n" + "-" * 60)
    print("💡 ENGAGEMENT TIPS")
    print("-" * 60)
    for tip in result['engagement_tips']:
        print(f"  • {tip}")
    
    if 'variations' in result:
        print("\n" + "-" * 60)
        print("🔄 A/B TEST VARIATIONS")
        print("-" * 60)
        for i, variation in enumerate(result['variations'], 1):
            print(f"\n  Variation {i}:")
            print(f"  {variation}")
    
    if 'thread' in result:
        print("\n" + "-" * 60)
        print("🧵 THREAD")
        print("-" * 60)
        for tweet in result['thread']['tweets']:
            print(f"\n  [{tweet['number']}/{result['thread']['total_tweets']}]")
            print(f"  {tweet['text']}")
    
    print("\n" + "=" * 60)


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="Generate viral tweets based on research",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py "artificial intelligence"
  python cli.py "climate change" --tone controversial
  python cli.py "blockchain" --thread
  python cli.py "machine learning" --verbose
        """
    )
    
    parser.add_argument("topic", help="The topic to research and tweet about")
    parser.add_argument("--tone", "-t", default="viral",
                       choices=["viral", "surprising", "controversial", 
                               "trending", "educational"],
                       help="The tone of the tweet (default: viral)")
    parser.add_argument("--thread", action="store_true",
                       help="Generate a thread instead of a single tweet")
    parser.add_argument("--verbose", "-v", action="store_true",
                       help="Show detailed analysis")
    parser.add_argument("--research-file", "-r",
                       help="Use pre-existing research file instead of fetching new data")
    parser.add_argument("--post", action="store_true",
                       help="Post the optimized tweet to X/Twitter")
    
    args = parser.parse_args()
    
    generator = ViralTweetGenerator()
    
    try:
        if args.research_file:
            result = generator.generate_viral_tweet_from_file(
                args.research_file, args.tone
            )
        else:
            result = generator.generate_viral_tweet(
                args.topic, args.tone, args.thread
            )
        
        print_result(result, args.verbose)
        
        # Post to X/Twitter if requested
        if args.post:
            print("\n🐦 Posting to X/Twitter...")
            post_result = generator.research_engine.post_tweet(result["optimized_tweet"])
            if post_result["success"]:
                print(f"✅ Tweet posted successfully! ID: {post_result['tweet_id']}")
            else:
                print(f"❌ Failed to post tweet: {post_result.get('error', 'Unknown error')}")
                print(f"   {post_result.get('message', '')}")
        
        # Save to file
        output_file = f"viral_tweet_{args.topic.replace(' ', '_')}.json"
        with open(output_file, "w") as f:
            json.dump(result, f, indent=2)
        print(f"\n💾 Result saved to: {output_file}")
        
    except KeyboardInterrupt:
        print("\n\n❌ Generation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
