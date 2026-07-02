"""Database management layer for JKRTC Accounting Software"""

import json
import os
from pathlib import Path
from datetime import datetime


class DatabaseManager:
    """Manages data persistence and file operations"""
    
    def __init__(self, base_path=None):
        """Initialize database manager"""
        if base_path is None:
            if getattr(os, 'frozen', False):
                base_path = Path(os.sys.executable).parent
            else:
                base_path = Path(__file__).parent.parent
        
        self.base_path = Path(base_path)
        self.data_dir = self.base_path / 'data'
        self.data_dir.mkdir(exist_ok=True)
        
        # Create subdirectories for each module
        self.create_module_dirs()
    
    def create_module_dirs(self):
        """Create directories for each module"""
        modules = ['cashbook', 'hsd_imprest', 'other_heads', 'spares', 'cht', 'subsidiary', 'trial_balance']
        for module in modules:
            module_dir = self.data_dir / module
            module_dir.mkdir(exist_ok=True)
    
    def atomic_write_json(self, filepath, data):
        """Atomically write JSON to prevent corruption on crash"""
        filepath = Path(filepath)
        tmp_path = filepath.with_suffix(filepath.suffix + '.tmp')
        
        try:
            with open(tmp_path, 'w') as f:
                json.dump(data, f, indent=2)
            os.replace(tmp_path, filepath)
        except Exception as e:
            if tmp_path.exists():
                tmp_path.unlink()
            raise e
    
    def load_json_safe(self, filepath):
        """Safely load JSON with error handling"""
        filepath = Path(filepath)
        
        if not filepath.exists():
            return None
        
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return None
        except Exception as e:
            print(f"Error loading {filepath}: {e}")
            return None
    
    def save_module_data(self, module_name, filename, data):
        """Save data for a specific module"""
        module_dir = self.data_dir / module_name
        filepath = module_dir / filename
        self.atomic_write_json(filepath, data)
    
    def load_module_data(self, module_name, filename):
        """Load data for a specific module"""
        module_dir = self.data_dir / module_name
        filepath = module_dir / filename
        return self.load_json_safe(filepath)
    
    def get_module_dir(self, module_name):
        """Get directory path for a module"""
        return self.data_dir / module_name
    
    def backup_data(self, module_name):
        """Create backup of module data"""
        import shutil
        module_dir = self.get_module_dir(module_name)
        backup_dir = self.data_dir / 'backups' / f"{module_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        backup_dir.parent.mkdir(exist_ok=True)
        
        if module_dir.exists():
            shutil.copytree(module_dir, backup_dir)
            return str(backup_dir)
        return None
