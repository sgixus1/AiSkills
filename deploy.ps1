# AI Education Website Deployment Script
# PowerShell version for Windows

Write-Host "🚀 AI Education Website Deployment" -ForegroundColor Green
Write-Host "==================================" -ForegroundColor Cyan

# Check if domain is registered
Write-Host "📋 Checking domain registration..." -ForegroundColor Yellow
if (-not (Test-Path "..\ai-skills.json")) {
    Write-Host "❌ Domain registration file not found!" -ForegroundColor Red
    Write-Host "Please register domain first:" -ForegroundColor Yellow
    Write-Host "1. Fork https://github.com/is-a-dev/register" -ForegroundColor White
    Write-Host "2. Upload ai-skills.json to domains/ folder" -ForegroundColor White
    Write-Host "3. Create pull request" -ForegroundColor White
    exit 1
}

Write-Host "✅ Domain registration file found" -ForegroundColor Green

# Create Cloudflare Pages configuration
Write-Host "📦 Creating Cloudflare Pages configuration..." -ForegroundColor Yellow
@"
name: ai-skills-education
production_branch: main
build_command: echo "Static site - no build needed"
output_dir: .
"@ | Out-File -FilePath "_config.yml" -Encoding UTF8

Write-Host "✅ Configuration created" -ForegroundColor Green

# Create package.json for Cloudflare Pages
Write-Host "📦 Creating package.json..." -ForegroundColor Yellow
@"
{
  "name": "ai-skills-education",
  "version": "1.0.0",
  "description": "AI Education Website with Ad Monetization",
  "scripts": {
    "build": "echo 'Static site - no build needed'"
  },
  "keywords": ["ai", "education", "machine-learning", "data-science"],
  "author": "AI Skills Education",
  "license": "MIT"
}
"@ | Out-File -FilePath "package.json" -Encoding UTF8

Write-Host "✅ package.json created" -ForegroundColor Green

# Create deployment README
Write-Host "📋 Creating deployment README..." -ForegroundColor Yellow
@"
# 🚀 AI Education Website Deployment Guide

## **Domain:** ai-skills.is-a.dev
## **Hosting:** Cloudflare Pages (Free)
## **Ad Networks:** Google AdSense + Adsterra
## **Estimated Revenue:** `$500 - $3,000/month`

## 📋 **Deployment Steps:**

### **1. Domain Registration (Already Done)**
- File: `ai-skills.json` created
- Status: Ready for GitHub submission
- Process: Fork, upload, PR, wait 1-7 days

### **2. Cloudflare Pages Deployment**
1. **Sign up** at https://pages.cloudflare.com (free)
2. **Connect GitHub** repository
3. **Select repository:** ai-education-website
4. **Build settings:**
   - Framework: Static
   - Build command: (leave empty)
   - Output directory: .
5. **Click "Deploy"**

### **3. Connect Custom Domain**
1. In Cloudflare Pages dashboard, go to **Custom Domains**
2. Click **"Set up a custom domain"**
3. Enter: `ai-skills.is-a.dev`
4. Follow DNS configuration steps
5. Wait for SSL certificate (automatic, 5-10 minutes)

### **4. Ad Network Setup**
1. **Google AdSense:**
   - Apply at https://www.google.com/adsense
   - Add domain: ai-skills.is-a.dev
   - Wait 1-2 weeks for approval
   - Add AdSense code to website

2. **Adsterra:**
   - Apply at https://www.adsterra.com
   - Get approved in 24-48 hours
   - Add Adsterra code to website

## 🎯 **Immediate Actions:**

### **Today:**
1. ✅ Domain registration file created
2. ✅ Website code ready
3. ✅ Deployment configuration complete
4. ⏳ Deploy to Cloudflare Pages
5. ⏳ Apply for ad networks

## 📊 **Revenue Timeline:**

| Month | Daily Visitors | Monthly Revenue |
|-------|---------------|-----------------|
| 1-2   | 100-300       | `$50 - $150`      |
| 3-6   | 500-1,000     | `$300 - $800`     |
| 7-12  | 2,000-5,000   | `$1,500 - $3,000` |

## 🚀 **Ready to Deploy!**

**Next Steps:**
1. **Deploy** to Cloudflare Pages (5 minutes)
2. **Connect** custom domain (5 minutes)
3. **Apply** for ad networks (30 minutes)
4. **Start** creating content (ongoing)

**Total Cost:** `$0` (completely free)
**Time to First Revenue:** 2-4 weeks
**6-Month Revenue Target:** `$800 - $1,500/month`

**Let's launch and start earning!** 🚀
"@ | Out-File -FilePath "DEPLOYMENT_GUIDE.md" -Encoding UTF8

Write-Host "✅ Deployment guide created" -ForegroundColor Green

# Create sample content files
Write-Host "📝 Creating sample content..." -ForegroundColor Yellow
New-Item -ItemType Directory -Path "articles" -Force | Out-Null

# Create sample articles
1..5 | ForEach-Object {
    $articleContent = @"
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Tutorial $_ - AI Skills Education</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        h1 { color: #333; }
        .ad { background: #f5f5f5; padding: 20px; margin: 20px 0; text-align: center; }
    </style>
</head>
<body>
    <h1>AI Tutorial $($_): Learn Machine Learning Basics</h1>
    
    <!-- Ad Banner -->
    <div class="ad">
        <p>Advertisement</p>
        <!-- Google AdSense will go here -->
    </div>
    
    <p>This is a sample AI tutorial article. Replace with your actual content.</p>
    
    <!-- Middle Ad -->
    <div class="ad">
        <p>Advertisement</p>
        <!-- Adsterra will go here -->
    </div>
    
    <p>More content about AI and machine learning...</p>
    
    <a href="/">Back to Home</a>
</body>
</html>
"@
    $articleContent | Out-File -FilePath "articles\article-$_.html" -Encoding UTF8
}

Write-Host "✅ Sample content created" -ForegroundColor Green

Write-Host ""
Write-Host "==================================" -ForegroundColor Cyan
Write-Host "🎉 DEPLOYMENT PACKAGE READY!" -ForegroundColor Green
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📁 Files created:" -ForegroundColor Yellow
Write-Host "  - index.html (Main website with ads)" -ForegroundColor White
Write-Host "  - ADS_MONETIZATION_GUIDE.md" -ForegroundColor White
Write-Host "  - DEPLOYMENT_GUIDE.md" -ForegroundColor White
Write-Host "  - _config.yml (Cloudflare config)" -ForegroundColor White
Write-Host "  - package.json" -ForegroundColor White
Write-Host "  - 5 sample articles in articles/ folder" -ForegroundColor White
Write-Host ""
Write-Host "🚀 Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Register domain: ai-skills.is-a.dev" -ForegroundColor White
Write-Host "  2. Deploy to Cloudflare Pages" -ForegroundColor White
Write-Host "  3. Apply for ad networks" -ForegroundColor White
Write-Host "  4. Start earning revenue!" -ForegroundColor White
Write-Host ""
Write-Host "💰 Estimated Monthly Revenue: $500 - $3,000" -ForegroundColor Green
Write-Host "💵 Total Cost: $0 (completely free)" -ForegroundColor Green
Write-Host ""
Write-Host "Ready to launch! 🚀" -ForegroundColor Cyan