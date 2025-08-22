#!/usr/bin/env python3
"""
Test script to verify imports work correctly
"""

import sys
import os

# Add parent directory to Python path to access utils
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

print(f"Current directory: {current_dir}")
print(f"Parent directory: {parent_dir}")
print(f"Python path: {sys.path}")

try:
    from utils.azure_config import get_config
    print("✅ Successfully imported get_config from utils.azure_config")
    
    config, api_key, endpoint, apiversion, model = get_config()
    print("✅ Successfully called get_config()")
    print(f"Config keys: {list(config[0].keys()) if config else 'No config'}")
    
except ImportError as e:
    print(f"❌ Failed to import get_config: {e}")

try:
    from utils.uipath_config import get_uipath_config
    print("✅ Successfully imported get_uipath_config from utils.uipath_config")
    
    cfg = get_uipath_config()
    print("✅ Successfully called get_uipath_config()")
    print(f"UiPath config keys: {list(cfg.keys()) if cfg else 'No config'}")
    
except ImportError as e:
    print(f"❌ Failed to import get_uipath_config: {e}")

try:
    from call_uipath_process import call_uipath_process
    print("✅ Successfully imported call_uipath_process")
    
except ImportError as e:
    print(f"❌ Failed to import call_uipath_process: {e}")

print("\n🎉 Import test completed!")
