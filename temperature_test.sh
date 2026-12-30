
#!/bin/bash

for t in 0 0.7 1.5
do
    echo "--- temperature $t"

    curl -s http://localhost:11434/api/generate \
    -H "Content-Type: application/json" \
    -d "{
        \"model\": \"llama3.2:3b\",
        \"prompt\": \"Write one sentence about the sea.\",
        \"stream\": false,
        \"options\": {
            \"temperature\": $t,
            \"seed\": 42
        }
    }" | jq -r '.response'
done
