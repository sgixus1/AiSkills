# PowerShell script to deploy HONEST AI Education Hub
# NO CLOUDFLARE - Clean repository deployment

Write-Host "🚀 HONEST AI Education Hub Deployment" -ForegroundColor Green
Write-Host "======================================" -ForegroundColor Cyan
Write-Host ""

# Check if we're in the right directory
if (-not (Test-Path "index.html")) {
    Write-Host "❌ ERROR: index.html not found!" -ForegroundColor Red
    Write-Host "Run this script from the ai-education-hub directory" -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ Found index.html - Good!" -ForegroundColor Green
Write-Host ""

# Show repository status
Write-Host "📊 Repository Status:" -ForegroundColor Cyan
git status
Write-Host ""

# Show recent commits
Write-Host "📝 Recent Commits:" -ForegroundColor Cyan
git log --oneline -3
Write-Host ""

# Check for Cloudflare references (should be none)
Write-Host "🔍 Checking for Cloudflare references..." -ForegroundColor Cyan
$cloudflareCheck = Select-String -Path "*.html" -Pattern "cloudflare" -CaseSensitive
if ($cloudflareCheck) {
    Write-Host "❌ WARNING: Cloudflare references found!" -ForegroundColor Red
    $cloudflareCheck | ForEach-Object { Write-Host "  - $($_.Filename):$($_.LineNumber)" }
} else {
    Write-Host "✅ No Cloudflare references found - Good!" -ForegroundColor Green
}
Write-Host ""

# Test website locally
Write-Host "🌐 Testing website locally..." -ForegroundColor Cyan
Write-Host "Opening index.html in browser..." -ForegroundColor Yellow
Start-Process "index.html"
Write-Host ""

# Deployment instructions
Write-Host "🚀 DEPLOYMENT INSTRUCTIONS:" -ForegroundColor Green
Write-Host "=============================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Create NEW GitHub repository:" -ForegroundColor Yellow
Write-Host "   - Go to https://github.com/new" -ForegroundColor White
Write-Host "   - Name: ai-education-hub" -ForegroundColor White
Write-Host "   - Description: 'HONEST AI learning resources - No hype, no promotions'" -ForegroundColor White
Write-Host "   - Public repository" -ForegroundColor White
Write-Host "   - DO NOT initialize with README" -ForegroundColor White
Write-Host ""
Write-Host "2. Add remote and push:" -ForegroundColor Yellow
Write-Host "   git remote add origin https://github.com/YOUR_USERNAME/ai-education-hub.git" -ForegroundColor White
Write-Host "   git branch -M main" -ForegroundColor White
Write-Host "   git push -u origin main" -ForegroundColor White
Write-Host ""
Write-Host "3. Configure GitHub Pages:" -ForegroundColor Yellow
Write-Host "   - Go to repository Settings" -ForegroundColor White
Write-Host "   - Click 'Pages' in left sidebar" -ForegroundColor White
Write-Host "   - Source: Deploy from a branch" -ForegroundColor White
Write-Host "   - Branch: main" -ForegroundColor White
Write-Host "   - Folder: / (root)" -ForegroundColor White
Write-Host "   - Click Save" -ForegroundColor White
Write-Host ""
Write-Host "4. Verify deployment:" -ForegroundColor Yellow
Write-Host "   - Wait 1-2 minutes" -ForegroundColor White
Write-Host "   - Visit: https://YOUR_USERNAME.github.io/ai-education-hub/" -ForegroundColor White
Write-Host "   - Verify: No Cloudflare, honest content loads" -ForegroundColor White
Write-Host ""
Write-Host "✅ HONEST AI Education Hub ready for deployment!" -ForegroundColor Green
Write-Host "🎯 Mission: Help people learn AI without wasting API credits or money" -ForegroundColor Cyan