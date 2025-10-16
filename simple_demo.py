#!/usr/bin/env python3
"""
Simple Demo Script for Liquor Store Social Media Agent

This demo runs without external dependencies to showcase the agent's capabilities.
"""

import json
import random
from datetime import datetime, timedelta
from typing import Dict, List

class SimpleLiquorStoreDemo:
    """Simplified demo of the social media agent"""
    
    def __init__(self):
        self.store_name = "Premium Liquor Store"
        self.platforms = ["Facebook", "Instagram", "Twitter"]
        self.promotion_templates = [
            "🍷 Special offer at {store_name}! {product} now {discount}% off! #WineLovers #LocalLiquor",
            "🥃 Whiskey Wednesday at {store_name}! Premium {product} available now. #WhiskeyWednesday #PremiumSpirits",
            "🍺 Weekend ready? Get your favorite {product} at {store_name}! #WeekendVibes #CraftBeer",
            "🎉 Flash Sale! {product} - Limited time offer at {store_name}! Hurry in! #FlashSale #LimitedOffer",
        ]
        
        self.educational_content = [
            "🍷 Wine Tip: Red wines are best served at 60-68°F for optimal flavor. Visit {store_name} for expert recommendations!",
            "🥃 Did you know? Bourbon must be aged in new charred oak barrels. Learn more about our bourbon selection at {store_name}!",
            "🍺 Beer fact: The four main ingredients in beer are water, hops, malt, and yeast. Explore craft beers at {store_name}!",
            "🍸 Cocktail Wednesday: The Manhattan cocktail was invented in the 1870s. Get ingredients at {store_name}!",
        ]
        
        self.seasonal_content = {
            "holiday": [
                "🎄 Holiday party planning? We've got your spirits covered! Visit {store_name} for the best selection.",
                "🥂 Ring in the New Year with premium champagne from {store_name}! #NewYear #Celebration",
            ],
            "summer": [
                "☀️ Summer cocktail season! Get your mixers and spirits at {store_name}! #SummerCocktails",
                "🏖️ Beach party essentials available at {store_name}! #SummerFun #BeachParty",
            ],
            "winter": [
                "❄️ Warm up with premium spirits from {store_name}! Perfect for cold nights. #WinterWarming",
                "🔥 Cozy up with fine wine and whiskey from {store_name}! #CozyNights #WinterSpirits",
            ]
        }

def demo_content_generation():
    """Demonstrate content generation capabilities"""
    print("🎨 CONTENT GENERATION DEMO")
    print("=" * 50)
    
    demo = SimpleLiquorStoreDemo()
    
    print("\n📢 Promotional Posts:")
    print("-" * 30)
    products = ["Premium Wine Collection", "Single Malt Whiskey", "Craft Beer Selection"]
    discounts = [15, 20, 25]
    
    for i, (product, discount) in enumerate(zip(products, discounts), 1):
        template = random.choice(demo.promotion_templates)
        post = template.format(
            store_name=demo.store_name,
            product=product,
            discount=discount
        )
        print(f"{i}. {post}")
    
    print("\n🎓 Educational Posts:")
    print("-" * 30)
    
    for i, template in enumerate(demo.educational_content[:3], 1):
        post = template.format(store_name=demo.store_name)
        print(f"{i}. {post}")
    
    print("\n🎄 Seasonal Posts:")
    print("-" * 30)
    seasons = ["holiday", "summer", "winter"]
    
    for i, season in enumerate(seasons, 1):
        template = random.choice(demo.seasonal_content[season])
        post = template.format(store_name=demo.store_name)
        print(f"{i}. {post}")

def demo_post_creation():
    """Demonstrate post creation and scheduling"""
    print("\n\n📝 POST CREATION & SCHEDULING DEMO")
    print("=" * 50)
    
    demo = SimpleLiquorStoreDemo()
    
    print(f"\n🏪 Store: {demo.store_name}")
    print(f"📱 Platforms: {', '.join(demo.platforms)}")
    
    print("\n📋 Sample Multi-Platform Posts:")
    print("-" * 30)
    
    # Promotional post example
    promo_content = demo.promotion_templates[0].format(
        store_name=demo.store_name,
        product="Premium Bourbon Selection",
        discount=25
    )
    
    print("📢 Promotional Post:")
    for platform in demo.platforms:
        print(f"   {platform}: {promo_content}")
    
    # Educational post example
    edu_content = demo.educational_content[0].format(store_name=demo.store_name)
    print(f"\n🎓 Educational Post:")
    for platform in demo.platforms:
        print(f"   {platform}: {edu_content}")
    
    # Scheduled post example
    tomorrow = datetime.now() + timedelta(days=1)
    print(f"\n⏰ Scheduled for {tomorrow.strftime('%Y-%m-%d %H:%M')}:")
    seasonal_content = demo.seasonal_content["holiday"][0].format(store_name=demo.store_name)
    for platform in demo.platforms:
        print(f"   {platform}: {seasonal_content}")

def demo_analytics():
    """Demonstrate analytics functionality"""
    print("\n\n📊 ANALYTICS DEMO")
    print("=" * 50)
    
    # Simulate analytics data
    analytics = {
        "total_posts": 47,
        "platforms_active": ["Facebook", "Instagram", "Twitter"],
        "last_post_time": datetime.now().isoformat(),
        "weekly_reach": 1247,
        "engagement_rate": 6.2,
        "top_performing_content": "Educational posts about wine pairing",
        "best_posting_time": "18:00 (6 PM)",
        "hashtag_performance": {
            "#WineLovers": 234,
            "#LocalLiquor": 189,
            "#PremiumSpirits": 156
        }
    }
    
    print("📈 Sample Analytics Report:")
    print("-" * 30)
    print(f"📊 Total Posts This Month: {analytics['total_posts']}")
    print(f"📱 Active Platforms: {', '.join(analytics['platforms_active'])}")
    print(f"👥 Weekly Reach: {analytics['weekly_reach']} people")
    print(f"💖 Engagement Rate: {analytics['engagement_rate']}%")
    print(f"🏆 Top Content: {analytics['top_performing_content']}")
    print(f"⏰ Best Posting Time: {analytics['best_posting_time']}")
    
    print(f"\n🏷️  Top Hashtags:")
    for hashtag, engagement in analytics['hashtag_performance'].items():
        print(f"   {hashtag}: {engagement} interactions")

def demo_configuration():
    """Show configuration options"""
    print("\n\n⚙️  CONFIGURATION DEMO")
    print("=" * 50)
    
    # Sample configuration
    config = {
        "store_name": "Premium Liquor Store",
        "store_info": {
            "location": "Downtown",
            "address": "123 Main St, Your City, State 12345",
            "phone": "(555) 123-4567",
            "specialties": ["Premium Wine", "Craft Whiskey", "Local Beer"],
            "hours": "Mon-Sat 9AM-10PM, Sun 12PM-8PM"
        },
        "posting_schedule": {
            "daily_posts": 3,
            "optimal_times": ["09:00", "14:00", "18:00"],
            "content_rotation": {
                "monday": "educational",
                "tuesday": "promotion",
                "wednesday": "educational",
                "thursday": "promotion", 
                "friday": "seasonal",
                "saturday": "promotion",
                "sunday": "community"
            }
        }
    }
    
    print("🏪 Store Information:")
    print("-" * 30)
    store_info = config['store_info']
    print(f"Name: {config['store_name']}")
    print(f"Location: {store_info['location']}")
    print(f"Address: {store_info['address']}")
    print(f"Phone: {store_info['phone']}")
    print(f"Specialties: {', '.join(store_info['specialties'])}")
    print(f"Hours: {store_info['hours']}")
    
    print("\n📅 Posting Schedule:")
    print("-" * 30)
    schedule = config['posting_schedule']
    print(f"Daily Posts: {schedule['daily_posts']}")
    print(f"Optimal Times: {', '.join(schedule['optimal_times'])}")
    
    print("\n📋 Content Rotation:")
    for day, content_type in schedule['content_rotation'].items():
        print(f"   {day.title()}: {content_type.title()} content")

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
        "✅ Hashtag optimization",
        "✅ Optimal posting time analysis",
        "✅ Content performance tracking"
    ]
    
    for feature in features:
        print(f"  {feature}")

def show_automation_examples():
    """Show automation examples"""
    print("\n\n🤖 AUTOMATION EXAMPLES")
    print("=" * 50)
    
    print("📅 Daily Automation Schedule:")
    print("-" * 30)
    schedule_examples = [
        "09:00 AM - Educational post (Wine tip or spirit knowledge)",
        "02:00 PM - Promotional post (Daily specials or discounts)",
        "06:00 PM - Seasonal content (Holiday themes or events)",
        "Weekly: New product announcements",
        "Monthly: Customer appreciation posts",
        "Holiday: Themed promotional campaigns"
    ]
    
    for example in schedule_examples:
        print(f"   {example}")
    
    print("\n🎯 Smart Content Rules:")
    print("-" * 30)
    rules = [
        "Promote wine content on Wine Wednesday",
        "Feature craft beer on weekends", 
        "Highlight premium spirits for special occasions",
        "Post educational content during slower periods",
        "Increase promotion frequency before holidays",
        "Adjust posting times based on engagement data"
    ]
    
    for rule in rules:
        print(f"   • {rule}")

def show_setup_instructions():
    """Show setup and usage instructions"""
    print("\n\n📖 SETUP & USAGE INSTRUCTIONS")
    print("=" * 50)
    
    print("🛠️  Quick Setup:")
    print("1. python3 setup.py                  # Run automated setup")
    print("2. Edit .env file                    # Add your API credentials")
    print("3. Update config.json                # Customize store details")
    print()
    
    print("🖥️  Usage Options:")
    print("python3 liquor_store_social_agent.py # Command line interface")
    print("python3 dashboard.py                 # Web dashboard at localhost:5000")
    print()
    
    print("📁 Project Files:")
    print("• liquor_store_social_agent.py       # Main automation engine")
    print("• dashboard.py                       # Web management interface")
    print("• config.json                        # Store & platform settings")
    print("• requirements.txt                   # Python dependencies")
    print("• setup.py                          # Automated setup script")
    print()
    
    print("⚠️  Important Notes:")
    print("• Test with demo mode before live deployment")
    print("• Ensure compliance with platform terms of service")
    print("• Follow local alcohol advertising regulations")
    print("• Monitor and adjust content based on performance")

def main():
    """Run the complete demo"""
    print("🍷 LIQUOR STORE SOCIAL MEDIA AGENT - DEMO")
    print("=" * 60)
    print("This demo showcases an intelligent social media automation system")
    print("specifically designed for liquor stores and beverage retailers.")
    print()
    
    # Run all demo sections
    demo_content_generation()
    demo_post_creation()
    demo_analytics()
    demo_configuration()
    show_features()
    show_automation_examples()
    show_setup_instructions()
    
    print("\n" + "=" * 60)
    print("🎉 DEMO COMPLETE!")
    print()
    print("🚀 Ready to automate your liquor store's social media?")
    print()
    print("Next Steps:")
    print("1. Run 'python3 setup.py' to install dependencies")
    print("2. Configure your store details and API credentials") 
    print("3. Start with the web dashboard: 'python3 dashboard.py'")
    print("4. Monitor performance and adjust content strategy")
    print()
    print("Transform your social media presence today! 🍷📱✨")
    print("=" * 60)

if __name__ == "__main__":
    main()
