# Validator Multi-Signature Actions

This module defines several multi-signature actions for validators.

Some defintions that are used within the Python files:

  * **Member:** An authorized wallet that doesn't submit the transaction on-chain.
  * **Lead:** An authorized wallet that submits the transaction on-chain.


## Workflow

1.  The `*_member.py` file is executed first, which locks in the timestamp (referred to as `nonce` in the Hyperliquid UI).
2.  The `*_lead.py` file is executed second, using the details from the associated member file's execution.


## Configuration

#### Member Config

```json
{
    "multi_sig_address": "0x.....",
    "outer_signer_address": "0x.....",
    "authorized_user_key": "0x.....",
    "authorized_user_address": "0x....."
}
```

The `outer_signer_address` is the address of the lead.

#### Lead Config

```json
{
    "multi_sig_address": "0x.....",
    "outer_signer_key": "0x.....",
    "outer_signer_address": "0x.....",
    "authorized_user_key": "0x.....",
    "authorized_user_address": "0x....."
}
```

The `outer_signer_address` is the address of the lead which is also the same as `authorized_user_address`.