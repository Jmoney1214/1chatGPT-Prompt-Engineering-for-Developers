#!/usr/bin/env python3
"""
Social Media Dashboard for Liquor Store Automation Agent

A simple web-based dashboard to manage and monitor social media posts.
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_cors import CORS
import json
import os
from datetime import datetime, timedelta
from liquor_store_social_agent import LiquorStoreSocialAgent, SocialPost
import logging

app = Flask(__name__)
CORS(app)

# Initialize the social media agent
agent = LiquorStoreSocialAgent()

@app.route('/')
def dashboard():
    """Main dashboard page"""
    return render_template('dashboard.html', 
                         store_name=agent.config['store_name'],
                         platforms=list(agent.platforms.keys()))

@app.route('/api/create_post', methods=['POST'])
def create_post():
    """API endpoint to create a new post"""
    try:
        data = request.json
        content_type = data.get('content_type', 'custom')
        
        if content_type == 'promotion':
            posts = agent.create_post(
                content_type,
                product=data.get('product', 'Premium Spirits'),
                discount=data.get('discount', 0)
            )
        elif content_type == 'seasonal':
            posts = agent.create_post(
                content_type,
                season=data.get('season', 'general')
            )
        elif content_type == 'educational':
            posts = agent.create_post(content_type)
        else:
            posts = agent.create_post(
                content_type,
                custom_content=data.get('content', 'Visit our store!')
            )
        
        # Schedule or post immediately
        if data.get('schedule_time'):
            schedule_time = datetime.fromisoformat(data['schedule_time'])
            for post in posts:
                post.scheduled_time = schedule_time
                agent.schedule_post(post)
            return jsonify({'success': True, 'message': f'Scheduled {len(posts)} posts'})
        else:
            results = agent.post_immediately(posts)
            return jsonify({'success': True, 'results': results})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/scheduled_posts')
def get_scheduled_posts():
    """Get list of scheduled posts"""
    posts_data = []
    for post in agent.scheduled_posts:
        posts_data.append({
            'platform': post.platform,
            'content': post.content[:100] + '...' if len(post.content) > 100 else post.content,
            'scheduled_time': post.scheduled_time.isoformat() if post.scheduled_time else None,
            'is_posted': post.is_posted
        })
    
    return jsonify(posts_data)

@app.route('/api/analytics')
def get_analytics():
    """Get analytics data"""
    return jsonify(agent.generate_analytics_report())

@app.route('/api/config')
def get_config():
    """Get current configuration"""
    # Return safe config without sensitive data
    safe_config = {
        'store_name': agent.config['store_name'],
        'store_info': agent.config['store_info'],
        'posting_schedule': agent.config['posting_schedule'],
        'content_settings': agent.config.get('content_settings', {}),
        'platforms_enabled': {
            platform: config['enabled'] 
            for platform, config in agent.config['platforms'].items()
        }
    }
    return jsonify(safe_config)

if __name__ == '__main__':
    # Create templates directory and basic template
    os.makedirs('templates', exist_ok=True)
    
    dashboard_html = '''
<!DOCTYPE html>
<html>
<head>
    <title>{{ store_name }} - Social Media Dashboard</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; }
        .header { background: #8B4513; color: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
        .card { background: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .form-group { margin-bottom: 15px; }
        .form-group label { display: block; margin-bottom: 5px; font-weight: bold; }
        .form-group input, .form-group select, .form-group textarea { width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 4px; }
        .btn { background: #DAA520; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
        .btn:hover { background: #B8860B; }
        .btn-success { background: #28a745; }
        .btn-success:hover { background: #218838; }
        .platforms { display: flex; gap: 10px; margin-bottom: 15px; }
        .platform-tag { background: #e9ecef; padding: 5px 10px; border-radius: 15px; font-size: 12px; }
        .status { padding: 10px; border-radius: 4px; margin-top: 10px; }
        .status.success { background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
        .status.error { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        @media (max-width: 768px) { .grid { grid-template-columns: 1fr; } }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{{ store_name }} - Social Media Dashboard</h1>
            <div class="platforms">
                Active Platforms:
                {% for platform in platforms %}
                <span class="platform-tag">{{ platform.title() }}</span>
                {% endfor %}
            </div>
        </div>
        
        <div class="grid">
            <div class="card">
                <h2>Create New Post</h2>
                <form id="postForm">
                    <div class="form-group">
                        <label>Content Type:</label>
                        <select id="contentType" onchange="toggleFields()">
                            <option value="promotion">Promotional</option>
                            <option value="educational">Educational</option>
                            <option value="seasonal">Seasonal</option>
                            <option value="custom">Custom</option>
                        </select>
                    </div>
                    
                    <div class="form-group" id="productField">
                        <label>Product:</label>
                        <input type="text" id="product" placeholder="e.g., Premium Wine Selection">
                    </div>
                    
                    <div class="form-group" id="discountField">
                        <label>Discount (%):</label>
                        <input type="number" id="discount" min="0" max="50" placeholder="20">
                    </div>
                    
                    <div class="form-group" id="seasonField" style="display:none;">
                        <label>Season:</label>
                        <select id="season">
                            <option value="holiday">Holiday</option>
                            <option value="summer">Summer</option>
                            <option value="winter">Winter</option>
                            <option value="general">General</option>
                        </select>
                    </div>
                    
                    <div class="form-group" id="customField" style="display:none;">
                        <label>Custom Content:</label>
                        <textarea id="customContent" rows="4" placeholder="Enter your custom post content..."></textarea>
                    </div>
                    
                    <div class="form-group">
                        <label>Schedule Time (optional):</label>
                        <input type="datetime-local" id="scheduleTime">
                    </div>
                    
                    <button type="submit" class="btn">Create Post</button>
                    <button type="button" class="btn btn-success" onclick="postImmediately()">Post Now</button>
                </form>
                
                <div id="status"></div>
            </div>
            
            <div class="card">
                <h2>Quick Actions</h2>
                <button class="btn" onclick="createQuickPost('wine_wednesday', 'Wine Wednesday Special!')">Wine Wednesday</button>
                <button class="btn" onclick="createQuickPost('happy_hour', 'Happy Hour Deals!')">Happy Hour</button>
                <button class="btn" onclick="createQuickPost('new_arrivals', 'New Arrivals This Week!')">New Arrivals</button>
                <button class="btn" onclick="refreshAnalytics()">Refresh Analytics</button>
            </div>
        </div>
        
        <div class="card">
            <h2>Scheduled Posts</h2>
            <div id="scheduledPosts">Loading...</div>
        </div>
        
        <div class="card">
            <h2>Analytics</h2>
            <div id="analytics">Loading...</div>
        </div>
    </div>

    <script>
        function toggleFields() {
            const contentType = document.getElementById('contentType').value;
            const productField = document.getElementById('productField');
            const discountField = document.getElementById('discountField');
            const seasonField = document.getElementById('seasonField');
            const customField = document.getElementById('customField');
            
            // Hide all fields first
            [productField, discountField, seasonField, customField].forEach(field => {
                field.style.display = 'none';
            });
            
            // Show relevant fields
            if (contentType === 'promotion') {
                productField.style.display = 'block';
                discountField.style.display = 'block';
            } else if (contentType === 'seasonal') {
                seasonField.style.display = 'block';
            } else if (contentType === 'custom') {
                customField.style.display = 'block';
            }
        }
        
        function showStatus(message, isError = false) {
            const status = document.getElementById('status');
            status.innerHTML = message;
            status.className = 'status ' + (isError ? 'error' : 'success');
            setTimeout(() => { status.innerHTML = ''; status.className = ''; }, 5000);
        }
        
        document.getElementById('postForm').onsubmit = function(e) {
            e.preventDefault();
            
            const contentType = document.getElementById('contentType').value;
            const scheduleTime = document.getElementById('scheduleTime').value;
            
            const data = {
                content_type: contentType,
                schedule_time: scheduleTime || null
            };
            
            if (contentType === 'promotion') {
                data.product = document.getElementById('product').value;
                data.discount = parseInt(document.getElementById('discount').value) || 0;
            } else if (contentType === 'seasonal') {
                data.season = document.getElementById('season').value;
            } else if (contentType === 'custom') {
                data.content = document.getElementById('customContent').value;
            }
            
            fetch('/api/create_post', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showStatus(data.message || 'Post created successfully!');
                    loadScheduledPosts();
                } else {
                    showStatus('Error: ' + data.error, true);
                }
            })
            .catch(error => {
                showStatus('Error: ' + error.message, true);
            });
        };
        
        function postImmediately() {
            const form = document.getElementById('postForm');
            document.getElementById('scheduleTime').value = '';
            form.dispatchEvent(new Event('submit'));
        }
        
        function createQuickPost(type, content) {
            const data = {
                content_type: 'custom',
                content: content
            };
            
            fetch('/api/create_post', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showStatus('Quick post created!');
                } else {
                    showStatus('Error: ' + data.error, true);
                }
            });
        }
        
        function loadScheduledPosts() {
            fetch('/api/scheduled_posts')
                .then(response => response.json())
                .then(posts => {
                    const container = document.getElementById('scheduledPosts');
                    if (posts.length === 0) {
                        container.innerHTML = '<p>No scheduled posts.</p>';
                        return;
                    }
                    
                    container.innerHTML = posts.map(post => `
                        <div style="border: 1px solid #ddd; padding: 10px; margin: 10px 0; border-radius: 4px;">
                            <strong>${post.platform}</strong> - ${post.is_posted ? '✅ Posted' : '⏰ Scheduled'}
                            <br>
                            <small>${post.scheduled_time ? new Date(post.scheduled_time).toLocaleString() : 'No schedule time'}</small>
                            <br>
                            ${post.content}
                        </div>
                    `).join('');
                });
        }
        
        function refreshAnalytics() {
            fetch('/api/analytics')
                .then(response => response.json())
                .then(analytics => {
                    const container = document.getElementById('analytics');
                    container.innerHTML = `
                        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px;">
                            <div style="background: #e9ecef; padding: 15px; border-radius: 4px;">
                                <h4>Total Posts</h4>
                                <p style="font-size: 24px; margin: 0;">${analytics.total_posts}</p>
                            </div>
                            <div style="background: #e9ecef; padding: 15px; border-radius: 4px;">
                                <h4>Active Platforms</h4>
                                <p style="margin: 0;">${analytics.platforms_active.join(', ')}</p>
                            </div>
                            <div style="background: #e9ecef; padding: 15px; border-radius: 4px;">
                                <h4>Last Post</h4>
                                <p style="margin: 0;">${new Date(analytics.last_post_time).toLocaleString()}</p>
                            </div>
                        </div>
                        <p style="margin-top: 15px;"><strong>Engagement:</strong> ${analytics.engagement_summary}</p>
                    `;
                });
        }
        
        // Initialize page
        toggleFields();
        loadScheduledPosts();
        refreshAnalytics();
    </script>
</body>
</html>
    '''
    
    with open('templates/dashboard.html', 'w') as f:
        f.write(dashboard_html)
    
    print("Starting Social Media Dashboard...")
    print("Access the dashboard at: http://localhost:5000")
    app.run(debug=True, port=5000)
