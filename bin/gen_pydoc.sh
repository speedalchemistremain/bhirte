#!/bin/bash
# free signals: https://194-242-56-10.sslip.io/m/gh
[[ ! -f "LICENSE" ]] && echo "run the script from the project root directory like this: ./bin/create_docs.sh" && exit 1

uv run pdoc --html --config show_source_code=False --output-dir ./build roboquant