#!/usr/bin/env python3
"""
AI Education Website Content Generator
Automated tool for creating article outlines and templates
"""

import os
import json
import datetime
from pathlib import Path

class ContentGenerator:
    def __init__(self, base_dir="."):
        self.base_dir = Path(base_dir)
        self.articles_dir = self.base_dir / "articles"
        self.templates_dir = self.base_dir / "content-templates"
        self.ideas_dir = self.base_dir / "content-ideas"
        
        # Create directories if they don't exist
        self.articles_dir.mkdir(exist_ok=True)
        self.templates_dir.mkdir(exist_ok=True)
        self.ideas_dir.mkdir(exist_ok=True)
        
    def generate_topic_ideas(self, count=50):
        """Generate AI education topic ideas"""
        topics = {
            "fundamentals": [
                "Complete History of Artificial Intelligence",
                "Machine Learning vs Deep Learning vs AI",
                "Neural Networks: How They Actually Work",
                "Data Science Fundamentals for AI Beginners",
                "Mathematics for Machine Learning",
                "Python Programming for AI Development",
                "AI Ethics and Responsible Development",
                "Types of AI: ANI, AGI, and ASI Explained",
                "AI in Everyday Life: Real-World Applications",
                "Future of Artificial Intelligence"
            ],
            "tutorials": [
                "Building Your First Machine Learning Model",
                "Image Classification with Convolutional Neural Networks",
                "Natural Language Processing with Transformers",
                "Time Series Forecasting with LSTM Networks",
                "Recommendation Systems: From Theory to Practice",
                "Chatbot Development with Python and NLP",
                "Computer Vision Projects for Beginners",
                "Reinforcement Learning: Hands-On Tutorial",
                "Data Visualization for AI Projects",
                "Model Deployment: From Notebook to Production"
            ],
            "projects": [
                "Spam Email Classifier: End-to-End Project",
                "Stock Price Predictor with Machine Learning",
                "Image Caption Generator using Deep Learning",
                "Fake News Detection with NLP",
                "Customer Churn Prediction for Businesses",
                "Medical Diagnosis Assistant with AI",
                "Automatic Essay Grader for Education",
                "Fraud Detection System for Finance",
                "Self-Driving Car Simulation",
                "AI-Powered Game Bot"
            ],
            "tools": [
                "TensorFlow vs PyTorch: Complete Comparison 2026",
                "Best AI Development Environments and IDEs",
                "Cloud AI Platforms: AWS vs Google Cloud vs Azure",
                "Free AI Tools for Students and Researchers",
                "AI Hardware Guide: GPUs, TPUs, and Specialized Chips",
                "AI Dataset Sources and Collection Methods",
                "AI Research Paper Reading and Understanding Guide",
                "AI Conferences, Events, and Communities",
                "AI Certification Programs and Courses Review",
                "Essential AI Books by Skill Level"
            ],
            "career": [
                "AI Career Paths: Jobs, Salaries, and Skills",
                "Building an AI Portfolio That Gets You Hired",
                "AI Interview Preparation Guide",
                "Freelance AI Projects: How to Get Started",
                "AI Research Careers: Academia vs Industry",
                "AI Product Management: Complete Guide",
                "AI Ethics and Policy Careers",
                "AI Education and Training Careers",
                "Remote AI Jobs: How to Find and Land Them",
                "AI Career Transition Guide for Non-Tech Professionals"
            ]
        }
        
        # Save topics to file
        topics_file = self.ideas_dir / "topic_ideas.json"
        with open(topics_file, 'w') as f:
            json.dump(topics, f, indent=2)
        
        print(f"✅ Generated {sum(len(v) for v in topics.values())} topic ideas")
        print(f"📁 Saved to: {topics_file}")
        
        return topics
    
    def create_article_template(self, title, category="fundamentals", word_count=2500):
        """Create an article template with outline"""
        
        # Generate slug from title
        slug = title.lower().replace(" ", "-").replace(":", "").replace(",", "")
        slug = "".join(c for c in slug if c.isalnum() or c == "-")
        
        template = {
            "metadata": {
                "title": title,
                "slug": slug,
                "category": category,
                "target_word_count": word_count,
                "created_date": datetime.datetime.now().isoformat(),
                "status": "outline",
                "reading_time": f"{word_count // 200} minutes",
                "difficulty": self._get_difficulty(category)
            },
            "seo": {
                "meta_description": f"Learn about {title.lower()}. Comprehensive guide with examples, code, and practical applications.",
                "primary_keyword": title.split(":")[0].strip() if ":" in title else title,
                "secondary_keywords": ["artificial intelligence", "machine learning", "ai education"],
                "h1": title,
                "url_slug": f"/articles/{slug}.html"
            },
            "outline": {
                "introduction": {
                    "length": "150-200 words",
                    "content": [
                        "Hook: Why this topic matters",
                        "Brief overview of what will be covered",
                        "What the reader will learn"
                    ]
                },
                "sections": [
                    {
                        "heading": "Understanding the Basics",
                        "subheadings": ["Key Concepts", "How It Works", "Why It Matters"],
                        "length": "400-500 words",
                        "content_ideas": []
                    },
                    {
                        "heading": "Technical Details and Implementation",
                        "subheadings": ["Step-by-Step Process", "Code Examples", "Best Practices"],
                        "length": "400-500 words",
                        "content_ideas": []
                    },
                    {
                        "heading": "Real-World Applications",
                        "subheadings": ["Industry Use Cases", "Practical Examples", "Case Studies"],
                        "length": "400-500 words",
                        "content_ideas": []
                    },
                    {
                        "heading": "Getting Started Guide",
                        "subheadings": ["Prerequisites", "Learning Path", "Resources"],
                        "length": "300-400 words",
                        "content_ideas": []
                    }
                ],
                "conclusion": {
                    "length": "150-200 words",
                    "content": [
                        "Summary of key points",
                        "Next steps for the reader",
                        "Call to action"
                    ]
                }
            },
            "visual_elements": {
                "required": ["header_image", "at_least_2_diagrams", "code_snippets"],
                "optional": ["comparison_table", "infographic", "interactive_element"]
            },
            "resources": {
                "internal_links": ["/articles/article-1.html", "/articles/article-2.html"],
                "external_references": ["https://arxiv.org/", "https://github.com/"],
                "further_reading": []
            }
        }
        
        # Save template
        template_file = self.templates_dir / f"{slug}_template.json"
        with open(template_file, 'w') as f:
            json.dump(template, f, indent=2)
        
        print(f"✅ Created template for: {title}")
        print(f"📁 Saved to: {template_file}")
        
        return template
    
    def _get_difficulty(self, category):
        """Determine article difficulty based on category"""
        difficulty_map = {
            "fundamentals": "beginner",
            "tutorials": "intermediate",
            "projects": "intermediate",
            "tools": "beginner",
            "career": "beginner"
        }
        return difficulty_map.get(category, "intermediate")
    
    def generate_html_template(self, template_data):
        """Generate HTML template from outline"""
        
        slug = template_data["metadata"]["slug"]
        title = template_data["metadata"]["title"]
        
        html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - AI Skills Education</title>
    <meta name="description" content="{template_data['seo']['meta_description']}">
    <meta name="keywords" content="{', '.join(template_data['seo']['secondary_keywords'])}">
    
    <!-- Google AdSense -->
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-YOUR_AD_CLIENT_ID" crossorigin="anonymous"></script>
    
    <!-- Google Analytics -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-YOUR_ANALYTICS_ID"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag(){{dataLayer.push(arguments);}}
        gtag('js', new Date());
        gtag('config', 'G-YOUR_ANALYTICS_ID');
    </script>
    
    <!-- Adsterra Header Code -->
    <script data-cfasync="false" async src="https://pl19832484.highrevenuegate.com/3f/7c/8e/3f7c8e5d9e6b4a2c1f8d7b6a5e4c3d2a.js"></script>
    
    <style>
        /* Base styles - same as other articles */
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }}
        
        /* Header */
        header {{
            background: white;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            position: sticky;
            top: 0;
            z-index: 1000;
        }}
        
        .header-content {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 0;
        }}
        
        .logo {{
            font-size: 1.5rem;
            font-weight: bold;
            text-decoration: none;
            color: #333;
        }}
        
        .logo span {{
            color: #764ba2;
        }}
        
        nav ul {{
            display: flex;
            list-style: none;
            gap: 2rem;
        }}
        
        nav a {{
            text-decoration: none;
            color: #333;
            font-weight: 500;
            transition: color 0.3s;
        }}
        
        nav a:hover {{
            color: #667eea;
        }}
        
        /* Article Content */
        .article-container {{
            background: white;
            border-radius: 20px;
            padding: 3rem;
            margin: 2rem auto;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            max-width: 800px;
        }}
        
        .article-header {{
            text-align: center;
            margin-bottom: 2rem;
            padding-bottom: 1rem;
            border-bottom: 2px solid #f0f0f0;
        }}
        
        .article-title {{
            font-size: 2.5rem;
            margin-bottom: 1rem;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        
        .article-meta {{
            color: #666;
            font-size: 0.9rem;
        }}
        
        .article-content {{
            font-size: 1.1rem;
            line-height: 1.8;
        }}
        
        .article-content h2 {{
            margin: 2rem 0 1rem;
            color: #333;
            padding-bottom: 0.5rem;
            border-bottom: 1px solid #f0f0f0;
        }}
        
        .article-content h3 {{
            margin: 1.5rem 0 0.5rem;
            color: #444;
        }}
        
        .article-content p {{
            margin-bottom: 1.5rem;
        }}
        
        /* ... rest of styles same as article-1-expanded.html ... */
        
        /* Responsive */
        @media (max-width: 768px) {{
            .header-content {{
                flex-direction: column;
                gap: 1rem;
            }}
            
            nav ul {{
                flex-wrap: wrap;
                justify-content: center;
                gap: 1rem;
            }}
            
            .article-container {{
                padding: 2rem;
                margin: 1rem;
            }}
            
            .article-title {{
                font-size: 2rem;
            }}
        }}
    </style>
</head>
<body>
    <!-- Header -->
    <header>
        <div class="container header-content">
            <a href="../index.html" class="logo">AI<span>Skills</span>.is-a.dev</a>
            <nav>
                <ul>
                    <li><a href="../index.html">Home</a></li>
                    <li><a href="article-1.html">AI Basics</a></li>
                    <li><a href="article-2.html">Machine Learning</a></li>
                    <li><a href="article-3.html">Deep Learning</a></li>
                    <li><a href="article-4.html">AI Tools</a></li>
                    <li><a href="article-5.html">Career Guide</a></li>
                </ul>
            </nav>
        </div>
    </header>

    <!-- Article Content -->
    <div class="container">
        <div class="article-container">
            <div class="article-header">
                <h1 class="article-title">{title}</h1>
                <div class="article-meta">
                    Published on {datetime.datetime.now().strftime('%B %d, %Y')} | By AI Skills Team | Reading time: {template_data['metadata']['reading_time']}
                </div>
            </div>

            <!-- Top Ad -->
            <div class="ad-container">
                <div class="ad-label">Advertisement</div>
                <div id="ad-top">
                    <!-- Google AdSense Top Banner -->
                    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"></script>
                    <ins class="adsbygoogle"
                         style="display:block"
                         data-ad-client="ca-pub-YOUR_AD_CLIENT_ID"
                         data-ad-slot="1234567890"
                         data-ad-format="auto"
                         data-full-width-responsive="true"></ins>
                    <script>
                         (adsbygoogle = window.adsbygoogle || []).push({{}});
                    </script>
                </div>
            </div>

            <div class="article-content">
                <!-- CONTENT WILL GO HERE -->
                <h2>Introduction</h2>
                <p>[Write introduction here]</p>
                
                <!-- Sections from outline -->
                {"".join([f'''
                <h2>{section["heading"]}</h2>
                {"".join([f'<h3>{sub}</h3><p>[Content for {sub}]</p>' for sub in section["subheadings"]])}
                ''' for section in template_data["outline"]["sections"]])}
                
                <h2>Conclusion</h2>
                <p>[Write conclusion here]</p>
            </div>

            <!-- Bottom Ad -->
            <div class="ad-container">
                <div class="ad-label">Advertisement</div>
                <div id="ad-bottom">
                    <!-- Media.net Bottom Banner -->
                    <script type="text/javascript">
                        window._mNHandle = window._mNHandle || {{}};
                        window._mNHandle.queue = window._mNHandle.queue || [];
                        medianet_versionId = "123456";
                    </script>
                    <script src="https://contextual.media.net/dmedianet.js?cid=YOUR_MEDIA_NET_CID"></script>
                </div>
            </div>

            <!-- Navigation -->
            <div class="article-navigation">
                <a href="../index.html" class="nav-button">← Back to Home</a>
                <a href="article-2.html" class="nav-button">Next Article →</a>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <footer>
        <div class="container">
            <p>&copy; 2026 AI Skills Education. All rights reserved.</p>
            <p>Free AI education for everyone. Learn, grow, and succeed with AI.</p>
            <p><a href="../index.html" style="color: #667eea;">Home</a> | <a href="#" style="color: #667eea;">Privacy Policy</a> | <a href="#" style="color: #667eea;">Terms of Service</a></p>
        </div>
    </footer>
</body>
</html>"""
        
        # Save HTML template
        html_file = self.articles_dir / f"{slug}.html"
        with open(html_file, 'w') as f:
            f.write(html_template)
        
        print(f"✅ Generated HTML template: {html_file}")
        return html_file
    
    def batch_create_templates(self, topics, count=10):
        """Create multiple article templates at once"""
        created = []
        
        for category, topic_list in topics.items():
            for i, topic in enumerate(topic_list[:count//len(topics)]):
                template = self.create_article_template(topic, category)
                html_file = self.generate_html_template(template)
                created.append((topic, html_file))
        
        print(f"\n🎉 Created {len(created)} article templates")
        for topic, filepath in created:
            print(f"  • {topic}")
        
        return created

def main():
    """Main function with command-line interface"""
    import argparse
    
    parser = argparse.ArgumentParser(description="AI Education Website Content Generator")
    parser.add_argument("--generate-topics", action="store_true", help="Generate topic ideas")
    parser.add_argument("--create-template", type=str, help="Create template for specific topic")
    parser.add_argument("--category", type=str, default="fundamentals", help="Article category")
    parser.add_argument("--word-count", type=int, default=2500, help="Target word count")
    parser.add_argument("--batch", type=int, help="Create batch of templates")
    
    args = parser.parse_args()
    
    generator = ContentGenerator()
    
    if args.generate_topics:
        topics = generator.generate_topic_ideas()
        print("\n📋 Topic Categories:")
        for category, topic_list in topics.items():
            print(f"\n{category.upper()}:")
            for topic in topic_list:
                print(f"  • {topic}")
    
    elif args.create_template:
        template = generator.create_article_template(
            args.create_template,
            args.category,
            args.word_count
        )
        html_file = generator.generate_html_template(template)
        print(f"\n🚀 Template created successfully!")
        print(f"📄 HTML file: {html_file}")
        print(f"📊 Word target: {args.word_count} words")
        print(f"🏷️  Category: {args.category}")
    
    elif args.batch:
        topics = generator.generate_topic_ideas()
        created = generator.batch_create_templates(topics, args.batch)
        print(f"\n✅ Batch creation complete!")
        print(f"📁 Check {generator.articles_dir} for HTML files")
        print(f"📁 Check {generator.templates_dir} for JSON templates")
    
    else:
        print("🤖 AI Education Content Generator")
        print("=" * 40)
        print("\nAvailable commands:")
        print("  python content_generator.py --generate-topics")
        print("  python content_generator.py --create-template \"Your Article Title\"")
        print("  python content_generator.py --batch 10")
        print("\nOptions:")
        print("  --category fundamentals|tutorials|projects|tools|career")
        print("  --word-count 2500 (default)")
        print("\nExample:")
        print("  python content_generator.py --create-template \"Python for AI Beginners\" --category tutorials")

if __name__ == "__main__":
    main()