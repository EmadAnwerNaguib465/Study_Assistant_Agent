import sys
import os
from dotenv import load_dotenv

# Add project root to python path to resolve imports
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.append(project_root)

# Load .env file
load_dotenv(os.path.join(project_root, '.env'))

from workflows.parallel_flow import create_parallel_study_workflow
root_agent = create_parallel_study_workflow()
