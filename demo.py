#!/usr/bin/env python3
"""
Quick Demo Script for Liquor Store Social Media Agent

This script demonstrates the key features of the social media automation agent
without requiring actual API credentials or running servers.
"""

import sys
import os
sys.path.append('.')

from liquor_store_social_agent import LiquorStoreSocialAgent, LiquorStoreContentGenerator
from datetime import datetime, timedelta
import json

def demo_content_generation():
    """Demonstrate content generation capabilities"""
    print("🎨 CONTENT GENERATION DEMO")
    print("=" * 50)
    
    # Create content generator
    store_info = {
        "location": "Downtown",
        "specialties": ["Premium Wine", "Craft Whiskey", "Local Beer"]
    }
    generator = LiquorStoreContentGenerator("Demo Liquor Store", store_info)
    
    print("\n📢 Promotional Posts:")
    print("-" * 30)
    promo_posts = [
        generator.generate_promotion_post("Premium Wine Collection", 20),
        generator.generate_promotion_post("Single Malt Whiskey", 15),
        generator.generate_promotion_post("Craft Beer Selection", 10)
    ]
    
    for i, post in enumerate(promo_posts, 1):
        print(f"{i}. {post}")
    
    print("\n🎓 Educational Posts:")
    print("-" * 30)
    edu_posts = [generator.generate_educational_post() for _ in range(3)]
    
    for i, post in enumerate(edu_posts, 1):
        print(f"{i}. {post}")
    
    print("\n🎄 Seasonal Posts:")
    print("-" * 30)
    seasonal_posts = [
        generator.generate_seasonal_post("holiday"),
        generator.generate_seasonal_post("summer"),
        generator.generate_seasonal_post("winter")
    ]
    
    for i, post in enumerate(seasonal_posts, 1):
        print(f"{i}. {post}")

def demo_post_creation():
    """Demonstrate post creation and scheduling"""
    print("\n\n📝 POST CREATION DEMO")
    print("=" * 50)
    
    # Create agent instance
    agent = LiquorStoreSocialAgent()
    
    print(f"\n🏪 Store: {agent.config['store_name']}")
    print(f"📱 Platforms: {list(agent.platforms.keys())}")
    
    # Create different types of posts
    print("\n📋 Creating Sample Posts:")
    print("-" * 30)
    
    # Promotional post
    promo_posts = agent.create_post(
        "promotion",
        product="Premium Bourbon Selection",
        discount=25
    )
    
    print(f"✅ Created promotional posts for {len(promo_posts)} platforms")
    for post in promo_posts:
        print(f"   {post.platform}: {post.content[:80]}...")
    
    # Educational post
    edu_posts = agent.create_post("educational")
    print(f"\n✅ Created educational posts for {len(edu_posts)} platforms")
    for post in edu_posts:
        print(f"   {post.platform}: {post.content[:80]}...")
    
    # Scheduled post
    tomorrow = datetime.now() + timedelta(days=1)
    scheduled_posts = agent.create_post(
        "seasonal",
        season="holiday",
        scheduled_time=tomorrow
    )
    
    print(f"\n⏰ Created scheduled posts for {tomorrow.strftime('%Y-%m-%d')}:")
    for post in scheduled_posts:
        print(f"   {post.platform}: Scheduled for {post.scheduled_time}")

def demo_analytics():
    """Demonstrate analytics functionality"""
    print("\n\n📊 ANALYTICS DEMO")
    print("=" * 50)
    
    agent = LiquorStoreSocialAgent()
    
    # Generate sample analytics
    analytics = agent.generate_analytics_report()
    
    print("📈 Sample Analytics Report:")
    print("-" * 30)
    print(f"Total Posts: {analytics['total_posts']}")
    print(f"Active Platforms: {', '.join(analytics['platforms_active'])}")
    print(f"Last Post Time: {analytics['last_post_time']}")
    print(f"Engagement: {analytics['engagement_summary']}")

def demo_configuration():
    """Show configuration options"""
    print("\n\n⚙️  CONFIGURATION DEMO")
    print("=" * 50)
    
    with open('config.json', 'r') as f:
        config = json.load(f)
    
    print("🏪 Store Information:")
    print("-" * 30)
    print(f"Name: {config['store_name']}")
    print(f"Location: {config['store_info']['location']}")
    print(f"Specialties: {', '.join(config['store_info']['specialties'])}")
    print(f"Hours: {config['store_info']['hours']}")
    
    print("\n📅 Posting Schedule:")
    print("-" * 30)
    schedule = config['posting_schedule']
    print(f"Daily Posts: {schedule['daily_posts']}")
    print(f"Optimal Times: {', '.join(schedule['optimal_times'])}")
    print(f"Active Days: {', '.join(schedule['days_active'])}")
    
    print("\n📱 Platform Settings:")
    print("-" * 30)
    for platform, settings in config['platforms'].items():
        status = "✅ Enabled" if settings['enabled'] else "❌ Disabled"
        print(f"{platform.title()}: {status}")

def show_features():
    """Display all agent features"""
    print("\n\n🚀 AGENT FEATURES")
    print("=" * 50)
    
    features = [
        "✅ Multi-platform posting (Facebook, Instagram, Twitter)",
        "✅ Smart content generation for promotions",
        "✅ Educational content about spirits and wine",
        "✅ Seasonal and holiday-themed posts",
        "✅ Automated scheduling system",
        "✅ Custom promotional image generation",
        "✅ Analytics and performance tracking",
        "✅ Web-based management dashboard",
        "✅ Configurable posting schedules",
        "✅ Brand-consistent content templates",
        "✅ Inventory integration ready",
        "✅ Customer engagement automation",
    ]
    
    for feature in features:
        print(f"  {feature}")

def show_usage_instructions():
    """Show how to use the agent"""
    print("\n\n📖 USAGE INSTRUCTIONS")
    print("=" * 50)
    
    print("🛠️  Setup:")
    print("1. Run: python3 setup.py")
    print("2. Edit .env with your API credentials")
    print("3. Update config.json with store details")
    print()
    
    print("🖥️  Command Line Usage:")
    print("python3 liquor_store_social_agent.py")
    print()
    
    print("🌐 Web Dashboard:")
    print("python3 dashboard.py")
    print("Then visit: http://localhost:5000")
    print()
    
    print("⚠️  Important Notes:")
    print("- This demo runs without actual API calls")
    print("- Add real social media API credentials for live posting")
    print("- Test thoroughly before production use")
    print("- Follow platform terms of service")

def main():
    """Run the complete demo"""
    print("🍷 LIQUOR STORE SOCIAL MEDIA AGENT - DEMO")
    print("=" * 60)
    print("This demo shows the capabilities of the social media automation agent")
    print("designed specifically for liquor stores.")
    print()
    
    # Run all demo sections
    demo_content_generation()
    demo_post_creation()
    demo_analytics()
    demo_configuration()
    show_features()
    show_usage_instructions()
    
    print("\n" + "=" * 60)
    print("🎉 Demo Complete!")
    print("Ready to set up your liquor store's social media automation?")
    print("Run 'python3 setup.py' to get started!")
    print("=" * 60)

if __name__ == "__main__":
    main()
