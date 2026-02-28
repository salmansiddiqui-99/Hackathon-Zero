import time
from file_drop_watcher import FileSystemWatcher
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

def main():
    print("Starting AI Employee File Watcher...")
    print("This will monitor the test_drop_folder for new files and create action items in the AI Employee vault.")

    # Create a test drop folder
    import os
    if not os.path.exists("./test_drop_folder"):
        os.makedirs("./test_drop_folder")
        print("Created test_drop_folder for file monitoring")

    # Start the file system watcher
    watcher = FileSystemWatcher("./test_drop_folder", "./AI_Employee_Vault")

    try:
        print("File system watcher is now running. Press Ctrl+C to stop.")
        watcher.run()
    except KeyboardInterrupt:
        print("\nStopping the file watcher...")
        print("AI Employee File Watcher stopped.")

if __name__ == "__main__":
    main()