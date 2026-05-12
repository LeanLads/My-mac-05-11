#!/usr/bin/env python3
"""
Automated Claude Content Generation System
Handles multi-turn conversations for content creation
"""

import json
import os
import sys
from pathlib import Path
from datetime import datetime
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ClaudeAutomation:
    def __init__(self, config_path="config.json"):
        """Initialize the automation system with configuration."""
        self.api_key = os.getenv("CLAUDE_API_KEY")
        if not self.api_key:
            raise ValueError("CLAUDE_API_KEY environment variable not set")
        
        self.client = Anthropic(api_key=self.api_key)
        self.conversation_history = []
        
        # Load configuration
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        
        # Create output directory
        self.output_dir = Path(os.getenv("OUTPUT_DIR", "generated_content"))
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"✓ Initialized Claude Automation System")
        print(f"  Model: {self.config['claude']['model']}")
        print(f"  Output Directory: {self.output_dir}")
    
    def send_message(self, user_message: str) -> str:
        """Send a message and get a response in the conversation."""
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        response = self.client.messages.create(
            model=self.config['claude']['model'],
            max_tokens=self.config['claude']['max_tokens'],
            system=os.getenv("SYSTEM_PROMPT", 
                           "You are an expert content creator. Generate high-quality, engaging content."),
            messages=self.conversation_history
        )
        
        assistant_message = response.content[0].text
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message
    
    def generate_content(self, topic: str) -> dict:
        """Generate content through a multi-turn conversation."""
        print(f"\n📝 Generating content for: {topic}")
        print("-" * 60)
        
        # Reset conversation for new topic
        self.conversation_history = []
        content_stages = {}
        
        # Multi-turn conversation flow
        turns = self.config['conversation_flow']
        
        # Turn 1: Initial outline
        prompt_1 = f"Create a detailed outline for an article about '{topic}'. Include main sections, key points, and target audience."
        print(f"\n[Turn 1] {turns['turn_1']}")
        response_1 = self.send_message(prompt_1)
        content_stages['outline'] = response_1
        print(f"✓ Generated outline ({len(response_1)} chars)")
        
        # Turn 2: Expand sections
        prompt_2 = f"Now expand each section of the outline with detailed content, explanations, and relevant examples."
        print(f"\n[Turn 2] {turns['turn_2']}")
        response_2 = self.send_message(prompt_2)
        content_stages['expanded'] = response_2
        print(f"✓ Expanded content ({len(response_2)} chars)")
        
        # Turn 3: Add examples and code
        prompt_3 = f"Add practical examples, code snippets, or case studies to illustrate each point."
        print(f"\n[Turn 3] {turns['turn_3']}")
        response_3 = self.send_message(prompt_3)
        content_stages['with_examples'] = response_3
        print(f"✓ Added examples ({len(response_3)} chars)")
        
        # Turn 4: Quality review
        prompt_4 = f"Review the content for clarity, accuracy, and engagement. Suggest any improvements."
        print(f"\n[Turn 4] {turns['turn_4']}")
        response_4 = self.send_message(prompt_4)
        content_stages['review'] = response_4
        print(f"✓ Quality review ({len(response_4)} chars)")
        
        # Turn 5: Final polish
        prompt_5 = f"Provide the final, polished version of the article ready for publication."
        print(f"\n[Turn 5] {turns['turn_5']}")
        response_5 = self.send_message(prompt_5)
        content_stages['final'] = response_5
        print(f"✓ Final content ({len(response_5)} chars)")
        
        return {
            "topic": topic,
            "timestamp": datetime.now().isoformat(),
            "stages": content_stages,
            "final_content": response_5
        }
    
    def save_content(self, content_data: dict, filename: str = None) -> str:
        """Save generated content to file."""
        if filename is None:
            sanitized_topic = content_data['topic'].replace(" ", "_").lower()[:30]
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{sanitized_topic}_{timestamp}.json"
        
        filepath = self.output_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(content_data, f, indent=2)
        
        print(f"\n✓ Content saved to: {filepath}")
        return str(filepath)
    
    def save_markdown(self, content_data: dict, filename: str = None) -> str:
        """Save final content as markdown."""
        if filename is None:
            sanitized_topic = content_data['topic'].replace(" ", "_").lower()[:30]
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{sanitized_topic}_{timestamp}.md"
        
        filepath = self.output_dir / filename
        
        with open(filepath, 'w') as f:
            f.write(f"# {content_data['topic']}\n\n")
            f.write(f"Generated: {content_data['timestamp']}\n\n")
            f.write(content_data['final_content'])
        
        print(f"✓ Markdown saved to: {filepath}")
        return str(filepath)
    
    def batch_generate(self, topics: list = None) -> list:
        """Generate content for multiple topics."""
        if topics is None:
            topics = self.config['content_generation']['topics']
        
        results = []
        print(f"\n🚀 Starting batch generation for {len(topics)} topics...")
        
        for i, topic in enumerate(topics, 1):
            print(f"\n{'='*60}")
            print(f"Processing topic {i}/{len(topics)}: {topic}")
            print(f"{'='*60}")
            
            try:
                content = self.generate_content(topic)
                
                # Save both JSON and markdown
                self.save_content(content)
                self.save_markdown(content)
                
                results.append({
                    "topic": topic,
                    "status": "success"
                })
            except Exception as e:
                print(f"✗ Error processing topic '{topic}': {str(e)}")
                results.append({
                    "topic": topic,
                    "status": "failed",
                    "error": str(e)
                })
        
        return results


def main():
    """Main execution function."""
    try:
        # Initialize automation
        automation = ClaudeAutomation()
        
        # Check if batch mode or single topic
        batch_mode = os.getenv("BATCH_MODE", "false").lower() == "true"
        
        if batch_mode:
            # Batch process multiple topics
            results = automation.batch_generate()
            
            # Save summary
            summary = {
                "timestamp": datetime.now().isoformat(),
                "total_topics": len(results),
                "successful": sum(1 for r in results if r['status'] == 'success'),
                "failed": sum(1 for r in results if r['status'] == 'failed'),
                "results": results
            }
            
            summary_file = automation.output_dir / "batch_summary.json"
            with open(summary_file, 'w') as f:
                json.dump(summary, f, indent=2)
            
            print(f"\n{'='*60}")
            print(f"✓ Batch processing complete!")
            print(f"  Summary: {summary['successful']}/{summary['total_topics']} successful")
            print(f"  Summary saved to: {summary_file}")
        else:
            # Single topic generation
            topic = input("Enter the topic for content generation: ").strip()
            if not topic:
                topic = "AI Automation Best Practices"
            
            content = automation.generate_content(topic)
            automation.save_content(content)
            automation.save_markdown(content)
            
            print(f"\n✓ Content generation complete!")
        
        print(f"\n✓ All operations completed successfully!")
        return 0
    
    except Exception as e:
        print(f"\n✗ Error: {str(e)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
