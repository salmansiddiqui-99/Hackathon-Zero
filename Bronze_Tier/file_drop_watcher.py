from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
import shutil
import time
import logging

class DropFolderHandler(FileSystemEventHandler):
    def __init__(self, vault_path: str):
        self.needs_action = Path(vault_path) / 'Needs_Action'
        self.logger = logging.getLogger(self.__class__.__name__)

    def on_created(self, event):
        if event.is_directory:
            return
        source = Path(event.src_path)
        if source.suffix.lower() in ['.txt', '.pdf', '.docx', '.xlsx', '.jpg', '.png']:
            self.logger.info(f"New file detected: {source.name}")
            dest = self.needs_action / f'FILE_{source.name}'
            shutil.copy2(source, dest)
            self.create_metadata(source, dest)

    def on_modified(self, event):
        if event.is_directory:
            return
        source = Path(event.src_path)
        if source.suffix.lower() in ['.txt', '.pdf', '.docx', '.xlsx', '.jpg', '.png']:
            self.logger.info(f"File modified: {source.name}")
            # Add logic to handle modified files if needed

class FileSystemWatcher:
    def __init__(self, watch_path: str, vault_path: str):
        self.watch_path = Path(watch_path)
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.observer = Observer()
        self.logger = logging.getLogger(self.__class__.__name__)

        # Ensure the directories exist
        self.needs_action.mkdir(parents=True, exist_ok=True)

    def create_metadata(self, source: Path, dest: Path):
        meta_path = dest.with_suffix('.md')
        meta_path.write_text(f'''---
type: file_drop
original_name: {source.name}
size: {source.stat().st_size}
timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}
---

A new file has been dropped for processing:
- Original file: {source.name}
- Size: {source.stat().st_size} bytes
- Location: {source.parent}

Please review this file and take appropriate action.
''')

    def run(self):
        event_handler = DropFolderHandler(self.vault_path)
        self.observer.schedule(event_handler, str(self.watch_path), recursive=True)
        self.observer.start()
        self.logger.info(f"File system watcher started for {self.watch_path}")

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.observer.stop()
            self.logger.info("File system watcher stopped")

        self.observer.join()

# Example usage
if __name__ == "__main__":
    # Set up logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # Create a test drop folder
    drop_folder = Path("./test_drop_folder")
    drop_folder.mkdir(exist_ok=True)

    # Start the file system watcher
    watcher = FileSystemWatcher("./test_drop_folder", "./AI_Employee_Vault")
    watcher.run()