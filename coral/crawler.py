import os

class RepoCrawler:
    """Responsible for traversing the local repository and extracting file contents."""
    def __init__(self, root_dir, ignore_patterns=None):
        """Initializes the crawler with a root directory and optional ignore patterns."""
        self.root_dir = root_dir
        self.ignore_patterns = ignore_patterns or {'.git', 'node_modules', '__pycache__', '.venv', 'dist', 'build'}

    def crawl(self):
        """
        Crawls the repository and returns a map of file paths to their contents.
        Filters out ignored directories and large binary files.
        """
        repo_data = {
            "structure": [],
            "files": {}
        }
        
        for root, dirs, files in os.walk(self.root_dir):
            # Filter directories in place
            dirs[:] = [d for d in dirs if d not in self.ignore_patterns]
            
            rel_path = os.path.relpath(root, self.root_dir)
            if rel_path == '.':
                rel_path = ''
            
            for file in files:
                full_path = os.path.join(root, file)
                rel_file_path = os.path.join(rel_path, file)
                repo_data["structure"].append(rel_file_path)
                
                # Simple heuristic to avoid large/binary files for context
                if self._is_text_file(file):
                    try:
                        with open(full_path, 'r', encoding='utf-8') as f:
                            # Truncate content if too large for LLM context safety (e.g. 10k chars)
                            repo_data["files"][rel_file_path] = f.read(10000)
                    except (UnicodeDecodeError, PermissionError):
                        continue
        
        return repo_data

    def _is_text_file(self, filename):
        """Check if a file is a text file based on its extension."""
        text_extensions = {'.py', '.js', '.ts', '.md', '.txt', '.json', '.yaml', '.yml', '.html', '.css', '.go', '.c', '.cpp', '.java'}
        return any(filename.endswith(ext) for ext in text_extensions)
