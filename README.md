# My-mac-05-11: Automated Claude Content Generation

A fully automated system for generating high-quality content through multi-turn conversations with Claude AI. Deploy to GitHub Actions for scheduled, hands-free content generation.

## ✨ Features

- **Multi-turn Conversations**: 5-stage conversation flow for iterative content improvement
- **Batch Processing**: Generate content for multiple topics in one run
- **GitHub Actions Integration**: Automated scheduling (daily, weekly, custom)
- **Flexible Output**: Save as JSON or Markdown
- **Local & Cloud**: Run locally or in CI/CD pipeline
- **Error Handling**: Retry logic and comprehensive logging

## 🚀 Quick Start

### 1. Setup Local Environment

```bash
# Clone or navigate to repository
cd /workspaces/My-mac-05-11

# Create .env file
cp .env.example .env

# Add your Claude API key
nano .env
# Set: CLAUDE_API_KEY=your_api_key_here
```

### 2. Run Locally

```bash
# Make script executable
chmod +x run_local.sh

# Run automation
./run_local.sh
```

Or with Python directly:
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export CLAUDE_API_KEY="your_key_here"
export BATCH_MODE="true"

# Run
python automation.py
```

### 3. Deploy to GitHub Actions

1. Go to your GitHub repository Settings
2. Navigate to **Secrets and variables** → **Actions**
3. Create secret: `CLAUDE_API_KEY` with your API key
4. The workflow will run automatically:
   - Daily at midnight UTC
   - On any push to main
   - Manually via Actions tab

## 📋 Configuration

### Environment Variables (.env)

```env
CLAUDE_API_KEY=          # Required: Your Anthropic API key
BATCH_MODE=true          # true for batch, false for single topic
CONTENT_TYPE=article     # Type of content to generate
OUTPUT_DIR=generated_content  # Where to save files
SYSTEM_PROMPT=           # Custom system prompt for Claude
```

### Config File (config.json)

Customize the automation behavior:

```json
{
  "claude": {
    "model": "claude-3-5-sonnet-20241022",
    "max_tokens": 4096,
    "temperature": 0.7
  },
  "content_generation": {
    "topics": ["Topic 1", "Topic 2"],
    "output_formats": ["markdown", "json"]
  },
  "conversation_flow": {
    "turn_1": "Generate initial outline",
    "turn_2": "Expand with details",
    // ... 5 turns total
  }
}
```

## 📁 Project Structure

```
├── automation.py              # Main automation script
├── config.json               # Configuration file
├── requirements.txt          # Python dependencies
├── .env.example             # Environment template
├── run_local.sh             # Local runner script
├── .gitignore              # Git ignore rules
├── README.md               # This file
└── .github/
    └── workflows/
        └── claude-automation.yml  # GitHub Actions workflow
```

## 🔄 How It Works

### Multi-Turn Conversation Flow

1. **Turn 1**: Generate detailed outline with sections and key points
2. **Turn 2**: Expand each section with detailed content
3. **Turn 3**: Add examples, code snippets, and case studies
4. **Turn 4**: Quality review and improvement suggestions
5. **Turn 5**: Final polish for publication

Each turn builds on the previous response, creating iterative refinement.

### Output Files

Generated content is saved in `generated_content/`:

```
generated_content/
├── topic_name_20260512_120000.json    # Complete conversation data
├── topic_name_20260512_120000.md      # Final polished content
└── batch_summary.json                 # Summary of batch runs
```

## 🛠️ Usage Examples

### Single Topic Generation

```bash
export BATCH_MODE=false
python automation.py
# Then enter topic when prompted
```

### Batch Generation

```bash
export BATCH_MODE=true
python automation.py
# Generates content for all topics in config.json
```

### Custom System Prompt

```bash
export SYSTEM_PROMPT="You are a technical writer specializing in AI."
python automation.py
```

## 📊 GitHub Actions Trigger Options

### Automatic Scheduling
- Runs daily at midnight UTC (configurable in workflow)
- Commits generated content via pull requests

### Manual Trigger
1. Go to **Actions** tab in GitHub
2. Select **Claude Content Automation**
3. Click **Run workflow**
4. Choose batch mode option

### On Commit
Workflow triggers when you push changes to:
- `config.json`
- `automation.py`
- `.github/workflows/claude-automation.yml`

## 📝 Example: Custom Workflow

Create `config.json`:
```json
{
  "content_generation": {
    "topics": [
      "Getting Started with AI",
      "Cloud Architecture Patterns",
      "Python Best Practices"
    ]
  }
}
```

Run:
```bash
export BATCH_MODE=true
python automation.py
```

Result: 3 articles generated, each with 5 refinement turns.

## 🔐 Security

- API key stored in GitHub Secrets (not in code)
- `.env` is gitignored (never commit secrets)
- Use environment variables for sensitive data
- GitHub Actions runs in isolated containers

## 🐛 Troubleshooting

### API Key Error
```
Error: CLAUDE_API_KEY environment variable not set
```
✓ Set the key in `.env` or GitHub Secrets

### Rate Limiting
If you hit rate limits, adjust in `config.json`:
- Reduce `max_tokens`
- Reduce batch size
- Increase delay between topics

### Output Directory Issues
```
mkdir -p generated_content
```

## 📈 Monitoring

Check GitHub Actions:
1. Go to **Actions** tab
2. View workflow runs and logs
3. Download generated content artifacts
4. Review pull requests created by automation

## 🔧 Advanced Configuration

### Change Schedule
Edit `.github/workflows/claude-automation.yml`:
```yaml
on:
  schedule:
    - cron: '0 6 * * 1,3,5'  # Mon, Wed, Fri at 6 AM UTC
```

### Custom Topics
Edit `config.json`:
```json
"topics": [
  "Your topic 1",
  "Your topic 2",
  "..."
]
```

### Model Selection
Change in `config.json`:
```json
"model": "claude-3-opus-20240229"  // Or other available models
```

## 📚 API Documentation

- [Anthropic Claude API](https://docs.anthropic.com)
- [GitHub Actions Docs](https://docs.github.com/actions)

## 📄 License

MIT License - Feel free to use and modify

---

**Happy automating! 🤖✨**

For issues or improvements, check the repository or submit feedback.
