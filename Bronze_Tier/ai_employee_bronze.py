"""
AI Employee Bronze Tier Implementation
- Obsidian vault with Dashboard.md and Company_Handbook.md
- File system watcher monitoring for new files
- Claude Code can read from and write to the vault
- Basic folder structure: /Inbox, /Needs_Action, /Done
"""

import time
import threading
from pathlib import Path
from vault_interactor import VaultInteractor
from file_drop_watcher import FileSystemWatcher
import logging

def setup_logging():
    """Set up logging for the AI Employee"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('ai_employee.log'),
            logging.StreamHandler()
        ]
    )

def update_dashboard_status(vault_interactor: VaultInteractor):
    """Update the dashboard with current status information"""
    import random

    # This is a simplified version - in a real implementation, this would
    # get actual data from watchers and other sources
    dashboard_content = f"""# Dashboard

## Bank Balance
- Current balance: $12,450.75

## Pending Messages
- WhatsApp: {random.randint(0, 5)} unread
- Email: {random.randint(0, 10)} unread (3 urgent)

## Active Business Projects
- Project Alpha: In progress (85% complete)
- Project Beta: Planning phase
- Project Gamma: New inquiry received

## Last Updated
- {time.strftime('%Y-%m-%d %H:%M:%S')}

## Files in System
- Needs Action: {len(list((vault_interactor.needs_action).glob('*.md')))}
- Done Today: {len(list((vault_interactor.done).glob('*.md')))}
"""

    vault_interactor.update_dashboard(dashboard_content)

def main():
    print("=" * 60)
    print("AI Employee - Bronze Tier Implementation")
    print("=" * 60)
    print("Features:")
    print("- Obsidian vault with Dashboard.md and Company_Handbook.md")
    print("- File system watcher monitoring for new files")
    print("- Claude Code can read from and write to the vault")
    print("- Basic folder structure: /Inbox, /Needs_Action, /Done")
    print("=" * 60)

    # Set up logging
    setup_logging()
    logger = logging.getLogger("AI_Employee")

    # Initialize the vault interactor
    vault = VaultInteractor("./AI_Employee_Vault")
    logger.info("Initialized vault interactor")

    # Update dashboard initially
    update_dashboard_status(vault)
    logger.info("Updated dashboard status")

    # Create some sample action items to demonstrate functionality
    print("\nCreating sample action items for demonstration...")
    vault.create_action_item(
        "Client_Payment_Received",
        "Client ABC Corp has made a payment of $5,000 for project delivery."
    )

    vault.create_action_item(
        "Invoice_Due",
        "Invoice #1234 is due in 3 days. Client has not responded to reminder."
    )

    vault.create_action_item(
        "New_Project_Inquiry",
        "New project inquiry received from potential client XYZ Ltd."
    )

    print(f"Sample action items created in: {vault.needs_action}")
    print(f"Current action items: {len(vault.list_needs_action())}")

    # Show current dashboard
    print(f"\nCurrent dashboard content:\n{vault.read_dashboard()}")

    # Start the file system watcher in a separate thread
    print("\nStarting file system watcher for test_drop_folder...")

    # Create the test folder if it doesn't exist
    test_folder = Path("./test_drop_folder")
    test_folder.mkdir(exist_ok=True)

    # Create the file system watcher
    file_watcher = FileSystemWatcher("./test_drop_folder", "./AI_Employee_Vault")

    # Run the file watcher in a separate thread
    watcher_thread = threading.Thread(target=file_watcher.run, daemon=True)

    try:
        watcher_thread.start()
        print("File system watcher started successfully!")
        print("\nTo test the file watcher:")
        print("- Add files to the 'test_drop_folder' directory")
        print("- The watcher will detect them and create action items in Needs_Action")
        print("- Press Ctrl+C to stop the AI Employee")

        # Keep the main thread alive and periodically update the dashboard
        while True:
            time.sleep(30)  # Update dashboard every 30 seconds
            update_dashboard_status(vault)
            logging.info("Updated dashboard status")

    except KeyboardInterrupt:
        print("\nStopping AI Employee...")
        logger.info("AI Employee stopped by user")
        print("Bronze Tier implementation completed successfully!")

if __name__ == "__main__":
    main()