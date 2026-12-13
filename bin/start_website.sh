#!/bin/bash
# free signals: https://194-242-56-10.sslip.io/m/gh
[[ ! -f "LICENSE" ]] && echo "run the script from the project root directory like this: ./bin/create_docs.sh" && exit 1

# generate the the website and start listening 
cd docs
uv run --with jupyter jupyter book start --execute
