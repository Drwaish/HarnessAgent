import json
import subprocess

import history
import sandbox
from permissions import check
from subagents import TASK_SCHEMA, task
from skills import read_skill
from todos import TODO_SCHEMA, write_todos
def read_file(path: str) -> str:
    """Read the contents of a file."""
    try:
        with open(path, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return "File not found."
    except Exception as e:
        return f"Error reading file: {e}"

def bash(command):
    try:
        result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.stdout.decode('utf-8')
    except subprocess.CalledProcessError as e:
        return e.stderr.decode('utf-8')
    
def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    try:
        with open(path, 'w') as file:
            file.write(content)
        return "File written successfully."
    except Exception as e:
        return f"Error writing file: {e}"

def str_replace(path :str, old: str, new: str, allow_multi_edit=False):
    """Replace occurrences of a string in a file."""
    try:
        with open(path, 'r') as file:
            content = file.read()   
        occurrences = content.count(old)
        if not allow_multi_edit:
            if occurrences > 1 and not allow_multi_edit:
                return f"Found {occurrences} occurrences of '{old}'. Edit manually to avoid unintended changes."
        content = content.replace(old, new)
        with open(path, 'w') as file:
            file.write(content)
        return f"Replace {occurrences} occurrence(s) on path {path}."
    except Exception as e:
        return f"Error replacing string: {e}"

TOOLS_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read the contents of a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "The path to the file to read."
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "bash",
            "description": "Execute bash commands to inspect the file system and provide relevant information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "The bash command to execute."
                    }
                },
                "required": ["command"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_skill",
            "description": "Read the contents of a skill file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "skill_name": {
                        "type": "string",
                        "description": "The name of the skill to open."
                    }
                },
                "required": ["skill_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "The path to the file to write."
                    },
                    "content": {
                        "type": "string",
                        "description": "The content to write to the file."
                    }
                },
                "required": ["path", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "str_replace",
            "description": "Replace occurrences of a string in a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "The path to the file where the replacement will occur."
                    },
                    "old": {
                        "type": "string",
                        "description": "The string to be replaced."
                    },
                    "new": {
                        "type": "string",
                        "description": "The string to replace with."
                    },
                    'allow_multi_edit': {
                        'type': 'boolean',
                        'description': 'Allow multiple edits in the file. Default is False.',
                        'default': False
                    }
                },
                'required': ['path', 'old', 'new']
            }
        }
    }
]

TOOLS = {
    "read_file": read_file,
    "bash": bash,
    "read_skill": read_skill,
    "write_file": write_file,
    "str_replace": str_replace,
    "write_todos": write_todos,
}