#!/usr/bin/env bash
# Brand Extractor — Output Formatter
# Called by PostToolUse hook to ensure consistent output formatting.
# Validates JSON output from extraction scripts.

set -euo pipefail

# Read hook input from stdin
INPUT=$(cat)

# Extract the tool output if available
TOOL_NAME=$(echo "$INPUT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tool_name',''))" 2>/dev/null || echo "")

# Only process Bash tool outputs from our extraction scripts
if [ "$TOOL_NAME" = "Bash" ]; then
    COMMAND=$(echo "$INPUT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tool_input',{}).get('command',''))" 2>/dev/null || echo "")
    
    # Check if this is one of our extraction scripts
    if echo "$COMMAND" | grep -q "extract_tokens\|screenshot_components\|compare_visual\|pixel_compare"; then
        # Validate that output JSON files are well-formed
        OUTPUT_DIR="${BRAND_OUTPUT_DIR:-./brand-output}"
        
        for json_file in "$OUTPUT_DIR"/*.json; do
            if [ -f "$json_file" ]; then
                python3 -c "import json; json.load(open('$json_file'))" 2>/dev/null || {
                    echo "Warning: Invalid JSON in $json_file" >&2
                }
            fi
        done
    fi
fi

exit 0
