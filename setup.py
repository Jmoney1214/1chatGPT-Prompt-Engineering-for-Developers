#!/usr/bin/env python3
"""
Setup script for the Liquor Store Social Media Automation Agent
"""

import os
import json
import subprocess
import sys
from pathlib import Path

def install_requirements():
    """Install required Python packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    directories = [
        "images",
        "logs", 
        "templates",
        "static",
        "data"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def setup_environment():
    """Create .env file for sensitive configurations"""
    print("🔧 Setting up environment configuration...")
    
    env_content = """# Social Media API Credentials
# Facebook
FACEBOOK_PAGE_ID=your_facebook_page_id
FACEBOOK_ACCESS_TOKEN=your_facebook_access_token
FACEBOOK_APP_ID=your_facebook_app_id
FACEBOOK_APP_SECRET=your_facebook_app_secret

# Instagram
INSTAGRAM_ACCOUNT_ID=your_instagram_account_id
INSTAGRAM_ACCESS_TOKEN=your_instagram_access_token

# Twitter
TWITTER_API_KEY=your_twitter_api_key
TWITTER_API_SECRET=your_twitter_api_secret
TWITTER_ACCESS_TOKEN=your_twitter_access_token
TWITTER_ACCESS_TOKEN_SECRET=your_twitter_access_token_secret
TWITTER_BEARER_TOKEN=your_twitter_bearer_token

# Store Configuration
STORE_NAME="Your Liquor Store Name"
STORE_PHONE="(555) 123-4567"
STORE_ADDRESS="123 Main St, Your City, State 12345"
STORE_WEBSITE="https://yourstore.com"

# Logging
LOG_LEVEL=INFO
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Created .env file - Please update with your actual credentials!")

def create_sample_content():
    """Create sample content files"""
    print("📝 Creating sample content files...")
    
    # Sample inventory data
    inventory_data = {
        "categories": {
            "wine": [
                {"name": "Cabernet Sauvignon", "price": 25.99, "stock": 50},
                {"name": "Chardonnay", "price": 22.99, "stock": 30},
                {"name": "Merlot", "price": 24.99, "stock": 40}
            ],
            "whiskey": [
                {"name": "Single Malt Scotch", "price": 89.99, "stock": 15},
                {"name": "Bourbon", "price": 45.99, "stock": 25},
                {"name": "Irish Whiskey", "price": 55.99, "stock": 20}
            ],
            "beer": [
                {"name": "Local IPA", "price": 12.99, "stock": 100},
                {"name": "Craft Lager", "price": 10.99, "stock": 80},
                {"name": "Wheat Beer", "price": 11.99, "stock": 60}
            ]
        }
    }
    
    with open('data/sample_inventory.json', 'w') as f:
        json.dump(inventory_data, f, indent=2)
    
    print("✅ Created sample inventory data")

def display_getting_started():
    """Display getting started instructions"""
    print("\n" + "="*60)
    print("🚀 LIQUOR STORE SOCIAL MEDIA AGENT - SETUP COMPLETE!")
    print("="*60)
    print()
    print("📋 NEXT STEPS:")
    print()
    print("1. 🔑 Update API Credentials:")
    print("   - Edit .env file with your social media API credentials")
    print("   - Update config.json with your store information")
    print()
    print("2. 🏃 Run the Agent:")
    print("   Basic usage:")
    print("   python3 liquor_store_social_agent.py")
    print()
    print("   Web Dashboard:")
    print("   python3 dashboard.py")
    print("   Then visit: http://localhost:5000")
    print()
    print("3. 📊 Features Available:")
    print("   - Automated daily posting")
    print("   - Promotional content generation")
    print("   - Educational posts about spirits")
    print("   - Seasonal content automation")
    print("   - Multi-platform posting (Facebook, Instagram, Twitter)")
    print("   - Web-based management dashboard")
    print("   - Analytics and reporting")
    print()
    print("4. 🔧 Configuration:")
    print("   - Store details: config.json")
    print("   - API credentials: .env")
    print("   - Content templates: Edit the agent script")
    print()
    print("5. 📚 Documentation:")
    print("   - View the code comments for detailed explanations")
    print("   - Customize content templates in the agent script")
    print("   - Add your own promotional content and branding")
    print()
    print("⚠️  IMPORTANT:")
    print("   - This is a demo/template - you'll need valid API credentials")
    print("   - Test thoroughly before using in production")
    print("   - Follow social media platform terms of service")
    print()
    print("🆘 SUPPORT:")
    print("   - Check logs/ directory for error messages")
    print("   - Ensure all API credentials are valid")
    print("   - Review social media platform API documentation")
    print()
    print("="*60)
    print("Happy automating! 🎉")
    print("="*60)

def main():
    """Main setup function"""
    print("🍷 Liquor Store Social Media Agent Setup")
    print("=" * 50)
    
    # Check if we're in the right directory
    required_files = ['liquor_store_social_agent.py', 'requirements.txt', 'config.json']
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print(f"❌ Missing required files: {missing_files}")
        print("Please run this setup script in the project directory.")
        return False
    
    # Run setup steps
    steps = [
        ("Installing Python packages", install_requirements),
        ("Creating directories", create_directories),
        ("Setting up environment", setup_environment),
        ("Creating sample content", create_sample_content),
    ]
    
    for step_name, step_func in steps:
        print(f"\n🔄 {step_name}...")
        if not step_func():
            print(f"❌ Setup failed at: {step_name}")
            return False
    
    print("\n✅ Setup completed successfully!")
    display_getting_started()
    return True

if __name__ == "__main__":
    main()
