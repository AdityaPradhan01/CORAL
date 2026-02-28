import os
import argparse
from coral.llm import get_llm_provider
from coral.crawler import RepoCrawler
from coral.architect import Architect
from coral.critic import Critic
from coral.writer import Writer

def main():
    parser = argparse.ArgumentParser(
        description="Coral: Automated Repo Auditor",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument("path", help="Path to the local repository to audit", default=".", nargs="?")
    parser.add_argument("--output", help="Output file for the audit report", default="CORAL_README.md")
    parser.add_argument("--model", help="Override the default LLM model")
    args = parser.parse_args()

    repo_path = os.path.abspath(args.path)
    if not os.path.isdir(repo_path):
        print(f"❌ Error: {repo_path} is not a directory.")
        return

    print(f"\nCoral Starting Audit for: {repo_path}")
    print("-" * 50)
    
    # Initialize components
    try:
        llm = get_llm_provider()
        if args.model:
            llm.model = args.model
        print(f"Using LLM Provider: {type(llm).__name__} (Model: {llm.model})")
    except Exception as e:
        print(f"❌ Error initializing LLM provider: {e}")
        return

    crawler = RepoCrawler(repo_path)
    agent_a = Architect(llm)
    agent_b = Critic(llm)
    agent_c = Writer(llm)

    # Step 1: Crawl
    print("Step 1: Crawling repository...")
    repo_data = crawler.crawl()
    if not repo_data["structure"]:
        print("Warning: No files found in the specified path.")
        return
    
    # Step 2: Agent A (Architect)
    print("Step 2: Agent A (Architect) mapping structure...")
    arch_report = agent_a.map_repository(repo_data)
    if "Error" in arch_report:
        print(f"Architect Error: {arch_report}")
        return
    
    # Step 3: Agent B (Critic)
    print("Step 3: Agent B (Critic) identifying issues...")
    critic_report = agent_b.analyze_code(repo_data)
    if "Error" in critic_report:
        print(f"Critic Error: {critic_report}")
        return
    
    # Step 4: Agent C (Writer)
    print("Step 4: Agent C (Writer) generating README...")
    readme_content = agent_c.generate_readme(arch_report, critic_report)
    if "Error" in readme_content:
        print(f"Writer Error: {readme_content}")
        return

    # Save Output
    output_path = args.output
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(readme_content)
        print("-" * 50)
        print(f"Audit complete! Report generated at: {output_path}")
    except Exception as e:
        print(f"Error saving output: {e}")

if __name__ == "__main__":
    main()
