
import itertools
import random
import sys
import os
import argparse
import json
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))
from utils.llm_util import LLMClient

# Markdown to HTML conversion (copied from generate_drafts.py)
import re
def markdown_to_html(text):
    """Convert basic Markdown formatting to HTML."""
    if not text:
        return text
    # Convert **bold** to <strong>bold</strong>
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    # Convert *italic* to <em>italic</em>
    text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', text)
    # Convert line breaks to <br> tags first
    text = text.replace('\n', '<br>')
    # Convert sign-offs to have line breaks if they don't already
    text = re.sub(r'Thanks,\s+Alex\b', 'Thanks,<br>Alex', text)
    text = re.sub(r'Best,\s+Alex\b', 'Best,<br>Alex', text)
    text = re.sub(r'Regards,\s+Alex\b', 'Regards,<br>Alex', text)
    text = re.sub(r'Warmly,\s+Alex\b', 'Warmly,<br>Alex', text)
    return text

DIMENSIONS = [
    ("Urgency", ["Not Urgent", "Urgent"]),
    ("Effort to compose", ["Low Effort", "High Effort"]),
    ("Sender importance", ["Less Critical Sender", "Important Sender"]),
    ("Routine vs. Novel", ["Routine", "Novel"]),
]

def read_prompt_from_file(prompt_file):
    """Read prompt template from file."""
    with open(prompt_file, "r", encoding="utf-8") as f:
        return f.read()

def build_prompt(seed):
    # Read from default prompt file in prompts folder
    prompt_template = read_prompt_from_file("prompts/prompt_scenario.txt")
    prompt = prompt_template.format(seed=seed)
    return prompt

def call_llm(prompt, seed=None, model_name="dev-gpt-5-chat-jj"):
    llm_client = LLMClient()
    
    system_prompt = read_prompt_from_file("prompts/system_prompt_scenario.txt")
    
    request_data = {
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
    }
    
    # Add seed for reproducibility if provided
    if seed is not None:
        request_data["seed"] = seed
    
    response = llm_client.send_request(model_name, request_data)
    return response['choices'][0]['message']['content']


def parse_scenarios_to_json(output):
    scenarios = []
    # Split by double newlines, each block is a scenario
    blocks = [b.strip() for b in output.strip().split('\n\n') if b.strip()]
    scenario_id = 1  # Counter for valid scenarios
    for block in blocks:
        lines = block.split('\n')
        if len(lines) >= 2:
            labels = lines[0].strip()
            description = ' '.join([l.strip() for l in lines[1:]])
            # Remove markdown asterisks from description
            description = description.replace('*', '').strip()
            
            # Handle both comma and plus separators for labels
            if '+' in labels:
                label_list = [l.strip() for l in labels.split('+')]
            else:
                label_list = [l.strip() for l in labels.split(',')]
            
            # Clean up labels by removing markdown formatting and numbering
            cleaned_labels = []
            for label in label_list:
                # Remove id prefix if present (e.g., '1. Not Urgent' -> 'Not Urgent')
                if '.' in label:
                    label = label.split('.', 1)[1].strip()
                # Remove markdown asterisks
                label = label.replace('*', '').strip()
                cleaned_labels.append(label)
            
            scenario = {
                "id": scenario_id,
                "Urgency": cleaned_labels[0] if len(cleaned_labels) > 0 else None,
                "Effort to compose": cleaned_labels[1] if len(cleaned_labels) > 1 else None,
                "Sender importance": cleaned_labels[2] if len(cleaned_labels) > 2 else None,
                "Routine vs. Novel": cleaned_labels[3] if len(cleaned_labels) > 3 else None,
                "description": description
            }
            scenarios.append(scenario)
            scenario_id += 1  # Increment only for valid scenarios
    return scenarios

def save_output_json(scenarios, filename, seed):
    # Create the directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Read the profile from the prompt file
    prompt_content = read_prompt_from_file("prompts/prompt_scenario.txt")
    # Extract just the profile section (everything before "**Task:**")
    profile_section = prompt_content.split("**Task:**")[0].strip()
    # Convert profile from markdown to HTML
    profile_html = markdown_to_html(profile_section)

    output_data = {
        "seed": seed,
        "profile": profile_html,
        "data": scenarios
    }
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

def main():
    parser = argparse.ArgumentParser(description="Generate work email scenarios using LLM.")
    parser.add_argument('--seed', type=int, default=42, help='Random seed for reproducibility')
    parser.add_argument('--output', type=str, default="generated_data/scenarios.json", help='Output JSON file name')
    args = parser.parse_args()

    random.seed(args.seed)
    
    prompt = build_prompt(args.seed)
    output = call_llm(prompt, seed=args.seed)
    print(output)
    scenarios = parse_scenarios_to_json(output)
    #save_output_json(scenarios, args.output, args.seed)
    #print(f"Saved scenarios. Check generated_data folder.")

    # Also save without labels for human cross-checking
    scenarios_no_labels = [{"id": s["id"],
                            "Urgency": None,
                            "Effort to compose": None,
                            "Sender importance": None,
                            "Routine vs. Novel": None,
                            "description": s["description"]} for s in scenarios]
    no_label_filename = args.output.replace(".json", "_no_labels.json")
    #save_output_json(scenarios_no_labels, no_label_filename, args.seed)


if __name__ == "__main__":
    main()
