# AI Employee - Bronze Tier Implementation

## Overview
This is the Bronze Tier implementation of the Personal AI Employee, as described in the hackathon guidelines. It includes the minimum viable deliverables required for the Bronze Tier.

## Features Implemented

### 1. Obsidian Vault Structure
- **Dashboard.md**: Real-time summary of bank balance, pending messages, and active business projects
- **Company_Handbook.md**: Contains rules of engagement and operational procedures
- **Folder structure**:
  - `/Inbox` - For incoming items
  - `/Needs_Action` - For items requiring processing
  - `/Done` - For completed items

### 2. File System Watcher
- Monitors a specified folder (`test_drop_folder`) for new files
- Automatically creates action items when new files are detected
- Supports common file types (txt, pdf, docx, xlsx, jpg, png)

### 3. Vault Interaction
- Claude Code can read from and write to the vault
- Demonstrates file-based communication between AI and system
- Shows how action items flow through the system

## Files Included

- `AI_Employee_Vault/` - The Obsidian vault structure
  - `Dashboard.md` - System dashboard
  - `Company_Handbook.md` - Operational rules
  - `Inbox/`, `Needs_Action/`, `Done/` - Workflow folders
- `ai_employee_bronze.py` - Main Bronze Tier implementation
- `vault_interactor.py` - Tools for interacting with the vault
- `filesystem_watcher.py` - Base watcher class
- `file_drop_watcher.py` - File system watcher implementation
- `test_file_watcher.py` - Test script for the file watcher
- `requirements.txt` - Project dependencies

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the main program:
   ```bash
   python ai_employee_bronze.py
   ```

3. To test the file watcher, add files to the `test_drop_folder` directory

## Testing the Implementation

1. Run the main program
2. Add a test file (e.g., a .txt file) to the `test_drop_folder` directory
3. Observe that the system creates an action item in the `Needs_Action` folder
4. The dashboard will be periodically updated with current status

## Next Steps (Silver/Gold Tiers)

After achieving the Bronze Tier, the following enhancements could be implemented:

- Gmail watcher (Silver Tier)
- WhatsApp watcher (Silver Tier)
- MCP servers for external actions (Silver/Gold Tier)
- Human-in-the-loop approval workflows (Silver Tier)
- More sophisticated watchers (Gold Tier)
- Integration with accounting systems (Gold Tier)

## Architecture Notes

This implementation follows the core architecture described in the hackathon:
- **The Brain**: Claude Code for reasoning (demonstrated through vault interaction)
- **The Memory/GUI**: Obsidian vault (implemented)
- **The Senses (Watchers)**: File system watcher (implemented)
- **The Hands (MCP)**: Will be added in Silver/Gold tiers

The Bronze Tier serves as a solid foundation for the more advanced features in the Silver and Gold tiers.