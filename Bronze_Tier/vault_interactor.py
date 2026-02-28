"""
Simple script to demonstrate how Claude Code can read from and write to the AI Employee vault
"""

from pathlib import Path
import json
from datetime import datetime

class VaultInteractor:
    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / "Inbox"
        self.needs_action = self.vault_path / "Needs_Action"
        self.done = self.vault_path / "Done"
        self.dashboard = self.vault_path / "Dashboard.md"

        # Create directories if they don't exist
        self.inbox.mkdir(exist_ok=True)
        self.needs_action.mkdir(exist_ok=True)
        self.done.mkdir(exist_ok=True)

    def read_dashboard(self):
        """Read the current dashboard content"""
        if self.dashboard.exists():
            return self.dashboard.read_text()
        else:
            return "Dashboard file does not exist"

    def update_dashboard(self, content: str):
        """Update the dashboard with new content"""
        self.dashboard.write_text(content)

    def list_needs_action(self):
        """List all files in the Needs_Action folder"""
        files = list(self.needs_action.glob("*.md"))
        return files

    def move_to_done(self, file_path: Path):
        """Move a file from Needs_Action to Done"""
        if file_path.exists():
            dest = self.done / file_path.name
            file_path.rename(dest)
            return dest
        return None

    def create_action_item(self, title: str, content: str):
        """Create a new action item in the Needs_Action folder"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = self.needs_action / f"{timestamp}_{title.replace(' ', '_')}.md"

        full_content = f"""---
title: {title}
status: pending
created: {datetime.now().isoformat()}
---

{content}

## Next Steps
- [ ] Review the request
- [ ] Take appropriate action
- [ ] Mark as complete when done
"""
        file_path.write_text(full_content)
        return file_path

    def process_needs_action_items(self):
        """Process all items in the Needs_Action folder"""
        action_files = self.list_needs_action()
        print(f"Found {len(action_files)} items needing action")

        for file_path in action_files:
            print(f"Processing: {file_path.name}")
            content = file_path.read_text()
            print(f"Content preview: {content[:200]}...")

            # In a real implementation, this is where Claude Code would analyze the content
            # and take appropriate action based on the Company_Handbook.md rules

            # For demo purposes, we'll just move it to Done
            self.move_to_done(file_path)
            print(f"Moved {file_path.name} to Done folder")

def main():
    # Initialize the vault interactor
    vault = VaultInteractor("./AI_Employee_Vault")

    print("=== AI Employee Vault Interactor Demo ===")
    print(f"Current dashboard content:\n{vault.read_dashboard()}\n")

    # Create a sample action item
    print("Creating a sample action item...")
    action_item = vault.create_action_item(
        "Client Invoice Request",
        "Client John Smith has requested an invoice for services rendered last month."
    )
    print(f"Created action item: {action_item}\n")

    # List all needs action items
    needs_action = vault.list_needs_action()
    print(f"Items needing action: {len(needs_action)}")
    for item in needs_action:
        print(f"  - {item.name}")

    # Process all needs action items
    print("\nProcessing needs action items...")
    vault.process_needs_action_items()

    print("\nDemo completed!")

if __name__ == "__main__":
    main()