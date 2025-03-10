#!/bin/bash
# Read a secret from HashiCorp Vault
SECRET_PATH=$1
vault kv get -format=json "secret/$SECRET_PATH" | jq -r '.data.data'
