import sys
import os
from pathlib import Path

sys.path.insert(1, str(Path.cwd()))


from dotenv import load_dotenv
from agents import Agent, Runner, trace, Tool

from agents.mcp import MCPServerStdio
from datetime import datetime

from week_6.lab_2.accounts_client import read_accounts_resource, read_strategy_resource